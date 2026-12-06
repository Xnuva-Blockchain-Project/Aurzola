> [!IMPORTANT]
> **XNUVA Blockchain Project — Strategic consolidation announcement (6 December 2026)**
>
> The project has decided to consolidate its six independent currency modernisation programmes — Aurzola, Denzuve, Duprezo, Asveru, Sestovi and Numoneta — into a single new cryptocurrency, **Uminta**, built on the existing Profundus engineering foundations.
>
> Maintaining six independent native clients creates substantial duplication in consensus engineering, security maintenance, integration testing and infrastructure. Consolidation allows the project to concentrate its resources on one maintainable codebase, rigorous qualification and long-term network sustainability.
>
> Independent feature development for these six currencies is frozen under the new policy. Their repositories, histories, existing source and qualification evidence will be preserved. This is a development and repository policy change, **not an announcement of a blockchain shutdown, confiscation, forced conversion or alteration of existing balances**.
>
> Uminta is a new blockchain under development, not a production-ready currency. The project intends to provide voluntary migration opportunities, including preservation of recognised Numoneta historical restitution obligations, subject to verified entitlements, security and accounting qualification, and applicable regulatory requirements. No conversion rates, launch date or guaranteed redemption are being announced. Unclaimed migration and restitution reserves will remain inactive.
>
> **No action is required from holders at this time. Do not send coins, wallet files, private keys or recovery phrases in anticipation of a swap.** Any future migration procedure will be announced separately through official project channels after qualification.
>
> Shared engineering modules and historical restitution work remain outside the independent currency-development freeze. This notice does not authorise changes to live nodes, mining or existing wallet custody.
>
> *E pluribus unum.* — XNUVA Blockchain Project

# Aurzola Core (AUZV) — Phoenix

**Transition Release 2 | Current main branch**

