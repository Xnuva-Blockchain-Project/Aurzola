# AUZ-R01H — Documentation reconciliation register
Date: 2026-12-09. Inventory checkpoint: 94e7e6aa11131ede08b12676be151d110f8321ef.
Status: inventory complete; first authoritative documentation corrections implemented; full content disposition pending.

Operator scan: 444 tracked text candidates, 337 matched, zero unreadable. The broad selector included CMakeLists.txt and seed data; matches are not defects or a precise document count.

Current first-pass corrections: root README, INSTALL, MODERNISATION-NOTICE, programme README, application README, documentation index, Windows README, application INSTALL and security policy. The technical specification distinguishes source values from live approval and test evidence.

Remaining review:
- Foreign root TAO/Denzuve migration and qualification documents: explicitly label provenance and keep history intact.
- Inherited Bitcoin wallet, RPC, filesystem, platform build, release, network and operator instructions: label donor status and reconcile current instructions against source.
- Engineering registers and research: retain dated claims and donor evidence, distinguish current gates and check contradictions. Historical release notes and third-party documentation retain upstream identity.
- Seed lists and CMake matches: separate code/data review, not documentation defects.
- Canonical manuals and executable-help-derived documentation require candidate build and package qualification.

R02 remains on hold pending documentation review. No production state or executable source changes.

## Donor-document classification batch

Thirteen directly inspected root, qualification, operator and contributor documents have been labelled with their actual provenance and scope. Original body text remains intact. These warnings prevent historical Denzuve/TaoCoin or Bitcoin instructions being treated as authoritative Aurzola guidance. Remaining platform, network, developer and engineering documentation still requires detailed review. This is not a claim of complete reconciliation.

## Full audit evidence — 9 December 2026

The uploaded original-checkpoint audit JSON records 444 scanned text candidates, 337 matching files, 4358 matching lines, zero unreadable files. Categories: 132 active/root, 102 historical release notes, 69 engineering programme, 31 legacy source, 3 preserved archive. The two inherited contrib/seeds/nodes_* lists account for 1721 matches; their actual generator, compiled seed usage and deployment exposure require separate read-only engineering review. Do not substitute ports or regenerate peer data blindly.

Four further commits label 43 documents without deleting original text: 11 platform/build references, 11 wallet/snapshot/network references, 11 operator/protocol references and 10 historical engineering records. Earlier build aliases and cross-project development plans are explicitly dated. The source-backed technical specification remains authoritative for the reviewed identity parameters.

The scan is keyword-based, not proof of factual correctness for every sentence. Remaining developer/test documentation, third-party material, historical release notes and dated evidence must retain provenance. Candidate-specific manuals, platform runbooks, live feature claims and package support remain gated on actual qualification. No executable changes or production approval result from these documentation commits.
