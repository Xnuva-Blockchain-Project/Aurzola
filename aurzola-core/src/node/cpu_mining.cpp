// SPDX-License-Identifier: MIT
#include <node/cpu_mining.h>
#include <chain.h>
#include <chain_identity_security.h>
#include <chainparams.h>
#include <consensus/merkle.h>
#include <node/miner.h>
#include <node/context.h>
#include <net.h>
#include <net_processing.h>
#include <logging.h>
#include <common/args.h>
#include <util/time.h>
#include <pow.h>
#include <random.h>
#include <rpc/blockchain.h>
#include <script/script.h>
#include <consensus/pow/pow_algorithm.h>
#include <crypto/pow/randomx.h>
#include <util/chaintype.h>
#include <util/signalinterrupt.h>
#include <validation.h>
#include <xnuva/mining/engine.h>
#include <xnuva/resilience/controller.h>
#include <atomic>
#include <chrono>
#include <limits>
#include <stdexcept>
#include <thread>
#include <vector>

namespace node {
namespace {
using namespace xnuva::mining;
using namespace std::chrono_literals;
using xnuva::consensus_pow::PoWAlgorithm;
using Clock = std::chrono::steady_clock;
const uint256 REGTEST_GENESIS{"ea1e2b682394b7d10fc4efcf1dc01d78abd886bd93f6809db52119e4c5af6000"};

const uint256 MAIN_GENESIS{"3371d05fac15f3aa5ceb494538e736ea3b9fcb5c78613ef57c0abe3205ac44a3"};

// Native producer policy only; no change to historical validation.
bool ProducerRunning(const NodeContext& node)
{
    return node.chainman && node.args && !node.chainman->m_interrupt &&
        node.exit_status.load()==EXIT_SUCCESS &&
        !(node.shutdown_signal && *node.shutdown_signal);
}

// Never take peer-manager/chain locks inside the connection iterator.
bool HasMiningPeer(NodeContext& node)
{
    if (!node.connman || !node.peerman || !node.connman->GetNetworkActive()) return false;
    std::vector<NodeId> ids;
    node.connman->ForEachNode([&](CNode* peer) {
        if (!peer->fDisconnect && peer->fSuccessfullyConnected &&
            (peer->IsInboundConn() || peer->IsManualConn() ||
             peer->IsFullOutboundConn() || peer->IsBlockOnlyConn())) ids.push_back(peer->GetId());
    });
    for (const auto id:ids) {
        CNodeStateStats stats{};
        if (node.peerman->GetNodeStateStats(id,stats) &&
            (stats.their_services & (NODE_NETWORK|NODE_NETWORK_LIMITED))) return true;
    }
    return false;
}

// Only use a peer observation obtained outside cs_main. This is not an
// exact-connection recovery quorum; the existing historical recovery gate
// remains unchanged until its separate review.
bool MiningReadyLocked(NodeContext& node, bool has_peer,
                       const std::optional<uint256>& expected_parent)
{
    AssertLockHeld(cs_main);
    if (!ProducerRunning(node)) return false;
    auto& chain=*node.chainman;
    const auto type=chain.GetParams().GetChainType();
    const auto* tip=chain.ActiveChain().Tip();
    if (!tip || (expected_parent && tip->GetBlockHash()!=*expected_parent)) return false;
    if (type==ChainType::REGTEST)
        return chain.GetConsensus().hashGenesisBlock==REGTEST_GENESIS;
    if (type!=ChainType::MAIN || chain.GetConsensus().hashGenesisBlock!=MAIN_GENESIS ||
        !node.args->GetBoolArg("-enablemainnetmining",false) ||
        !has_peer || !node.connman || !node.connman->GetNetworkActive()) return false;
    const bool loading=chain.m_blockman.LoadingBlocks();
    namespace resilience = xnuva::resilience;
    resilience::Snapshot snapshot;
    snapshot.connected = has_peer;
    snapshot.loading = loading;
    snapshot.scripts_valid = tip->IsValid(BLOCK_VALID_SCRIPTS);
    snapshot.active_tip_is_best_header = tip == chain.m_best_header;
    snapshot.fresh_tip = tip->GetBlockTime() >= GetTime()-2*60*60;
    if (!loading && snapshot.active_tip_is_best_header && snapshot.fresh_tip) {
        snapshot.initial_download = chain.IsInitialBlockDownload();
        snapshot.chain_identity_valid = aurzola::security::CanCreateProductionBlock(
            aurzola::security::MAINNET_CHAIN_IDENTITY_POLICY, tip,
            snapshot.initial_download, has_peer);
    }
    snapshot.template_matches_current_parent = true;
    const bool normal_ready = resilience::may_hash(
        resilience::decide(resilience::Intent::mine, snapshot));
    return normal_ready || aurzola::security::CanRecoverStaleTip(
        aurzola::security::MAINNET_CHAIN_IDENTITY_POLICY,
        aurzola::security::MAINNET_STALE_TIP_RECOVERY, tip, chain.m_best_header,
        loading, has_peer,
        node.args->GetBoolArg("-recoverstalemainnettip",false), GetTime());
}

bool MiningReady(NodeContext& node, const std::optional<uint256>& expected_parent=std::nullopt)
{
    if (!ProducerRunning(node)) return false;
    const bool has_peer=node.chainman->GetParams().GetChainType()==ChainType::MAIN && HasMiningPeer(node);
    LOCK(cs_main);
    return MiningReadyLocked(node,has_peer,expected_parent);
}

struct Candidate final : Work {
    CBlock block;
    std::optional<uint256> seed;
    Clock::time_point created;
};

class NativeAdapter final : public Adapter {
    ChainstateManager& chain;
    NodeContext& context;
    CScript reward;
    unsigned threads;
    std::shared_ptr<const Candidate> current;
    std::optional<uint256> dataset_seed;
    std::unique_ptr<xnuva::pow::RandomXFullHasher> dataset;
    std::atomic<CAmount> accepted_rewards{0};
public:
    NativeAdapter(NodeContext& node, const CScript& script, unsigned count)
        : chain(*node.chainman), context(node),
          reward(script), threads(count) {}

