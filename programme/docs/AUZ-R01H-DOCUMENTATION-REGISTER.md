# AUZ-R01H — Documentation reconciliation register
Date: 2026-12-09. Inventory checkpoint: 94e7e6aa11131ede08b12676be151d110f8321ef.
Status: reviewed documentation reconciliation closed at source level; residual factual review and candidate-derived release documentation remain open. No production approval.

Operator scan: 444 tracked text candidates, 337 matched, zero unreadable. The broad selector included CMakeLists.txt and seed data; matches are not defects or a precise document count.

Current first-pass corrections: root README, INSTALL, MODERNISATION-NOTICE, programme README, application README, documentation index, Windows README, application INSTALL and security policy. The technical specification distinguishes source values from live approval and test evidence.

Remaining review:
- Foreign root TAO/Denzuve migration and qualification documents: explicitly label provenance and keep history intact.
- Inherited Bitcoin wallet, RPC, filesystem, platform build, release, network and operator instructions: label donor status and reconcile current instructions against source.
- Engineering registers and research: retain dated claims and donor evidence, distinguish current gates and check contradictions. Historical release notes and third-party documentation retain upstream identity.
- Seed lists and CMake matches: separate code/data review, not documentation defects.
- Canonical manuals and executable-help-derived documentation require candidate build and package qualification.

R02 read-only engineering intake may proceed following the reviewed documentation checkpoint. No production state or executable source changes.

## Donor-document classification batch

Thirteen directly inspected root, qualification, operator and contributor documents have been labelled with their actual provenance and scope. Original body text remains intact. These warnings prevent historical Denzuve/TaoCoin or Bitcoin instructions being treated as authoritative Aurzola guidance. Remaining platform, network, developer and engineering documentation still requires detailed review. This is not a claim of complete reconciliation.

## Full audit evidence — 9 December 2026

The uploaded original-checkpoint audit JSON records 444 scanned text candidates, 337 matching files, 4358 matching lines, zero unreadable files. Categories: 132 active/root, 102 historical release notes, 69 engineering programme, 31 legacy source, 3 preserved archive. The two inherited contrib/seeds/nodes_* lists account for 1721 matches; their actual generator, compiled seed usage and deployment exposure require separate read-only engineering review. Do not substitute ports or regenerate peer data blindly.

Four further commits label 43 documents without deleting original text: 11 platform/build references, 11 wallet/snapshot/network references, 11 operator/protocol references and 10 historical engineering records. Earlier build aliases and cross-project development plans are explicitly dated. The source-backed technical specification remains authoritative for the reviewed identity parameters.

The scan is keyword-based, not proof of factual correctness for every sentence. Remaining developer/test documentation, third-party material, historical release notes and dated evidence must retain provenance. Candidate-specific manuals, platform runbooks, live feature claims and package support remain gated on actual qualification. No executable changes or production approval result from these documentation commits.

## Developer documentation and seed dependency intake

The operator confirmed the 0e782c6 checkpoint with a clean checkout; the cumulative documentation diff was 67 files, 240 insertions and 41 deletions. The subsequent developer-reference batches preserve original bodies and label historical test vectors, build and tracing guidance, upstream policy descriptions and translation context guidance. No upstream test results are transferred to Aurzola.

At 0e782c6, aurzola-core/src/kernel/chainparams.cpp explicitly sets mainnet fixed seeds and clears DNS seeds; regtest clears both. The file does not include or refer to chainparamsseeds.h or chainparams_seed_* arrays. src/kernel/chainparams.h exposes the configured vectors via FixedSeeds() and DNSSeeds(); src/net.cpp consumes these accessors. The inherited seed-generation utility still reads four Bitcoin network lists and emits a Bitcoin header. The README now prohibits using that workflow for Aurzola. This establishes that the inspected runtime path does not directly consume the donor arrays, not that all build, maintenance or packaging paths have been excluded. Obtain a repository-wide dependency inventory before closing the issue. Do not change peer data or historical ERA ports in this documentation phase.

R01H closure requires recording the remaining dispositions, checking the final source diff and preserving open candidate-generated documentation requirements. No claim that every unflagged sentence is independently verified.

## Final source-level disposition — 9 December 2026

Operator confirmed 403b68c6ed95e2b74957854948dfae6b60822a16, clean working tree, and final active-core seed dependency inventory. The cumulative comparison with 94e7e6aa11131ede08b12676be151d110f8321ef contains 86 files, 286 insertions and 41 deletions before this closure record. Independent GitHub comparison confirms all 86 paths are documentation (Markdown, text or INSTALL). No executable source changed during R01H.

The scoped git grep over aurzola-core, excluding the generated header itself, found references only in contrib/seeds/README.md and contrib/seeds/generate-seeds.py. Combined with inspection of the chain parameter constructors and net.cpp, the active-source seed dependency concern is resolved in that scope. Preserve the unused donor lists and generator as historical material; do not run the generator for Aurzola. Root historical source, external tooling and actual package contents were not covered by this grep; package inspection remains required.

The reviewed current identity, primary documentation, high-priority inherited instructions and dated engineering contradictions are reconciled. This closes the bounded source-level R01H exercise, not an exhaustive sentence-by-sentence verification of every tracked document. Carry forward remaining factual review, canonical manuals, help-generated configuration and completion scripts, platform runbooks and actual package qualification. No historical test evidence is upgraded to a current-candidate pass. R01G compiled tests, native snapshot regeneration and Forgejo backup synchronisation remain open.

R02: compare Aurzola against an exact Uminta source checkpoint, retaining pure PoW, historical Europa genesis, ports, monetary rules, chain and wallet continuity. No wholesale rebase, PoS, live activation, treasury changes or modification of Uminta. Quantum Shield remains a mandatory final release gate. Do not repeat completed source branding checks unless affected by a later change.
