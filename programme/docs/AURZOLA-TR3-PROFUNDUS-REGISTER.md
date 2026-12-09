> **9 December 2026 reconciliation note: the six-currency programme and reference-implementation descriptions below record the original December 1 intake. Current Aurzola work uses Uminta as an engineering reference, not as a source of consensus, monetary, staking or network identity. See [current technical specification](AURZOLA-TECHNICAL-SPECIFICATION.md) and [documentation register](AUZ-R01H-DOCUMENTATION-REGISTER.md). Historical names, ticker claims and test outcomes in this register are not new release approvals.**

# Aurzola Profundus — Transition Release 3 development register

Established 2026-12-01. Status: DEVELOPMENT ONLY; Phoenix recovery and production qualification remain separate.

## PRF-A baseline evidence

- Verified main and initial Profundus branch: 2bb1815eb17e068efb348d3a6d2cf3aa15c66b68.
- Phoenix resilience and qualification branches pointed to that commit at intake. ASIC rescue branch is separate (460d54bc5abfa7e4ea2a8465621880d1a6b4ac18).
- Historical Release Protection and Historical Tag Protection rulesets reported active; main itself reported protected=false. No changes to rulesets, main, tags, releases or deployment.
- Existing issue #2: GUI worker control height and adaptive hashrate/chart label presentation; #3: identity and compatibility audit.
- Source build root: aurzola-core/. Do not confuse it with legacy src/, modern-core (Bitcoin upstream gitlink), or upstream-bitcoin-core-31.1. Retain historical source and provenance pending dependency audit.

## Module inventory

Observed branch heads are discovery evidence only, NOT selected upgrades. The effective Phoenix build pins take precedence over the older TR2 candidate manifest.

| Repository | Observed main head | Existing Phoenix pin / status |
|---|---|---|
| Xnuva-RandomX-Engine | 276c6d0a09573f26662e44719f639a761dfc880a | 908a466710c252cc7f19563018d0924f24658d5c (CMake) |
| Xnuva-Difficulty-Resilience | b84294fc63fff232b7461d4578853370375a3b82 | 082379b78a55634a85a5eb6d497cd4ed78207a97 (CMake, verified commit) |
| Xnuva-Mining-Module | 066ffffc8102117684ea1ed261313d984848e779 | 57fbf4ad24149f08f6ff51f7052c195653aabc1f (optional CMake integration) |
| Localisation | 7d427426c81537e9e628e9ccf70ed3404824ea5f | 73233b44e093f07a3a43dded29f9fc06cc71d6a2 (gitlink) |
| Xnuva-Migration-Module | 514632afaf20a43df73faac3070d33503556d229 | prior candidate 7c74a5b54a18d4bddc112522d43d048f05600285; effective integration not established by intake |
| Binary-Builder | e1db67fc36094f55e3f7941e804761ffd4d6d4a9 | prior candidate ca217d5ad38f2f2e1745b896a24e02d634d57c0d |
| Xnuva-Proof-of-Stake-Engine | eaff3cf244761035dddb16980e0c289a5efccbce | future Sestovi/Asveru integration; no Aurzola PoS change |
| Golden-Standard-Modernisation | 15cd31b746cda17af56d2a92715f0b160be8c11d | standards reference |
| Xnuva-QuantumShield | d35783e57c727fc134aa42080a53d6f47d977ff5 | research branch research/ml-kem-security-review at 343daac8f3507248311e9344bd7e8ca9e828a794; no production integration |

Operational recovery and treasury accounting: existing implementation to be mapped across node and service adapters; no new repository or replacement module presumed.

## Quantum Shield intake

