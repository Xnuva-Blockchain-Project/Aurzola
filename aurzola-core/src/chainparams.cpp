// Aurzola Profundus development source.
// UNTESTED / DO NOT RELEASE.

#include <chainparams.h>
#include <chainparamsbase.h>
#include <common/args.h>
#include <util/chaintype.h>

#include <cassert>
#include <memory>
#include <stdexcept>

static std::unique_ptr<const CChainParams> globalChainParams;

const CChainParams& Params()
{
    assert(globalChainParams);
    return *globalChainParams;
}

std::unique_ptr<const CChainParams> CreateChainParams(const ArgsManager&, const ChainType chain)
{
    if (chain == ChainType::MAIN) return CChainParams::Main();
    if (chain == ChainType::REGTEST) return CChainParams::RegTest({});
    throw std::runtime_error(
        "Unsupported Aurzola network: only mainnet and isolated regtest are enabled");
}

void SelectParams(const ChainType chain)
{
    SelectBaseParams(chain);
    globalChainParams = CreateChainParams(gArgs, chain);
}
