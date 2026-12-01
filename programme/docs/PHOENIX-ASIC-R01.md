# ASIC-R01 — Phoenix Scrypt rescue audit (2026-12-01)

Status: repository-side audit complete; local runtime inventory and upstream bridge qualification pending. No production deployment.

Baseline: 2bb1815eb17e068efb348d3a6d2cf3aa15c66b68 (main verified at audit).
Resilience module pin: 082379b78a55634a85a5eb6d497cd4ed78207a97 (programme P07/P08 and module tree inspected).
Scope: temporary development-host-only Scrypt solo mining. No changes to chain identity, monetary policy, difficulty, timestamps, validation, T620, Debian or VPS nodes. Do not merge into main before qualification.

## Source findings
- aurzola-core/src/rpc/mining.cpp: normal GBT rejects IBD; submitblock routes through ProcessNewBlock. Preserve normal GBT semantics.
- aurzola-core/src/node/cpu_mining.cpp: local readiness requires explicit mainnet mining opt-in, correct network, connected peer, matching validated tip and best header; uses BlockAssembler with live peer predicate and explicit stale recovery opt-in. Submission rechecks readiness, parent and PoW.
- aurzola-core/src/chain_identity_security.h: exact emergency parent height 14218, hash ad8f55f54713dc1540eba5a11fc7bec838550edc94b8ca8ea86be7941340cc45, chainwork 00000000000000000000000000000000000000000000000000004726a4d035cc. Allowed only when parent time is 2 hours to 7 days old; matching best header, script-valid tip, identity anchors, peer and not loading. Age is evaluated against parent block timestamp, not installation date. Neither new parent nor expired authorization may be silently admitted.
- aurzola-core/src/node/miner.cpp and miner.h: reuse existing BlockAssembler policy and coinbase construction; don't conflate stale tip permission with mandatory monetary recovery outputs.
- aurzola-core/src/kernel/chainparams.cpp and pow.cpp: mainnet 300-second spacing, 600-second timespan, adjustment every two blocks, bounded 4x adjustment, no mainnet minimum difficulty exception. At 14218 the next block 14219 inherits target; 14220 is a retarget. Actual new target depends on validated timestamps. CPU viability must be measured, not inferred from current difficulty alone.
- Mainnet recovery activation 18000 has mandatory coinbase outputs; GBT requires explicit era-recovery support. RandomX activation 19000; ASIC work must stop before incompatible template height. Regtest switches to RandomX at height 2, so targeted Scrypt testing requires a fresh regtest height 1 job or a test-only fixture.

## Reuse survey
Existing Xnuva-Mining-Module contains pinned reference repositories, not a ready Stratum server. Organization code search for Stratum returned no results; this is not an exhaustive search of all branches. Candidate external components:
- https://github.com/Tech1k/testnetpool.com — standard-library Python Scrypt Stratum server candidate; AGPL-3.0 license, review code/commit, isolate process, comply with license; no Litecoin MWEB assumptions may be imported into Aurzola.
- https://github.com/bhanuc/node-stratum-solo — old Node implementation with unpinned stratum dependency; not preferred.
- https://github.com/Neozonz/stratum-mining-litecoin — Python 2.7/Twisted/MySQL legacy pool; not preferred.
- https://github.com/ricmoo/nightminer — independent Scrypt Stratum client reference; not a server.
No dependency is selected or installed yet.

## R02 acceptance design
Prefer a separate local transport process plus narrowly scoped authenticated node-side template adapter, sharing native readiness and assembly logic. Do not add a global IBD bypass or automatically reauthorize parents. Require explicit local opt-in and fixed wallet-owned reward script; don't let Stratum worker select coinbase destination. Node supplies authoritative template/target, transactions and mandatory outputs; preserve witness data, extranonce semantics, byte order, and normal full validation. Distinguish share difficulty from actual compact target. Expire work and reject stale/duplicate/invalid shares; fail closed on changed parent, peer loss, expired permission, wrong algorithm or shutdown. No public listener or exposed wallet RPC. Stop ASIC when CPU is demonstrably viable, not at an assumed height. Before running hardware, review exact expiry and independent current tip evidence; any fresh authorization needs explicit review. Do not modify production nodes to gather evidence.

## R01 remaining runtime evidence
On development host: source/build paths and exact refs; active executable and version; local RPC reachability, chain, height, headers, chainwork, best block, tip time, IBD, connections; wallet ownership of intended development reward script locally (do not publish address, credentials, wallet secrets or RPC cookie); interface/port availability, Python and OpenSSL Scrypt support. ASIC purchased: L3+ model as reported; actual hardware/firmware/PSU condition pending arrival. No service or configuration changes in R01.
 
## R04 targeted gates
Simulated Stratum handshake/work/share; independent known Scrypt vectors and compact-target/endianness checks; fixed coinbase reward, full block serialization and normal node acceptance on isolated regtest; stale parent/expiry/peer-loss rejection; mandatory outputs fixture at 18000; algorithm cutoff at 19000; ordinary GBT still rejects IBD. No full regression rerun unless affected scope warrants it. Live block acceptance, independent propagation, wallet credit and sustained operation remain unqualified.