    CAmount rewards() const { return accepted_rewards.load(); }

    std::shared_ptr<const Work> acquire(std::optional<std::string> exhausted, std::stop_token stop) override
    {
        if (stop.stop_requested() || !MiningReady(context)) return {};
        if (current && (!exhausted || *exhausted!=current->id) &&
            Clock::now()-current->created<10s &&
            MiningReady(context,current->block.hashPrevBlock)) return current;
        current.reset();
        BlockAssembler::Options options;
        options.coinbase_output_script=reward;
        options.include_dummy_extranonce=true;
        // MiningReady checked the live connection manager outside cs_main.
        // Supply the same peer interlock required by the block assembler.
        options.has_mining_peer=[node=&context] { return HasMiningPeer(*node); };
        options.allow_stale_tip_recovery=context.args->GetBoolArg("-recoverstalemainnettip",false);
        ApplyArgsManOptions(*context.args,options);
        std::unique_ptr<CBlockTemplate> t;
        try {
            t=BlockAssembler{chain.ActiveChainstate(),context.mempool.get(),options}.CreateNewBlock();
        } catch (const MiningReadinessUnavailable&) {
            return {}; // transient readiness loss; genuine errors still fault
        }
        if (!t || stop.stop_requested() || !ProducerRunning(context)) return {};
        auto next=std::make_shared<Candidate>();
        next->block=t->block;
        {
            LOCK(cs_main);
            auto* tip=chain.ActiveChain().Tip();
            if (!tip || tip->GetBlockHash()!=next->block.hashPrevBlock) return {};
            auto algorithm=xnuva::consensus_pow::SelectPoWAlgorithm(tip->nHeight+1,chain.GetConsensus());
            if (!algorithm) throw std::runtime_error("invalid mining algorithm");
            next->algorithm=*algorithm==PoWAlgorithm::RandomX?"RandomX V2":"Scrypt";
            if (*algorithm==PoWAlgorithm::RandomX) {
                auto height=xnuva::consensus_pow::RandomXSeedHeight(tip->nHeight+1,chain.GetConsensus());
                if (!height || *height>tip->nHeight) throw std::runtime_error("invalid seed height");
                auto* seed=tip->GetAncestor(static_cast<int>(*height));
                if (!seed || !seed->IsValid(BLOCK_VALID_TREE)) throw std::runtime_error("invalid seed ancestor");
                next->seed=seed->GetBlockHash();
            }
        }
        // Change the coinbase extranonce for every new nonce search space.
        auto random=GetRandHash();
        CMutableTransaction coinbase{*next->block.vtx.at(0)};
        coinbase.vin.at(0).scriptSig << std::vector<unsigned char>(random.begin(),random.end());
        next->block.vtx[0]=MakeTransactionRef(std::move(coinbase));
        next->block.hashMerkleRoot=BlockMerkleRoot(next->block);
        next->block.nNonce=0;
        next->block.fChecked=false;
        next->block.m_checked_merkle_root=false;
        next->block.m_checked_witness_commitment=false;
        next->id=next->block.GetHash().GetHex();
        if (next->seed!=dataset_seed) {
            dataset.reset();
            dataset_seed.reset();
            if (next->seed) {
                const std::span<const unsigned char> bytes{next->seed->data(),next->seed->size()};
                try {
                    dataset=std::make_unique<xnuva::pow::RandomXFullHasher>(std::as_bytes(bytes),threads,stop);
                } catch (const xnuva::pow::MiningPreparationCancelled&) {
                    if (stop.stop_requested()) return {};
                    throw;
                }
                dataset_seed=next->seed;
            }
        }
        // Preparation can take time; check the exact candidate parent again.
        if (stop.stop_requested() || !MiningReady(context,next->block.hashPrevBlock)) return {};
        next->created=Clock::now();
        current=next;
        return next;
    }