Research commit tree contains verify.hpp, hybrid.hpp, openssl_provider.hpp, corresponding implementations and contract/lab tests, a CMake library and separate lab build, and research documents. Refer to pinned [chain integration requirements](https://github.com/Xnuva-Blockchain-Project/Xnuva-QuantumShield/blob/343daac8f3507248311e9344bd7e8ca9e828a794/docs/CHAIN-INTEGRATION-REQUIREMENTS.md), [qualification roadmap](https://github.com/Xnuva-Blockchain-Project/Xnuva-QuantumShield/blob/343daac8f3507248311e9344bd7e8ca9e828a794/docs/QUALIFICATION.md) and [wallet migration design](https://github.com/Xnuva-Blockchain-Project/Xnuva-QuantumShield/blob/343daac8f3507248311e9344bd7e8ca9e828a794/docs/STARSHIP-WALLET-MIGRATION.md). Earlier Starship terminology refers to the TR3 quantum workstream; programme codename is Profundus. All QS-001 through QS-009 remain OPEN. OpenSSL lab self-round-trips are not independent known-answer tests. ML-KEM is key establishment, not transaction signatures. No production provider selection, dependency upgrade, consensus or wallet activation authorised.

## Independent architecture policy

No wholesale upstream rebase. Preserve licence, copyright and ancestry; selectively assess and port security fixes with provenance, compatibility review and tests. Generic shared code uses currency-neutral terminology; coin adapters own genesis, monetary policy, address formats, chain identity, consensus and activation. Classify identities A generic, B currency-specific, C historical/protocol/compatibility, D attribution; do not mass rename. Existing TR2 module boundary document is a starting point, not a substitute for source audit.

Six independent currencies: Aurzola (AUZV), Denzuve (DZUV), Duprezo (DPZE), Sestovi (SEZQ), Asveru (ASVR), Numoneta (NUMT). Numoneta requires separate revival qualification. No merger or inherited activation parameters. Princeps / Principes is display nomenclature only; preserve atomic precision, amounts and monetary rules.

## Batch register

| Batch | Status | Next evidence |
|---|---|---|
| PRF-A | initial repository inventory recorded | finish source/dependency mapping and recover operational adapters |
| PRF-B | initial build identity findings available | classify symbols and cross-references, compatibility plan |
| PRF-C | pending | pin audit, compare existing module interfaces |
| PRF-D | research recovered | review API/provider failure, threat model and independent vectors |
| PRF-E | pending | targeted source rebranding, no global replacement |
| PRF-F | issue intake complete | GUI and denomination implementation |
| PRF-G | policy established | maintenance procedures, dependency/security register |
| PRF-H | pending | integration build and targeted qualification |

Golden Standard: real network acceptance, wallet credit and accounting, treasury where applicable, restart/recovery, history preservation, 24–48h sustained operation and security qualification. During development test changed/affected functionality; final integrated release qualification remains mandatory. No chain reset, monetary change, forced migration, premature activation, weakening validation or production disruption. Native compilation and runtime qualification are deferred while Phoenix rescue occupies the development machine. No native tests were performed during this inventory.

## Mandatory deep rebranding and commonality gate

Owner approved 2026-12-01. [Acceptance criteria and delivery sequence](PROFUNDUS-IDENTITY-COMMONALITY-GATE.md) are required alongside Quantum Shield, not optional post-release cleanup. All ID-01–ID-06 remain OPEN.

## F3P — release convergence checkpoint (2 December 2026)

Evidence reviewed at corrective source ce208f007423e7e5b3361796c6b9f96e65bb29df.
F3M–F3O replacement run 46920347221 passed both native architectures
(x86-64 job 143599731508; ARM64 job 143599730814). Both logs report 206
checks (77 valid, 122 invalid, 7 malformed), import fault and recovery
PASS and identical corpus SHA256
86cec6fc51709d9742819459a88b1a3b8f1d7a27ac164792a2a57ddc6164cfde.
The original context-schema defect and five unsupported oversized-context
cases are documented in the crypto contract. Same OpenSSL implementation;
no independent-provider or production activation claim. Integrated native
run 46920347284 remains in progress at this checkpoint.

R4G merged core run 46841072774 and GUI run 46841073089 (both localisation
modes) report successful jobs. This is historical build evidence, not
final consolidated identity qualification. ID-01–ID-06 remain open.
R5C–R5E crosswalk records 17 shared modules (8 repositories, 9 staged
exports); four in-tree QS candidate libraries are subcomponents, not
additional shared modules. No repository creation or pin changes here.

Convergence priorities, not new features:
1. Record the exact integrated native result; resolve genuine failures.
2. Close remaining identity disposition/compatibility and module export
   evidence; use the existing review queue and GSH/ERH crosswalk.
3. Obtain actual isolated historical evidence and independently review
   the protected wire format and resource policy before live integration.
4. Close native production validation, encrypted wallet/migration, peer
   fault propagation, and treasury gaps under the existing D3–D7 gates.
5. Freeze only when implementation is ready; fresh build, isolated T620
   integrated campaign, authorized activation and Golden Standard real
   network and sustained operation evidence before production release.

Use this register as the rolling checkpoint. Record exact source/run IDs
and affected tests, avoid redundant tests and new module proliferation.
No production code, consensus, activation, Phoenix or release changes.

## F3W–F3X — native diagnostic convergence (2 December 2026)

F3W corrective source f07e83b1e7f347e51346e7fb58c479d50de3fa47: campaign evidence run 46932498543
and native core smoke run 46932498476 both passed. Native job verified
candidate compilation, canonical diagnostic target filenames, affected
PoW tests, adapter and validation candidate tests. The separate core job
was intentionally skipped on this branch. The three standalone diagnostic
executables were built but their execution was not evidenced by F3W.

F3X adds execution of the three already-built diagnostics to the same
consolidated CI job, with a bounded step timeout. No second build within
the job, production code, reference vectors, consensus rules or activation
changes. F3X runtime result remains pending until the new workflow passes;
no historical, identity, Quantum Shield production or Golden Standard gate
is closed by these offline tests.

## F3Y — staged module export qualification (2 December 2026)

F3X source d676d1f8485b12c89f6b62ceffdd1d47c2f24ed6, run 46933656581 completed successfully at
17:45:19 UTC. All three standalone diagnostics executed successfully,
plus affected PoW and native adapter suites. No repeat required solely
for documentation or export preparation.

ERH-02 shared module register (blob 9198bb394c4023413158764ecca4e5878a6da29a)
records eight repositories and nine staged export packages. All nine exact
package snapshots were inspected for CMake, licence, tests and install
structure. F3Y adds a separate path-scoped workflow to build, test, install
and exercise the installed CMake targets via a clean downstream fixture
using the existing contracts. Dependency order preserves MOD-09 before
MOD-10, and MOD-14 before MOD-16. Debug builds keep fixture assertions
active. Runtime evidence pending. This is staged export preparation, not
independent repository qualification or a second currency integration.
Repository creation remains deferred to the agreed workstation session.
No live node, core code, dependency pin, activation or monetary changes.
Identity and production gates remain open.

## F4A–F4B1 — actual protected block connection (development only)

Start from F3Y 5dc1170ce4530cb78798bec1800e80e7cc88d98b; staged exports run 46935085351 passed.
Reuse the existing candidate block session, provider, authenticated coin
view, transaction commitments and legacy validation. Add an explicit internal
regtest fixture option, disabled by default and not exposed via CLI/RPC.
The test harness requires disposable in-memory databases and no custom
datadir; non-regtest and disabled-QS builds refuse the option. The fixed
fixture v2/32 encoding and work values are not production parameters.
Execute the session inside normal ConnectBlock before coin updates, including
actual chain connection, preserving legacy script checks. Candidate rejection
uses native invalid state; local provider failure uses Error and must not mark
an otherwise valid block failed. The new fixture submits corrupt and valid
blocks, injects provider failure, checks tip/index/UTXO invariants and retries
the same block. Existing dry-run and adapter tests retained. CI pending.
No production activation, witness identifier, fee policy, mempool or wallet
schema selected. Mainnet history, resource review, independent provider and
production wallet/mempool/relay integration remain mandatory. Do not enable
protected receiving or use real funds.

## M04 — Independent module imports (2 December 2026)

MOD-09 through MOD-17 are now independent repositories, with exact published commit and tree pins recorded in `aurzola-core/cmake/ProfundusModulePins.json`. All thirteen native header blobs match the imported package headers. Native CMake targets prefer the independent pinned header sources; local byte-identical mirrors remain for direct-source tooling and fail closed on divergence. No module algorithms or consensus parameters changed. Existing standalone export evidence is retained; only affected integration checks are required. Campaign inventory now records thirteen configured direct dependencies including existing RandomX, resilience, mining and localisation. Build and integration qualification pending CI; no release or activation authorised.

## F4B2 — native admission and template integration (fixture only)

M04 native qualification passed run 46949700193 at 5eb1d68; campaign evidence passed run 46947966551. Reuse the explicit disposable regtest enforcement option and existing hybrid adapter for single and package admission through PolicyScriptChecks. Witness-invalid results use witness-specific rejection, local provider faults remain Error, and legacy flags are retained per unrelated input. The fixture uses nonstandard regtest policy; production relay rules are not selected. Mining counts authenticated protected prevouts across selected chunks against the same fixture block budget and forces final template validation. Extend existing connected fixture with corrupt/failed/preview/successful mempool submission, valid template inclusion, provider-fault template refusal and mined transaction removal. Targeted CI pending. Multi-peer relay, cumulative package/resource and reorg evidence, final wire encoding, production wallet and activation remain open. No mainnet or Phoenix changes.

## F4C1–C2 — native encrypted-wallet bridge and actual backup-to-spend

F4B2 passed native 46956337371 and campaign 46956337345 at 1835ad7. Compile existing encrypted record adapter into the native wallet library. Add an explicitly isolated regtest bridge using the actual CWallet encryption-key callback under chain/wallet locks. The owner must be an encrypted detached descriptor fixture with crypted keys; sidecar is distinct, and no production wallet DB records are written. Generate a fresh independent envelope wrapping key per record, wrap using domain-separated native master-derived fixture key and native CBC, authenticate via existing inner AEAD. Atomic sidecar record pair, real CWallet and sidecar backup/reopen, wrong passphrase and locked wallet rejection, fee approval, actual tip and sequence-lock checks, complete native signing then existing mempool/template/block lifecycle. No production schema, wallet balance registration, fundable address or automatic migration chosen. CI pending. Both backups are required; no fresh-process/power-loss claim. Production wallet compatibility, independently reviewed key custody, ownership/rescan, voluntary migration UI and activation remain open.

## F4C3–C5 — explicit ownership reconciliation and voluntary migration

F4C1–C2 passed native 46960375034 and campaign 46960375048 at 1df14f7. Extend the isolated CWallet sidecar bridge with bounded explicit outpoint reconciliation, verified/unverified confirmed, reserved, immature and observed pending buckets (not global wallet balance), duplicate rejection and native monetary bounds. Add one-input confirmed wallet-owned legacy migration preview and explicit approval, recovered destination, optional wallet-owned change, native signing, fee cap, current tip/finality/sequence/conflict checks and no broadcast or automatic credits. The existing connected test now funds an ordinary wallet address, previews and signs an explicit migration, submits separately and verifies pending/confirmed/locked/reserved/spent observations across the native chain. This is not complete wallet discovery, old-client compatibility, production accounting, rescan or reorg qualification. CI pending. No activation or Phoenix changes.

## F4C6 / F4D1 — reorg reconciliation and read-only operator status

F4C3–C5 passed native 46963710444 and campaign 46963710428 at 1406448. Protected preview/sign now refuses a coin locked by the wallet or reserved by a mempool spend. Extend existing connected fixture with actual native disconnect/reconsider and UTXO/mempool reconciliation, refusal to reuse approval while reserved, and tip-bound status. Extend existing getquantumshieldinfo RPC with additive versioned chain/tip, candidate capabilities, explicit fixture scope and production activation status. Retain existing fields and inactive production values; ordinary regtest and internal fixture status tested through registered RPC. No wallet addresses, keys or balances exposed; no activation or modification through RPC. GUI/treasury/explorer consumers, full rescan, production custody, history and activation remain open. CI pending; Phoenix untouched.

## F4D2–D5 — operator consumer boundary

F4C6/D1 native run 46968231172 and campaign 46968231153 passed at 1850dc63. F4D2 status consumer run 46972054970 passed at a2424996. F4D3–D5 initial external consumer projection at 89705f17 adds explicit caller-verified node identity and matching chain/height/tip requirements for explorer and treasury display; stale, mismatched, unknown, fixture and unsupported states return unknown. No provider internals, balances, key material, payment authorisation or accounting changes. The caller must verify genesis and obtain a current independent tip observation; a boolean assertion alone is not authentication. Actual external service wiring and native Qt live status integration remain open. Targeted CI pending; no production activation or Phoenix changes.

## F4D3 native GUI status — explicit refresh

External projection at 89705f17 passed campaign 46974651560 and consumer 46974651681. Native overview now starts unknown, reads the local getquantumshieldinfo RPC only when the operator selects Refresh, validates the v1 inactive/fixture contract, resets on model replacement or RPC failure and never advertises active protection. Explicit refresh is synchronous; no automatic polling or claim of freshness between refreshes. GUI test exercises the no-model and attached-model states, allowing unavailable if the test RPC is not registered. Consolidated GUI CI enabled in both catalogue modes. Code/test source 13d41a71; qualification pending. External service wiring and production activation remain open. No Phoenix changes.

## F4D4–D5 — local operator observation transport

F4D3 native run 46976803996, GUI run 46976804168 (both localisation jobs) and campaign run 46976803976 passed at 13d41a71. F4D4–D5 adds a local read-only CLI observer at 6cfe2250: fixed RPC allowlist, absolute operator-supplied executable/datadir, loopback, bounded timeouts, mainnet genesis pin from chainparams, non-IBD chain identity and matching before/status/after height and tip. An observation is display-only and must not authorise payments or be cached as live. CLI configuration and executable must be trusted; this is not a cryptographic authentication protocol. Offline tests exercise wrong genesis, IBD, changing tip, timeout and forbidden RPC. Example staging invocation: python3 programme/qualification/profundus-batch/quantumshield_status.py --observe explorer --cli /absolute/path/to/aurzola-cli --datadir /absolute/path/to/isolated/datadir (treasury uses --observe treasury). No deployed service changes: the EZHScan repository README identifies a staging snapshot rather than an audited live copy; production publisher sources and no-wallet data-node availability need verification before deployment. Do not copy wallet RPC credentials into public web processes. Qualification pending. Phoenix, wallet accounting and mainnet activation unchanged.

## F4E1 — native recovery fault qualification

F4D4–D5 at 6cfe2250 passed campaign run 46980440562 and consumer run 46980440558. F4E1 at 63504e1d extends the existing native connected fixture: restore a separate sidecar backup, delete its envelope in a committed SQLite transaction, require confirmed value to remain observed but unverified and refuse preview/sign, then verify the untouched matched backup. Exercise native wallet passphrase rotation, rejection of the superseded passphrase, recovery of the same protected approval using the new passphrase, and rotation back. Test-only changes; existing protected transaction lifecycle supplies the subsequent spending evidence. No new production storage schema, recovery UI, actual fresh-process or power-loss recovery, wallet rescan, independent custody review or mainnet activation evidence. Targeted CI pending; Phoenix untouched.

## F4E2 — funded backup consistency and mismatched wallet identity

F4E1 at 63504e1d passed native 46982593203, campaign 46982593102 and both GUI localisation jobs in 46982593130. F4E2 at 3ca7a392 extends the existing disposable connected fixture with paired backup after actual protected funding, closes both wallet and sidecar DB objects, loads the backup pair, verifies locked/wrong-passphrase behavior and reconciles the same funded outpoint and chain tip after unlock. An independently encrypted unrelated wallet using the identical passphrase must not authenticate the sidecar or make the observed value available. Existing subsequent native protected spend uses the reopened pair. This is a same-process close/reopen against the retained chain, not fresh-process, crash/power-loss, full history rescan or production key custody qualification. No schema, consensus, activation, live wallet or Phoenix changes. CI pending.

## F4E3 — separate-process recovery qualification

F4E2 at 3ca7a392 passed native 46988833346, campaign 46988833309 and both GUI jobs in 46988833632. F4E3 introduces an explicitly selected two-phase native fixture (570f5e1b; CI harness 2268a806). Writer exits after backing up encrypted owner and sidecar SQLite databases and public commitment; reader runs in a new test executable process, restores copies into disposable directories, refuses incorrect passphrase, authenticates original commitment, funds it on a newly created isolated regtest chain, signs and submits a protected spend and verifies native mined UTXOs. CI runs both phases with a private temporary directory and cleans up. No historical chain persistence, original funded-chain rescan, crash/power-loss or production custody qualification claimed. Existing fixture enforcement remains internal; no consensus, production wallet or Phoenix changes. CI pending.

## T620 convergence — single integrated qualification campaign

F4E3 native run 46991866988 passed at 2268a806 (2026-12-02 23:29 UTC). Campaign 46991841800 and GUI 46991841966 passed at 570f5e1b; the superseded native run was cancelled. The owner directs one broad T620 campaign rather than additional repeated qualification batches. The final runner now includes the existing three offline diagnostic executables and both explicitly selected F4E3 processes from the same native build, with private disposable backup storage and fail-closed result accounting. This fills an orchestration gap, not new cryptography or a new recovery test. See [T620 handover](PROFUNDUS-T620-HANDOVER.md). Targeted runner verification pending. The current source is still an integration candidate: fault-injection builds are not distributable, mainnet Quantum Shield enforcement and production custody are not implemented, and historical compatibility and independent review remain open. No Phoenix or live-node changes.

## Mainnet convergence — actual network staging from the same T620 build

The integrated runner contract passed run 47000320584 at a6a6decd. Inspection of src/test/CMakeLists.txt confirms fault injection is linked only into test_bitcoin, not the node executables. Add an explicit mainnet staging command reusing the recorded daemon and CLI hashes, independently pinned mainnet anchor and genesis, fresh wallet-disabled datadir, explicit peers, full historical script verification, clean shutdown and offline restart. No extra native compilation or synthetic test batch. This is actual mainnet history and restart evidence, not live protected-output enforcement or a production wallet implementation. Script execution pending on T620. No Phoenix changes, activation parameters or release tags.

## T620 localisation clean-tree correction (3 December 2026)

T620 compiled all native, GUI and diagnostic binaries at 226d7298. Post-build verification refused five untracked Python bytecode files under modules/localisation/tools/__pycache__; localisation HEAD matched 73233b44 and no tracked files changed. Preserve original evidence and resume existing binaries after removing only generated caches. Commit 1364de4 disables bytecode throughout the integrated runner. The independent Localisation module now also enforces PYTHONDONTWRITEBYTECODE and Python -B in its actual CMake resource command (new gitlink e78d15a0db30585363ff8e4363e07c20d72c1c45), so standalone and ordinary native builds do not depend on the runner environment. No relaxation of clean-tree verification, translations, consensus, cryptography or Phoenix changes. New revision GUI qualification pending; do not modify the active T620 checkout mid-campaign.

## AUZ-R02F-A — consolidated Linux compilation evidence (9 December 2026)

**Disposition: compilation PASS; mainnet operational qualification outstanding; production deployment held.** This checkpoint supersedes earlier build-pending dispositions only within the scope of the consolidated build. It does not close historical validation, consensus activation, security, wallet or operational gates.

Executable source: `a641695600949409a4a3ac7b9aa49212d9633f91` on `development/aurzola-r01-branding`. Independent PoW GUI module pin: `4fbd7bfeef4a1e98b5d8c13b6b630056ce9cb279`. Operator reports 100% successful Linux x86-64 incremental compilation on Ubuntu 22.04 (meadcrown-MS-7B79), using aurzola-core/, OpenSSL 3.5.10, Cap'n Proto 1.5.0, Qt 6 and pinned modules. SignalInterrupt header correction `56afdb9dffa9a2eac1d27695eac93f796fd64fb8` and Qt AUTOMOC correction at the executable checkpoint are closed in compilation scope.

Native CPU mining, RandomX, Quantum Shield, wallet, Qt GUI, localisation, IPC and build preflight were included; production candidate declaration disabled. Core regression execution excluded; dependency test executables compiled automatically are not evidence of test execution.

Operator-supplied SHA-256 evidence (not independently rehashed remotely):

| Executable | SHA-256 |
|---|---|
| aurzola-wallet | `0ce605b6a428fc0397218d7d51e9563a87516f6528ad227a9425e1bfcac5ede0` |
| aurzola-cli | `e673cfec58293861b3f01a716aedfa74c5ed2dd80e18b6fb08f611d9a8db1358` |
| aurzola-node | `fa0b72e51c75792862e82955ffdfa85ddc6ce94eda1c725b89649f1bc9ef0fdc` |
| aurzola-gui | `013a87d45e17a17575cd29f6342d08995faf52fe75f8a3f619f873182b1937cf` |
| aurzola | `e7c892ff8a6e046bd5a23f7926fec08006373a0f893e5ec1679a49a206d465c9` |
| aurzola-qt | `dc9e02a29296481d5796fd0d645d39c7f95817eec11c3e1036ca18a593194438` |
| aurzolad | `d96bf03d4aa5e3603950ebd70f6747b60f11eb3d92448a1b6eb7eb320e64b2d5` |

Preserve `$HOME/aurzola-native-build.jaK1rk/bin` and operator logs `$HOME/aurzola-r02f-build.log`, `$HOME/aurzola-r02f-build-02.log`, `$HOME/aurzola-r02f-build-03.log`. Source checkout: `$HOME/aurzola-branding.qioNcA/source`. No rebuild solely for documentation changes. Verify binary provenance and runtime dependencies during subsequent preparation.

Next: AUZ-R02F-B focused read-only reconciliation of actual historical identity, stale-tip recovery, peer safeguards, Quantum Shield activation compatibility and wallet/payment/GUI lifecycle; then AUZ-R03 controlled mainnet node preparation subject to owner approval. No repeated broad regtest campaign, no PoS, no main merge, no activation or mining start authorised by this record. Preserve the approved recovery allocation at 18,000, RandomX activation at 19,000, monetary cap and historical chain. Quantum Shield production activation height and resource limits remain unassigned. Preserve Uminta's independent running mainnet qualification. Golden Standard mainnet acceptance and 48-hour sustained operation remain mandatory for production release.

### AUZ-R02F-B — local binary provenance and dynamic dependency evidence (9 December 2026)

Operator terminal evidence on meadcrown-MS-7B79: all seven recorded SHA-256 checks returned OK (aurzola-wallet, aurzola-cli, aurzola-node, aurzola-gui, aurzola, aurzola-qt, aurzolad). Under the explicitly exported OpenSSL 3.5.10 and Cap'n Proto 1.5.0 library search paths, ldd resolved every listed dependency for aurzola-node, aurzola-gui, aurzola-wallet and aurzola-cli, with no missing-library result; node, GUI and wallet resolve libcrypto.so.3 from /opt/openssl-3.5.10/lib/. CLI has no direct libcrypto entry in the reported output. Verification completed successfully. **PASS in binary-integrity and four-executable dynamic-library-resolution scope only.** This does not demonstrate provider runtime, Qt platform plugin availability, IPC behaviour, consensus, or operational acceptance. No rebuild required. Next: read-only discovery of actual canonical Aurzola mainnet data and existing node/custody arrangements, then reconcile stale-tip recovery and historical witness compatibility before approved isolated mainnet preparation. Deployment, mining and Shield activation remain held; Uminta untouched.

## AUZ-R03A — canonical mainnet observation and cross-server reconciliation (9 December 2026)

**PASS: observed canonical checkpoint agreement across two separate running mainnet daemons under common project administration.** Not a fresh historical replay, independent third-party consensus proof, candidate runtime acceptance or mining authorisation.

Operator observations: T620 Phoenix at 18:07:57 UTC (service aurzola-phoenix.service, RPC listener PID 314660 verified); Contabo vmi3570424 at 18:12:54 UTC (service aurzola.service, RPC listener PID 2641561 verified, service account aurzola). Both report main, unpruned, 14,218 blocks and headers, IBD true, unchanged tip across each observation, same genesis `3371d05fac15f3aa5ceb494538e736ea3b9fcb5c78613ef57c0abe3205ac44a3`, tip `ad8f55f54713dc1540eba5a11fc7bec838550edc94b8ca8ea86be7941340cc45`, chainwork `00000000000000000000000000000000000000000000000000004726a4d035cc`, bits 1c068e1c, difficulty 39.05287758731459, block timestamp 1795990931 (2026-11-29T22:22:11.000Z), MTP 1795990784. Next height 14,219 has unchanged reported target. Phoenix 6 peers, VPS 5; peer counts not independent votes. Phoenix verificationprogress 0.8340876572274007, VPS 1; neither overrides IBD or proves candidate validation. No observed divergence. T620 parallel aurzola-profundus.service also active with distinct loopback listeners 21342/21343; its exact tip, candidate provenance and custody configuration not yet inspected. Do not create a redundant service.

Dot findings at executable source a641695600949409a4a3ac7b9aa49212d9633f91: AUZ-QA-01 HIGH confirmed stalled exact parent and expired seven-day exception (expiry 2026-12-06T22:22:11.000Z); ASIC template RPC independently rejects IBD. AUZ-QA-02 MEDIUM producer readiness inconsistency (IPC/fresh/cached template checks); no invalid acceptance demonstrated. AUZ-QA-03 HIGH inactive Shield relay/funding policy gap while profile unset; no actual loss evidenced. AUZ-QA-04 OPEN historical witness compatibility, activation budget and operational protected-payment evidence. These are distinct from closed build and binary integrity scope.

Next decision: return current corroborated evidence to Dot and seek owner approval for one scoped corrective batch and separate controlled candidate preparation. Preserve exact-parent/chainwork/peer safeguards, ordinary peer-block validation, historical rules and approved monetary schedule. Do not simply extend expiry or bypass IBD. Verify actual ASIC client supports required ordered recovery outputs before height 18,000. Historical witness inventory and approved Shield activation remain separate gates. No source change, service restart, mining, wallet action, reindex, new deployment or Uminta intervention authorised or performed by this documentation entry.

### AUZ-R03A supplement — existing Profundus service and independent review disposition (9 December 2026)

Operator read-only observations at 18:25:46 and 18:26:32 UTC: T620 aurzola-profundus.service active, PID 1362389, service account lupus, executable /mnt/data/aurzola-profundus/bin/aurzolad, datadir /mnt/data/aurzola-profundus/data, config /mnt/data/aurzola-profundus/config/aurzola.conf, verified loopback P2P 21342 and RPC 21343. Running executable SHA-256 `dd518f41540819e8995ea8e5af4841b8298ba9aefe3cfcb02a6dc88f7228ed6d` differs from recorded new candidate daemon hash. RPC client reports v1.0.0-transition3-dev+226d72985fe2-dirty; this identifies the client version only, not exact daemon source provenance. Custody configuration and exact daemon revision remain unverified. Do not replace or restart this service without separate owner approval.

Profundus reports main, unpruned, height and headers 14,218, same genesis, tip, chainwork, target, difficulty and timestamps as Phoenix and VPS above, IBD true, 3 peers, verificationprogress 0.8339059993567894, unchanged final tip. **PASS for three-daemon agreement on two hosts under common administration; not independent public quorum, candidate acceptance or fresh historical validation.** No additional installation or replay indicated solely for this observation.

Dot and Gemini recommend CONDITIONAL GO for one coordinated AUZ-R03B source batch; deployment and mining remain NO-GO pending separate acceptance and owner authorisation. Gemini's evidence is partial; its proposed configured-only Shield guard does not close the unset-profile case. Adopt Dot's stronger controlling scope:
- R03B-01: default-off, explicit, non-persistent, selected-producer recovery permission for the exact fully validated parent and next height, age-only IBD restriction, preserve IBD state and consensus. Require fresh positive eligible peer corroboration of parent/work, no missing or better pending history, import or reindex. Independent reference preferred; common-administration-only evidence requires separate explicit owner risk acceptance before recovery. Short monotonic expiry; revoke on any tip generation change (including reorg away and back), conflicting history, loss of corroboration, stop, shutdown or fatal error. No automatic renewal; retire old alternate recovery opt-in.
- R03B-02: common producer readiness across native, IPC, fresh/cached ASIC work, after waits and at local admission. Sample peers outside outer cs_main lock; avoid lock inversion. Bind recovery jobs to authorised private submission route; stock submitblock ignores second argument, so do not treat it as recovery job proof. Keep ordinary peer and generic block validation unchanged. Recovery path held if actual producer cannot support bound jobs. After separate authorised live attempt, require independent unchanged-node acceptance of next valid block, consumed permission and normal readiness; if not restored, stop.
- R03B-03: refuse reserved Shield outputs in wallet recipients/change before signing/commit and in relay including raw/package transactions while profile unset or configured inactive; handle rollback and stale approvals, keep active verification and historical block validity unchanged. QA-04 historical witness inventory, activation parameters and protected-payment qualification stay separate.

Lead engineering verified relevant locking, generic submitblock argument semantics and local admission hook at a641695. Source modifications require owner approval; one incremental build and focused verification of actual changes thereafter. Preserve monetary cap, recovery outputs at 18,000, RandomX at 19,000, existing nodes and Uminta. No executable source changes or operational intervention performed by this record.

### AUZ-R03C — Node01 controlled Europa-to-Aurzola migration (9 December 2026)

Owner explicitly approved replacement of the legacy Europa service on Node01 with the exact newly compiled candidate a641695600949409a4a3ac7b9aa49212d9633f91, maintaining the original network identity, P2P 11342 and RPC 11341. This supersedes the earlier deployment hold solely for this wallet-disabled, non-mining qualification node; production release and mining remain held.

Pre-migration: Node01 debian-3 ran legacy era-node.service and transient aurzola-rc1-test.service (RPC client v1.0.0-dev+a90c55ad81c2, listen=0, RPC 21341, sole configured peer its local Europa listener). Both reported height/header 14,218, identical canonical hash/work and IBD false. After candidate startup IBD true; consistent with stale-tip gating but effective prior settings and latch history not fully established.

Transferred daemon/CLI from workstation exact build, both hashes verified. Initial ldd detected system libcrypto lacking OPENSSL_3.4.0 symbol version. Supplied isolated OpenSSL 3.5.10 runtime from workstation, verified transferred runtime checksums, resolved private libcrypto and all reported daemon dependencies, confirmed ML-DSA-44/65/87 default provider availability and exact daemon/CLI version a64169560094. No system library replacement or rebuild. Provider listing is not Shield payment or consensus qualification.

Operator migration output: aurzola.service active and enabled since 18:39:02 UTC; PID 782805; running executable SHA-256 `d96bf03d4aa5e3603950ebd70f6747b60f11eb3d92448a1b6eb7eb320e64b2d5` exact match. Versioned executable /opt/aurzola-a641695/bin/aurzolad, isolated runtime under /opt/aurzola-a641695/runtime, configuration /etc/aurzola-node01/aurzola.conf, data /srv/coins/aurzola/mainnet-a641695 copied from stopped RC1 blocks and chainstate. Legacy Europa stopped and disabled; transient RC1 stopped; original data/configuration/binaries retained under migration procedure. RPC 127.0.0.1:11341 and P2P IPv4/IPv6 11342 verified against daemon PID. Two direct manual outbound connections to T620 Phoenix and Contabo VPS established, T620 reports synchronized headers/blocks 14,218; VPS connection initially reports -1 for those fields (no completed peer synchronization evidence yet). Node genesis and checkpoint checks passed, active tip and headers 14,218, exact canonical work/target/difficulty, IBD true, unpruned. Four observed Aurzola daemons across three hosts under common administration; not independent public quorum.

**PASS for initial controlled startup, binary identity, historical checkpoint agreement, original port takeover and direct peer connectivity.** No fresh historical replay, inbound end-user reconnection, existing RPC-client compatibility, controlled reopen/restart durability, sustained operation, block production or active Shield acceptance established. Configuration explicitly disables wallet, native mainnet mining and stale recovery; this is not proof of a universal producer guard (R03B-02 remains open). No mining authorised. Original Europa service remains available for rollback with original files. T620 and VPS services and Uminta unchanged by migration commands. Next: preserve service, record focused reviewer update, close remaining controlled reopen/continuity checks with owner approval and proceed with approved AUZ-R03B source work. No broad repeat compilation or regression campaign.

### AUZ-R03C supplement — dedicated storage migration and Europa retirement (9 December 2026)

Owner approved full retirement of operational Europa on Node01 and reassignment of its dedicated ext4 partition /dev/sdb2 (UUID 813954bd-506a-49f7-8bbf-8ffd19ee7834) to Aurzola without formatting. Legacy service definition, /opt/era and /etc/era archived; original data mount identified, remaining files archived with rsync checksum/metadata comparison. Initial preflight stopped before changes because rsync was missing; operator installed rsync 3.5.0 only (zero packages upgraded/removed). Final migration succeeded at approximately 18:50 UTC. Stopped Aurzola, copied and verified current database, preserved original directory, reassigned fstab mount to /srv/coins/aurzola, installed systemd RequiresMountsFor and ConditionPathIsMountPoint drop-in, restarted, verified exact pre-migration height 14,218 and tip/work, exact daemon hash (PID 784035), RPC 11341 and P2P 11342, active/enabled service, four peer connections. IBD remains true. Archived Europa copy rechecked before removing quarantined Europa files from reassigned partition; final listing contains lost+found and mainnet-a641695 only. /dev/sdb1 HOPE mount unchanged. Dedicated partition reports 229 GiB available, 21 MiB used. Original directory /srv/coins/aurzola-before-disk-migration (44M) and root-private Europa archive /var/backups/retired-europa-20261209-184126 (649M) retained; no independent off-host backup established. Legacy Europa restoration now requires archive/mount restoration rather than simply enabling the service. Linux era account retained for Aurzola.

**PASS for orderly stop, verified database relocation and reopen on exact candidate, canonical checkpoint preservation and port continuity at local listeners.** No mining, reindex, rebuild or Uminta changes undertaken in operator procedure. This is not crash recovery, boot/missing-mount fault testing, fresh historical validation, external end-user reconnection, full wallet/Shield or sustained-operation acceptance. Existing partition labels not changed. No further restart or cleanup required for this checkpoint; preserve recovery copies. AUZ-R03B source corrections and separate mining authorisation remain outstanding.

### AUZ-R03D — T620 Europa service retirement and held Aurzola rotation allocation (9 December 2026)

Owner directed preservation of original Europa network ports across permanent Aurzola nodes and replacement of ERA in shared mining rotation. T620 observations verified Phoenix PID 314660 on RPC 127.0.0.1:11341 and IPv4/IPv6 P2P 11342, directly connected with Node01 and Contabo; parallel older Profundus PID 1362389 on loopback RPC 21343/P2P 21342. Neither daemon restarted in cleanup. No legacy europad process present. Legacy node/watchdog service and timer definitions archived under /mnt/data/retired-europa-t620-20261209-185527. Legacy RAID installation /mnt/raid10/miners/era (reported 1013M), historical wallet backups, home recovery assets and superseded scripts retained; complete filesystem or downstream integration cleanup not established.

Effective xnuva-miner-rotate.service uses /usr/local/sbin/bvb-production-rotate via 95-bvb-production.conf; older shell script is not effective controller. Observed Python controller originally scheduled tao, zus, hope, xnuva, era; ERA readiness used Phoenix RPC and rejected IBD. Owner approved replacing ERA slot identity with Aurzola. Initial configuration attempt rolled back after empty unit listing produced a nonzero status; misleading final success message identified and corrected. Final operator evidence at approximately 19:00 UTC confirms corrected controller installed under existing controller lock, syntax checked, legacy miners stopped with PID/cgroup checks, four legacy miner definitions and associated drop-ins archived in /mnt/data/retired-europa-miners-final-20261209-190020, no remaining era-/europa unit files reported. Existing session target checked, persisted session and slot history left unchanged. COINS now ["tao", "zus", "hope", "xnuva", "aurzola"]; HELD_COINS = {"aurzola"}; managed unit list excludes held coin because no replacement Aurzola producers installed. Scheduled 50 slots/72h, five equal scheduled currency allocations, existing treasury proportions (30% each Passantum/game/faucet, 10% development), anchor 1796225052, slot 5184s, runtime 5034s and Duprezo safety logic preserved. Held Aurzola slots remain eligible for existing other-currency substitution, not actual Aurzola mining. Both Aurzola daemons remained active, timer active/enabled, Denzuve Passantum miner still running. No forced rotation or miner restart performed.

**PASS for installed controller configuration and legacy unit retirement only.** Natural scheduled execution and downstream consumer compatibility with the new aurzola identifier remain unverified; existing treasury balances/accounting, legacy files and backups preserved. Held-coin exclusion from managed units must be revisited before installing any Aurzola producer so exclusive shutdown/active-unit checks cover every actual producer. No mining activation or new source compilation authorised. Uminta unchanged. Next: AUZ-R03B corrective source engineering subject to owner approval, observe ordinary rotation without forcing it, reconcile actual producer and treasury integration before releasing Aurzola hold.

### AUZ-R03E — T620 single permanent current-candidate node and treasury preservation (9 December 2026)

Owner explicitly directed consolidation of Phoenix and parallel older Profundus into one permanent current candidate on T620, notwithstanding pending AUZ-R03B. Transferred daemon/CLI from existing workstation build a641695600949409a4a3ac7b9aa49212d9633f91; both SHA-256 hashes verified, T620 ldd resolved under existing OpenSSL 3.5.10/Cap'n Proto runtime paths, both versions matched. No rebuild or system library changes. Pre-cutover Phoenix height/header 14218, canonical tip/work, IBD true; loaded era-treasury, separate phoenix-qualification wallet present. Both old services stopped; copied historical Phoenix data and configuration, byte-compared both wallet.dat files, archived both old installations and retired their service definitions. Owner procedure preserves historical RPC paths via /mnt/data/aurzola-phoenix symlink to /mnt/data/aurzola; existing publisher callers not modified.

Operator output confirms committed cutover approximately 19:08 UTC: aurzola.service active/enabled, single aurzolad PID 682049 (lupus), running executable SHA-256 d96bf03d4aa5e3603950ebd70f6747b60f11eb3d92448a1b6eb7eb320e64b2d5 verified, RPC 127.0.0.1:11341 and P2P IPv4/IPv6 11342 owned by that process, at least one peer at initial acceptance. Exact canonical chain height/header 14218, tip ad8f55f54713dc1540eba5a11fc7bec838550edc94b8ca8ea86be7941340cc45 and chainwork 00000000000000000000000000000000000000004726a4d035cc preserved; IBD true, unpruned, no new mining. Existing era-treasury loaded; wallet identity/transaction count and mine/watchonly balance comparison passed; old RPC path getbalances matched new path. No wallet fund transfers. Both historical wallets and previous installations retained in /mnt/data/retired-aurzola-t620-20261209-190756; archive private, no independent off-host backup established. New permanent service explicitly sets enablemainnetmining=0 and recoverstalemainnettip=0; shared rotation still holds Aurzola and replacement producer units not installed. Old Phoenix and Profundus service definitions archived, not merely stopped.

**PASS for controlled cutover, exact executable, historical checkpoint, wallet accounting reconciliation and single-daemon/port continuity.** Initial peer count is one, not full three-host reconnection or independent public quorum evidence. Publisher end-to-end operation, full wallet spend/Shield compatibility, boot/crash recovery, scheduled rotation runtime and sustained production acceptance remain unverified. Qualification wallet file preserved in copy and archive; not loaded by final listwallets. Current infrastructure: T620 and Node01 exact candidate a641695; Contabo still existing older daemon. AUZ-R03B source correction and separate owner mining authorisation remain outstanding. Uminta untouched by this procedure.
