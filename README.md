# Aurzola Core (AUZV) — Profundus

> [!IMPORTANT]
> **Current software:** Use the [Christmas Alpha v1.0.0-alpha.1](https://github.com/Xnuva-Blockchain-Project/Aurzola/releases/tag/v1.0.0-alpha.1) for downloads and the [main branch](https://github.com/Xnuva-Blockchain-Project/Aurzola/tree/main) for maintained source. Earlier release tags and superseded development branches are historical engineering checkpoints only, not supported versions for new installation or mining.

**Christmas Alpha · v1.0.0-alpha.1 · Published 12 December 2026**

Part of the [XNUVA Blockchain Project](https://github.com/Xnuva-Blockchain-Project).

Aurzola is an independently maintained, pure proof-of-work cryptocurrency continuing the historical Europa (ERA) blockchain. Profundus is the current modernised source on `main`. This is an experimental alpha, not a production-certified release.

## Download the Christmas Alpha

All three platforms were published together from the same reviewed application source.

| Platform | Download |
| --- | --- |
| Ubuntu x86-64 | [Linux archive](https://github.com/Xnuva-Blockchain-Project/Aurzola/releases/download/v1.0.0-alpha.1/aurzola-ubuntu-x86_64.tar.gz) |
| Windows x86-64 | [Windows archive](https://github.com/Xnuva-Blockchain-Project/Aurzola/releases/download/v1.0.0-alpha.1/aurzola-windows-x86_64.tar.gz) |
| Apple Silicon macOS ARM64 | [Portable application](https://github.com/Xnuva-Blockchain-Project/Aurzola/releases/download/v1.0.0-alpha.1/aurzola-macos-arm64-portable.zip) |

[Official pre-release and release notes](https://github.com/Xnuva-Blockchain-Project/Aurzola/releases/tag/v1.0.0-alpha.1) · [SHA-256 checksums](https://github.com/Xnuva-Blockchain-Project/Aurzola/releases/download/v1.0.0-alpha.1/SHA256SUMS)

Verify the published checksums before running the software. The macOS bundle is ad-hoc signed, not Apple-notarized; Windows uses the non-IPC build. Ubuntu requires the runtime prerequisites in the [packaging workflow](.github/workflows/aurzola-alpha-package.yml).

> [!WARNING]
> Experimental live-mainnet software. AUZV has real monetary value and defects may cause permanent loss. Back up your existing wallets securely and retain original copies. Use only funds you can afford to lose. Never expose RPC to the internet. The chain may remain stalled and transactions may remain unconfirmed indefinitely. Official production qualification remains outstanding.

## Quantum Shield and scheduled network milestones

**Quantum Shield is scheduled at block 15,000; not yet active at publication.** Protected receiving and spending remain unavailable until confirmed activation and synchronization safeguards pass. Ordinary historical outputs are not automatically protected. Network-wide enforcement requires coordinated upgrades of relevant validators and miners. Do not use protected funds before operational qualification.

| Height | Scheduled milestone |
| --- | --- |
| 15,000 | Quantum Shield; protected authorisation cost 1, block budget 16 |
| 18,000 | Historical restitution: 4,931 outputs of 10 AUZV (49,310 AUZV) |
| 19,000 | Forward-only RandomX proof-of-work activation; epoch length 2,048 |

Historical Scrypt proof of work continues before block 19,000. Controlled ASIC stale-tip recovery is deferred; existing difficulty, synchronization checks and historical consensus are preserved. These source schedules do not constitute evidence of live activation.

## Project identity and monetary policy

- Cryptocurrency: Aurzola (AUZV), formerly Europa (ERA).
- Consensus: pure proof of work; no proof of stake.
- Smallest monetary unit: Princeps (plural Principes); 100,000,000 atomic units per AUZV.
- Established monetary ceiling: 4,200,000 AUZV; lifetime issuance including restitution remains subject to independent reconciliation.
- Original base subsidy: 10 AUZV; halving interval: 210,000 blocks; coinbase maturity: 20 blocks.

Princeps is named in memory of Prince, a beloved companion of the project founder.

Modernisation does not authorise a blockchain reset, mandatory coin swap or arbitrary balance alteration. Historical ownership, genesis, transaction history, address compatibility and monetary rules remain preserved. No adaptive lost-coin emission is activated by this release.

## Technology and qualification

- Modernised Bitcoin Core 31.1-derived foundation with independent development and selectively reviewed upstream security improvements.
- Shared modular Quantum Shield, RandomX, native CPU mining, resilience and localisation infrastructure.
- Native Qt graphical wallet, CLI, daemon and wallet utility.
- Uminta is a reference for shared qualified technology, not a replacement for Aurzola's pure-PoW consensus.

The exact alpha application source is [`ccb29c935ed5`](https://github.com/Xnuva-Blockchain-Project/Aurzola/commit/ccb29c935ed55e226eabcd4d660f862bebc84b15). All three platform builds and native isolated smoke checks passed. The release workflow verified the three archives and checksums before simultaneous publication.

- [Cross-platform compilation](https://github.com/Xnuva-Blockchain-Project/Aurzola/actions/runs/49005450972)
- [Packaging and native smoke evidence](https://github.com/Xnuva-Blockchain-Project/Aurzola/actions/runs/49009506507)
- [Publication evidence](https://github.com/Xnuva-Blockchain-Project/Aurzola/actions/runs/49010278676)
- [Detailed alpha release notes](programme/release/alpha/RELEASE-NOTES.md)

Independent review accepted the corrective source and applicable inherited Uminta Shield qualification. Historical reserved-output inventory passed through block 14,218. Focused runtime refusal-path evidence, independent default canonical synchronization, coordinated validator/miner upgrades, incremental pre-activation inventory and actual Aurzola protected receiving and spending remain outstanding. The alpha is not a substitute for the [Golden Standard](https://github.com/Xnuva-Blockchain-Project/Golden-Standard-Modernisation) production gates, including operational Quantum Shield and sustained network operation.

## Source and history

The active application is under `aurzola-core/`. Root `src/`, upstream snapshots and TAO migration research are historical references. Some inherited internal identifiers remain for compatibility.

- Current maintained branch: [main](https://github.com/Xnuva-Blockchain-Project/Aurzola/tree/main).
- [Profundus register](programme/docs/AURZOLA-TR3-PROFUNDUS-REGISTER.md) and [technical specification](programme/docs/AURZOLA-TECHNICAL-SPECIFICATION.md).
- [Previous Phoenix main-branch README and 8 December modernisation announcement](programme/docs/AURZOLA-PHOENIX-MAIN-README-20261208.md) (preserved historical record).
- [Frankenstein experimental release](https://github.com/Xnuva-Blockchain-Project/Aurzola/releases/tag/v1.0.0-rc1) (historical, non-mining release).
- [Historical Europa repository](https://github.com/Xnuva-Blockchain-Project/Europa).
- [RandomX transition qualification record](programme/docs/AURZOLA-TR2-RANDOMX-ACTIVATION.md).
- [Documentation index](aurzola-core/doc/README.md); earlier [INSTALL](INSTALL) instructions are historical and may not reflect this alpha.

The 8 December decision to resume independent modernisation remains in force. Any future voluntary migration to Uminta is subject to qualification, activation, verified entitlements and reconciliation. No holder should send coins, wallet files, private keys or recovery phrases in anticipation of a swap.

## Shared project components

- [XNUVA RandomX Engine](https://github.com/Xnuva-Blockchain-Project/Xnuva-RandomX-Engine)
- [Localisation](https://github.com/Xnuva-Blockchain-Project/Localisation)
- [Uminta](https://github.com/Xnuva-Blockchain-Project/Uminta)

## Licence and project website

Distributed under the applicable MIT software licence. Existing upstream copyright notices, third-party licences and Git ancestry are preserved.

https://europazeus.org

Reliability first. Release second.