Part of the [XNUVA Blockchain Project](https://github.com/Xnuva-Blockchain-Project).

Aurzola is the continuation of the historical Europa (ERA) decentralised
proof-of-work cryptocurrency. Phoenix is the current maintained source
baseline, succeeding the experimental Frankenstein release.

## Release status

| Generation | Status |
| --- | --- |
| Frankenstein — Transition Release 1 | Historical experimental, non-mining release; [protected archive branch](https://github.com/Xnuva-Blockchain-Project/Aurzola/tree/archive/frankenstein-release-1) and [v1.0.0-rc1](https://github.com/Xnuva-Blockchain-Project/Aurzola/releases/tag/v1.0.0-rc1). Not the maintained release line. |
| Phoenix — Transition Release 2 | Current maintained source on [main](https://github.com/Xnuva-Blockchain-Project/Aurzola/tree/main), focused on network recovery, mining, wallet continuity and operational resilience. |
| Profundus — Release 3 | Next-generation [development branch](https://github.com/Xnuva-Blockchain-Project/Aurzola/tree/development/profundus-r5-independence), pursuing independent architecture and Quantum Shield integration. Not a production release. |

Phoenix's presence on main does not itself certify every Golden Standard
release gate. Consult the [GitHub Releases page](https://github.com/Xnuva-Blockchain-Project/Aurzola/releases)
for published packages and their release-specific instructions. A Phoenix
tagged binary release has not yet been published there as of 2 December 2026.

## Phoenix capabilities and network recovery

- Historical Europa blockchain and wallet continuity.
- Native Qt graphical wallet, wallet migration and blockchain recovery tooling.
- Historical Scrypt proof-of-work compatibility and native mining support.
- Shared modular XNUVA RandomX Engine and resilience infrastructure.
- Chain-identity, connectivity, synchronisation and mining-readiness checks.
- Explicitly opted-in, constrained stale-tip recovery for the permitted
  chain parent; not a general bypass of consensus or validation rules.
- RPC, transaction indexing and blockchain explorer integration.

Mainnet mining is no longer categorically disabled in the Phoenix source.
Native CPU mining requires explicit opt-in and applicable readiness checks;
block-template creation remains subject to chain identity and safety gates.
The network recovery programme is distinct from a completed, independently
qualified production release.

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

Aurzola preserves the Europa blockchain. Modernisation does not authorise
a blockchain reset, coin swap or arbitrary balance alteration.

Historical ownership, genesis, transaction history, address compatibility
and monetary rules must be preserved. The separately specified legacy
recovery mechanism at height 18,000 requires historical and monetary
qualification; it is not discretionary balance redistribution.

## Monetary policy

- Maximum lifetime issuance: 4,200,000 AUZV.
- Original base subsidy: 10 AUZV.
- Mainnet subsidy halving interval: 210,000 blocks.
- Coinbase maturity: 20 blocks.

The legacy recovery policy must be qualified against historical chain data
and the lifetime issuance cap. No adaptive lost-coin emission is activated
by this release.

## Proof-of-work transition

Phoenix retains historical Scrypt validation before the scheduled RandomX
boundary. The main branch configures the following forward-only sequence:

| Block height | Proof of work / milestone |
| --- | --- |
| Before 18,000 | Historical Scrypt |
| 18,000 | Legacy recovery boundary under Scrypt |
| 18,001–18,999 | Scrypt |
| 19,000 onward | Scheduled RandomX activation in the Phoenix source |

The configured RandomX epoch length is 2,048 blocks. This is a source
configuration, not evidence that the live network has reached the activation
height or that the transition has been independently qualified.
Network readiness, historical replay, recovery accounting and coordinated
activation remain essential. Legacy Scrypt-only nodes cannot validate the
post-activation RandomX chain.

See the [RandomX transition qualification record](programme/docs/AURZOLA-TR2-RANDOMX-ACTIVATION.md).

## Engineering and qualification

Phoenix builds on the modernised Bitcoin Core 31.1-derived foundation,
shared localisation infrastructure and independent software development
and release lifecycle.

The preserved functional foundation achieved 156 cumulative regression
passes across development builds. Subsequent Phoenix resilience batches
have additional targeted evidence; neither establishes full qualification
of every later commit.

The Golden Standard requires exact-candidate regression, historical replay,
monetary reconciliation, wallet compatibility, independent live-network
block acceptance, wallet credit and treasury accounting where applicable,
restart/recovery and 24–48 hours of sustained operation before production
release approval.

- [Release 2 requirements register](programme/docs/AURZOLA-TR2-REGISTER.md)
- [Phoenix resilience P05–P06](programme/docs/PHOENIX-RESILIENCE-P05-P06.md)
- [Phoenix resilience P07–P08](programme/docs/PHOENIX-RESILIENCE-P07-P08.md)

## Repository structure and building

The active application source is under `aurzola-core/`. Root `src/`,
upstream snapshots and TAO migration research are historical references,
not the active application. Inherited implementation identifiers remain
where required for compatibility pending coordinated review.

The [INSTALL file](INSTALL) contains the earlier Transition Release 2
development build instructions. Its mining-status statements are historical
and must not be used as the current Phoenix mining policy. Use isolated
build and test environments, retain secure wallet backups, and do not
overwrite historical wallet or blockchain data.

Current maintained branch: `main`.
Future independent development: `development/profundus-r5-independence`.

## Historical repository

[Europa](https://github.com/Xnuva-Blockchain-Project/Europa)

## Shared project components

- [XNUVA RandomX Engine](https://github.com/Xnuva-Blockchain-Project/Xnuva-RandomX-Engine)
- [Localisation](https://github.com/Xnuva-Blockchain-Project/Localisation)

## Engineering standards

[Golden Standard Modernisation](https://github.com/Xnuva-Blockchain-Project/Golden-Standard-Modernisation)

Reliability first. Release second.

## Licence and attribution

Distributed under the applicable MIT software licence.

Existing upstream copyright notices, third-party licences and Git development
ancestry are preserved. Future development follows an independent project
roadmap, with selectively reviewed upstream security improvements and
continued upstream attribution.

## Project website

https://europazeus.org
