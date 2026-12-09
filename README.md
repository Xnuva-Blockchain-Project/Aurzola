# Aurzola Core (AUZV)

Part of the XNUVA Blockchain Project.

## Development status

Aurzola Profundus (Transition Release 3 development, `1.0.0-transition3-dev`)
continues the historical Europa (ERA) blockchain. The current programme
is documentation and engineering reconciliation; no production release
is approved. See the [technical specification](programme/docs/AURZOLA-TECHNICAL-SPECIFICATION.md).

[Transition Release 1](https://github.com/Xnuva-Blockchain-Project/Aurzola/releases/tag/v1.0.0-rc1)
is the unstable experimental "Frankenstein" release: non-mining node testing only.
Retain existing Europa wallets and mining installations until a replacement is independently qualified and approved.

See the [Profundus register](programme/docs/AURZOLA-TR3-PROFUNDUS-REGISTER.md),
[branding checkpoint](programme/docs/AUZ-R01G-BRANDING-CHECKPOINT.md),
[documentation reconciliation](programme/docs/AUZ-R01H-DOCUMENTATION-REGISTER.md)
and [installation guide](INSTALL). The Release 2 register is historical evidence.

The development objective is a qualified production release.

The current development source is not approved for production deployment.
Mainnet template creation is conditionally permitted by the source's canonical-chain,
peer and synchronisation interlocks. This is not authorisation to deploy or mine
with this development branch.

## Project identity

- Cryptocurrency: Aurzola
- Ticker: AUZV
- Historical cryptocurrency: Europa (ERA)
- Smallest monetary unit: Princeps
- Plural monetary unit: Principes
- Atomic units per AUZV: 100,000,000

Princeps is named in memory of Prince,
a beloved companion of the project founder.

## Blockchain continuity

Aurzola is the continuation of the Europa blockchain.

Modernisation does not authorise a blockchain reset,
coin swap or arbitrary balance alteration.

Historical ownership, genesis, transaction history,
address compatibility and monetary rules must be preserved.

The proposed release includes a specific legacy recovery
mechanism which requires independent historical and
monetary qualification before production deployment.

## Monetary policy

- Historical issuance ceiling objective and `MAX_MONEY` range constant: 4,200,000 AUZV; lifetime issuance including recovery requires independent reconciliation.
- Original base subsidy: 10 AUZV.
- Mainnet subsidy halving interval: 210,000 blocks.
- Coinbase maturity: 20 blocks.

The existing development recovery policy must be qualified
against historical chain data and the lifetime issuance cap.

No adaptive lost-coin emission is activated by this release.

## Technology

- Modernised Bitcoin Core 31.1-derived foundation.
- Historical Scrypt proof-of-work compatibility.
- Shared modular XNUVA RandomX Engine.
- Native Qt graphical wallet.
- Shared modular localisation infrastructure.
- Independent software development and release lifecycle.

The development candidate configures a forward-only RandomX switch at height
19,000, after the historical recovery boundary at 18,000. This is not evidence
of live activation or permission to deploy.

Future development follows an independent project roadmap,
with selectively reviewed upstream security improvements
and continued upstream attribution.

## Engineering status

Earlier development builds recorded 156 cumulative regression passes; this is
historical evidence, not a count of current-candidate tests.

This does not constitute qualification of the final
branded release candidate.

The final release requires fresh regression testing,
historical blockchain replay, monetary reconciliation,
wallet compatibility, independent network acceptance,
proxy qualification, restart and recovery testing,
and sustained operation verification.

## Repository structure

The modernised application source is under aurzola-core/.

The active source directory is independently named for Aurzola. Some internal
build targets and implementation identifiers retain inherited names pending a
coordinated compatibility audit. Root src/, upstream snapshots and TAO
migration research are historical references, not the active application.

Active development branch:

development/aurzola-r01-branding

Preserved historical functional foundation: `20fc7ddd5933ffe6770b54f4815f93e368213f85`.
Selected Profundus reconciliation baseline: `20fb6063a59fafa989847276bceb522b8d6c82af`.
See the [documentation index](aurzola-core/doc/README.md) before using inherited material.

## Historical repository

https://github.com/Xnuva-Blockchain-Project/Europa

## Shared project components

https://github.com/Xnuva-Blockchain-Project/Xnuva-RandomX-Engine

https://github.com/Xnuva-Blockchain-Project/Localisation

## Engineering standards

https://github.com/Xnuva-Blockchain-Project/Golden-Standard-Modernisation

Reliability first. Release second.

## Licence and attribution

Distributed under the applicable MIT software licence.

Existing upstream copyright notices, third-party
licences and Git development ancestry are preserved.

## Project website

https://europazeus.org