    bool hash(const Work& work,std::uint32_t nonce,unsigned worker,std::stop_token stop) override
    {
        if (stop.stop_requested() || !ProducerRunning(context)) return false;
        const auto& job=static_cast<const Candidate&>(work);
        CBlockHeader header=static_cast<const CBlockHeader&>(job.block);
        header.nNonce=nonce;
        auto proof=job.seed?dataset->HashHeaderForWorker(worker,header):header.GetPoWHash();
        return CheckProofOfWork(proof,header.nBits,chain.GetConsensus());
    }

    Submission submit(const Work& work,std::uint32_t nonce,std::stop_token stop) override
    {
        const auto& job=static_cast<const Candidate&>(work);
        CBlock block=job.block;
        block.nNonce=nonce;
        if (stop.stop_requested() || !MiningReady(context,block.hashPrevBlock)) return Submission::stale;
        auto proof=job.seed?xnuva::pow::RandomXHeaderHashV2(block,*job.seed):block.GetPoWHash();
        if (!CheckProofOfWork(proof,block.nBits,chain.GetConsensus()))
            throw std::runtime_error("local proof mismatch");
        if (stop.stop_requested() || !MiningReady(context,block.hashPrevBlock)) return Submission::stale;
        const auto id=block.GetHash();
        const auto parent=block.hashPrevBlock;
        // Output zero is the miner subsidy plus fees. Other coinbase outputs
        // and commitments must not be reported as rewards belonging to the miner.
        const CAmount coinbase_value=block.vtx.at(0)->vout.at(0).nValue;
        const bool has_peer=chain.GetParams().GetChainType()==ChainType::MAIN && HasMiningPeer(context);
        bool revoked=false;
        const auto admission=[this,stop,parent,has_peer,&revoked] {
            const bool allowed=!stop.stop_requested() &&
                MiningReadyLocked(context,has_peer,parent) &&
                !stop.stop_requested() && ProducerRunning(context);
            if (!allowed) revoked=true;
            return allowed;
        };
        if (!chain.ProcessNewBlock(std::make_shared<const CBlock>(std::move(block)),true,true,nullptr,admission))
            return revoked ? Submission::stale : Submission::rejected;
        LOCK(cs_main);
        auto* tip=chain.ActiveChain().Tip();
        if (!tip || tip->GetBlockHash()!=id) return Submission::stale;
        accepted_rewards.fetch_add(coinbase_value);
        return Submission::accepted;
    }
};
}

bool CpuMiningReady(NodeContext& node)
{
    // Informational boundary only. Real producer errors are not swallowed.
    try { return MiningReady(node); }
    catch (const std::runtime_error& e) {
        LogError("Aurzola mining readiness unavailable: %s",e.what());
        return false;
    }
}

std::optional<CpuMiningNetworkStatus> GetCpuMiningNetworkStatus(NodeContext& node)
{
    if (!node.chainman) return std::nullopt;
    TRY_LOCK(cs_main, lock);
    if (!lock) return std::nullopt;
    const auto* tip=node.chainman->ActiveChain().Tip();
    if (!tip || tip->nHeight==std::numeric_limits<int>::max()) return std::nullopt;
    try {
        const auto& params=node.chainman->GetConsensus();
        const int next_height=tip->nHeight+1;
        const auto algorithm=xnuva::consensus_pow::SelectPoWAlgorithm(next_height,params);
        if (!algorithm) return std::nullopt;
        CBlockHeader header{};
        UpdateTime(&header,params,tip);
        CBlockIndex next_work;
        next_work.nBits=GetNextWorkRequired(tip,&header,params);
        return CpuMiningNetworkStatus{tip->nHeight, GetDifficulty(next_work),
            GetBlockSubsidy(next_height,params),*algorithm==PoWAlgorithm::RandomX?"RandomX V2":"Scrypt"};
    } catch (const std::runtime_error& e) {
        LogError("Aurzola mining statistics unavailable: %s",e.what());
        return std::nullopt;
    }
}

struct CpuMiningSession::Impl {
    std::shared_ptr<NativeAdapter> adapter;
    Engine engine;
    std::jthread stopper;
    std::atomic<bool> stopping{false};
    std::atomic<bool> finished{false};
};

CpuMiningSession::CpuMiningSession(NodeContext& node,const CScript& reward,unsigned threads)
    : m_impl(std::make_unique<Impl>())
{
    if (!MiningReady(node) || reward.empty() || threads<1 || threads>16)
        throw std::runtime_error("CPU mining requires a qualified network, ready node and reward destination");
    m_impl->adapter=std::make_shared<NativeAdapter>(node,reward,threads);
    m_impl->engine.start(m_impl->adapter,{threads,32,250ms});
}
CpuMiningSession::~CpuMiningSession()
{
    if (m_impl->stopper.joinable()) m_impl->stopper.join();
    else m_impl->engine.stop();
}
void CpuMiningSession::requestStop()
{
    if (m_impl->stopping.exchange(true)) return;
    auto* p=m_impl.get();
    try {
        p->stopper=std::jthread([p]{
            p->engine.stop();
            p->finished.store(true);
        });
    } catch (...) {
        p->stopping.store(false);
        throw;
    }
}
CpuMiningStatus CpuMiningSession::status() const
{
    auto s=m_impl->engine.status();
    CpuMiningStatus result;
    switch(s.state) {
        case State::stopped: result.state="Stopped"; break;
        case State::starting: result.state="Preparing"; break;
        case State::waiting: result.state="Waiting"; break;
        case State::hashing: result.state="Mining"; break;
        case State::faulted: result.state="Mining error"; break;
    }
    result.algorithm=s.algorithm;
    result.hashes=s.hashes;
    result.accepted=s.accepted;
    result.rejected=s.rejected;
    result.stale=s.stale;
    result.accepted_rewards=m_impl->adapter->rewards();
    result.hashes_per_second=s.hashes_per_second;
    result.stopping=m_impl->stopping.load();
    result.finished=m_impl->finished.load() || s.state==State::faulted;
    return result;
}
}
