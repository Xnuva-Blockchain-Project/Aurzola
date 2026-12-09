// SPDX-License-Identifier: MIT
#include <qt/cpuminingdialog.h>
#include <qt/walletmodel.h>
#include <qt/currency_units.h>
#include <powwalletgui.h>
#include <addresstype.h>
#include <chainparams.h>
#include <interfaces/node.h>
#include <node/cpu_mining.h>
#include <util/chaintype.h>
#include <QVBoxLayout>
#include <algorithm>
#include <chrono>
#include <thread>
#include <utility>

CpuMiningPage::CpuMiningPage(interfaces::Node& node,std::function<WalletModel*()> wallet,
                             std::function<bool()> masked,QWidget* parent)
    : QWidget(parent),m_node(node),m_wallet(std::move(wallet)),m_masked(std::move(masked))
{
    auto* layout=new QVBoxLayout(this);
    layout->setContentsMargins(0,0,0,0);
    m_last.status=tr("Stopped");
    m_last.rewards=BitcoinUnits::formatWithUnit(BitcoinUnit::BTC,0);
    m_sample_clock.start();
    const auto workers=std::min(16u,std::max(1u,std::thread::hardware_concurrency()));
    m_page=std::make_unique<xnuva::powgui::CpuMiningPage>(
        xnuva::powgui::MiningActions{
            [this](unsigned n){return startMining(n);},
            [this]{stopMining();},
            [this]{return snapshot();}},
        workers,Params().GetChainType()==ChainType::MAIN
            ?tr("Mainnet mining requires explicit startup permission, a synchronised node and connected peers.")
            :tr("Mainnet qualification is the operational target. Other network rewards are not production funds."),this);
    layout->addWidget(m_page.get());
    connect(m_page.get(),&xnuva::powgui::CpuMiningPage::activityChanged,this,&CpuMiningPage::activityChanged);
    connect(m_page.get(),&xnuva::powgui::CpuMiningPage::availabilityChanged,this,&CpuMiningPage::availabilityChanged);
}
CpuMiningPage::~CpuMiningPage()
{
    // Destroy presentation first; callbacks still have a valid native owner.
    m_page.reset();
    m_session.reset(); // native destructor joins all mining workers
    if(m_network_query.valid()) m_network_query.wait();
}
bool CpuMiningPage::busy() const {return bool(m_session) || (m_page && m_page->busy());}
void CpuMiningPage::participationChanged(){if(m_page)m_page->participationChanged();}
void CpuMiningPage::requestStop(){if(m_page)m_page->requestStop();else stopMining();}

bool CpuMiningPage::startMining(unsigned workers)
{
    auto* model=m_wallet();
    if(m_session || !xnuva::powgui::miningEnabled() || !model || !m_node.context() ||
        m_node.shutdownRequested() || !node::CpuMiningReady(*m_node.context()) ||
        model->wallet().privateKeysDisabled() || model->wallet().hasExternalSigner()) return false;
    const auto destination=model->wallet().getNewDestination(model->wallet().getDefaultAddressType(),"CPU mining reward");
    if(!destination || m_wallet()!=model || m_node.shutdownRequested() ||
        !xnuva::powgui::miningEnabled()) return false;
    m_reward_wallet_name=model->getDisplayName();
    m_session=std::make_unique<node::CpuMiningSession>(*m_node.context(),
        GetScriptForDestination(*destination),workers);
    m_last={}; m_reward_total=0; m_elapsed.start(); m_stop_elapsed.invalidate();
    return true;
}
void CpuMiningPage::stopMining()
{
    if(!m_session) return;
    if(!m_stop_elapsed.isValid())m_stop_elapsed.start();
    // Let the shared page retain stop intent and retry on an allocation failure.
    m_session->requestStop();
}
std::optional<xnuva::powgui::MiningSnapshot> CpuMiningPage::snapshot()
{
    using namespace std::chrono_literals;
    const bool node_live=m_node.context() && !m_node.shutdownRequested();
    if(m_network_query.valid() && m_network_query.wait_for(0s)==std::future_status::ready) {
        try {m_network=m_network_query.get();m_sample_age.restart();} catch(...) {m_network={};m_sample_age.invalidate();}
        m_sample_clock.restart();
    }
    if(node_live && !m_network_query.valid() && (m_sample_clock.elapsed()>=1000 || m_network.height.isEmpty())) {
        auto* context=m_node.context();
        m_sample_clock.restart();
        try {
            m_network_query=std::async(std::launch::async,[context]{
                NetworkSample s;
                s.ready=node::CpuMiningReady(*context);
                if(const auto net=node::GetCpuMiningNetworkStatus(*context)) {
                    s.algorithm=QString::fromStdString(net->algorithm);
                    s.height=QString::number(net->height);
                    s.difficulty=QString::number(net->difficulty,'g',6);
                    s.subsidy=BitcoinUnits::formatWithUnit(BitcoinUnit::BTC,net->next_subsidy);
                }
                return s;
            });
        } catch(...) {m_network={};}
    }
    if(m_session) {
        const auto s=m_session->status();
        m_last.active=!s.finished;
        m_last.stopping=s.stopping && !s.finished;
        m_last.status=s.state=="Preparing"?tr("Preparing mining dataset..."):
            s.state=="Mining"?tr("Mining"):s.state=="Waiting"?tr("Waiting for eligible work"):
            s.state=="Mining error"?tr("Mining stopped due to an error."):tr("Stopped");
        m_last.algorithm=QString::fromStdString(s.algorithm);
        m_last.elapsedMs=m_elapsed.isValid()?m_elapsed.elapsed():0;
        m_last.hashesPerSecond=s.finished?0.0:s.hashes_per_second;
        m_last.averageHashesPerSecond=m_last.elapsedMs>0?1000.0*double(s.hashes)/double(m_last.elapsedMs):0.0;
        m_last.accepted=s.accepted; m_last.rejected=s.rejected;
        m_last.totalHashes=s.hashes; m_last.staleSubmissions=s.stale;
        m_last.peakHashesPerSecond=std::max(m_last.peakHashesPerSecond.value_or(0.0),s.hashes_per_second);
        if(m_stop_elapsed.isValid())m_last.stopElapsedMs=m_stop_elapsed.elapsed();
        m_reward_total=s.accepted_rewards;
        if(s.finished)m_session.reset();
    }
    auto result=m_last;
    auto* model=node_live?m_wallet():nullptr;
    result.active=bool(m_session);
    result.ready=node_live && !result.active && model && m_network.ready &&
        !model->wallet().privateKeysDisabled() && !model->wallet().hasExternalSigner() &&
        m_sample_age.isValid() && m_sample_age.elapsed()<3000;
    if(!result.active)result.algorithm=m_network.algorithm;
    result.rewardWallet=m_masked()?tr("Hidden"):result.active?m_reward_wallet_name:
        model?model->getDisplayName():tr("No wallet loaded");
    result.rewards=m_masked()?tr("Hidden"):BitcoinUnits::formatWithUnit(BitcoinUnit::BTC,m_reward_total);
    if(node_live && m_sample_age.isValid() && m_sample_age.elapsed()<3000){result.height=m_network.height;result.difficulty=m_network.difficulty;result.nextSubsidy=m_network.subsidy;}
    else {result.height.clear();result.difficulty.clear();result.nextSubsidy.clear();if(!result.active)result.algorithm.clear();}
    return result;
}
