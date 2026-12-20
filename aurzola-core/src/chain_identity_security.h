#ifndef AURZOLA_CHAIN_IDENTITY_SECURITY_H
#define AURZOLA_CHAIN_IDENTITY_SECURITY_H

#include <arith_uint256.h>
#include <chain.h>
#include <node/historical_mining_readiness.h>
#include <uint256.h>

#include <cstdint>
#include <string_view>

namespace aurzola::security {

// Local block-template policy, not a new block validity or consensus rule.
struct ChainIdentityPolicy {
    int buried_anchor_height;
    std::string_view genesis_hash;
    std::string_view block1_hash;
    std::string_view buried_anchor_hash;
    std::string_view minimum_chainwork;
    bool production_block_creation_enabled;
};

// 2026-12-01 Q07C/Q07D-R2/Q07E-R2: independently maintained legacy Europa
// (Debian), Frankenstein (VPS1), and Phoenix (T620) agree on these values.
// Normal synchronized mining is permitted only after the local identity,
// peer and IBD interlocks pass. Stale-tip recovery is not an override.
inline constexpr ChainIdentityPolicy MAINNET_CHAIN_IDENTITY_POLICY{
    /* buried_anchor_height = */ 13000,
    /* genesis_hash = */ "3371d05fac15f3aa5ceb494538e736ea3b9fcb5c78613ef57c0abe3205ac44a3",
    /* block1_hash = */ "b4bfd0c47191b145e6a74fedc9398cf3b08102418fc23639cca263bb533104e7",
    /* buried_anchor_hash = */ "fec01c387598a2323026285963474e4d14e990e3b5a9d4cacae6f93bea847e07",
    /* minimum_chainwork = */ "000000000000000000000000000000000000000000000000000046e2d6b92b7d",
    /* production_block_creation_enabled = */ true,
};

// Caller holds cs_main when inspecting the live block index.
// The explicit policy parameter permits isolated positive and negative tests.
inline bool CanCreateProductionBlock(const ChainIdentityPolicy& policy,
                                     const CBlockIndex* tip, bool initial_download,
                                     bool has_peer)
{
    return xnuva::readiness::CanCreateProductionBlock(policy, tip, initial_download, has_peer);
}

// Local, explicitly opted-in recovery for one independently corroborated parent.
// This never changes IBD state, chain selection, proof of work or block validity.
struct StaleTipRecoveryPolicy {
    int height;
    std::string_view hash;
    std::string_view chainwork;
};
inline constexpr StaleTipRecoveryPolicy MAINNET_STALE_TIP_RECOVERY{
    14218,
    "ad8f55f54713dc1540eba5a11fc7bec838550edc94b8ca8ea86be7941340cc45",
    "00000000000000000000000000000000000000000000000000004726a4d035cc",
};

// Caller holds cs_main. The temporary recovery exception applies only to mining
// on this exact fully validated parent, never to a different or unknown tip.
inline bool CanRecoverStaleTip(const ChainIdentityPolicy& identity,
                               const StaleTipRecoveryPolicy& recovery,
                               const CBlockIndex* tip, const CBlockIndex* best_header,
                               bool loading, bool has_peer, bool opted_in, int64_t now)
{
    return xnuva::readiness::CanRecoverStaleTip(identity, recovery, tip, best_header,
                                               loading, has_peer, opted_in, now);
}

} // namespace aurzola::security

#endif // AURZOLA_CHAIN_IDENTITY_SECURITY_H
