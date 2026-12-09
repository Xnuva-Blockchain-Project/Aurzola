// SPDX-License-Identifier: MIT
#ifndef AURZOLA_QT_CPU_MINING_PAGE_H
#define AURZOLA_QT_CPU_MINING_PAGE_H
#include <powminingpage.h>
#include <consensus/amount.h>
#include <QWidget>
#include <QElapsedTimer>
#include <functional>
#include <memory>
#include <future>
class WalletModel;
namespace node { class CpuMiningSession; }
namespace interfaces { class Node; }

class CpuMiningPage final : public QWidget {
    Q_OBJECT
public:
    CpuMiningPage(interfaces::Node& node, std::function<WalletModel*()> wallet,
                  std::function<bool()> masked, QWidget* parent);
    ~CpuMiningPage() override;
    void requestStop();
    void participationChanged();
    bool busy() const;
Q_SIGNALS:
    void activityChanged(bool active,bool stopping);
    void availabilityChanged(bool visible);
private:
    bool startMining(unsigned workers);
    void stopMining();
    std::optional<xnuva::powgui::MiningSnapshot> snapshot();
    struct NetworkSample {
        bool ready{false};
        QString algorithm,height,difficulty,subsidy;
    };
    interfaces::Node& m_node;
    std::function<WalletModel*()> m_wallet;
    std::function<bool()> m_masked;
    std::unique_ptr<node::CpuMiningSession> m_session;
    std::unique_ptr<xnuva::powgui::CpuMiningPage> m_page;
    std::future<NetworkSample> m_network_query;
    NetworkSample m_network;
    QElapsedTimer m_sample_clock,m_sample_age,m_elapsed,m_stop_elapsed;
    xnuva::powgui::MiningSnapshot m_last;
    QString m_reward_wallet_name;
    CAmount m_reward_total{0};
};
#endif
