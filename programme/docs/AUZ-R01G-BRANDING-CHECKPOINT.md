# AUZ-R01G — Branding reconciliation checkpoint
Date: 2026-12-09
Source candidate: 7efccf545ccad34051098db027c1d749ada5764d
Original Profundus baseline: 20fb6063a59fafa989847276bceb522b8d6c82af
Status: source-level branding programme complete in reviewed scope; compiled and release qualification OPEN. Not production approval.

## Operator evidence received
- R01A: 70 foreign matching files, 289 lines, 15 paths at original baseline.
- R01E: 23 foreign matching files, 123 lines, zero foreign paths at 35d346f7daf10751723797a05a148ded329336bf. Remaining matches include intentional rejection fixtures, historical attribution, compatibility guards and accidental substrings; do not target zero.
- R01D: 11/11 localisation tests passed after all 15 mappings and 14 byte-identical donor resource relocations; the donor snapshot was subsequently preserved in the historical archive.
- R01F: shell syntax passed, packaging copy selects share/examples/aurzola.conf, sample contains commented options only, clean checkout; cumulative diff 67 files, 390 insertions, 123 deletions.
- Mainnet P2P 11342, RPC 11341 and existing Europa signed-message domain preserved. Original Europa reference f4ad062b85bf33205c726b4612714b4ea70c41b8.

## Deferred qualification (not waived)
- One isolated consolidated build with GUI, native CPU mining, IPC and applicable pinned modules; preserve proof-of-work-only architecture. Use explicit feature checks and approved toolchain. No live data or production service changes.
- Compiled regression tests, native snapshot reference regeneration against existing test expectations, localisation and GUI presentation, canonical manuals and generated help/configuration, shell completions and actual package inspection.
- Confirm historical consensus and monetary identity, network overrides and deployment compatibility during subsequent engineering reconciliation.
- Forgejo backup synchronisation to be verified separately; GitHub remains authoritative.

## R02 read-only intake
Uminta GitHub main observed at f9ad9c0fb9936837866deb21d5f01f4223a24ac5; this is a source reference, not independently verified as the live deployed binary.
The two XnuvaModulePins.cmake files at the observed checkpoints have identical declared RandomX (908a466710c252cc7f19563018d0924f24658d5c), resilience (082379b78a55634a85a5eb6d497cd4ed78207a97) and mining (57fbf4ad24149f08f6ff51f7052c195653aabc1f) pins. These declarations do not establish identical effective dependency graphs or implementations.
Compare application integration and effective pins before proposing upgrades. Prioritize RandomX/native CPU mining resilience, validation/recovery, wallet and GUI/IPC, Quantum Shield forward-compatible activation, build/preflight and packaging. Exclude Uminta genesis, issuance, hybrid/staking rules and network parameters. Preserve ERA chain and swap history. No wholesale rebase, live node changes or Uminta interference.
