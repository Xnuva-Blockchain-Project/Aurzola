# AUZ-R02D — Quantum Shield and native wallet convergence: first source delta
Date: 9 December 2026. Aurzola parent 70ce630b5553d11b9efafd10fea5ab3edb534262; Uminta reference f9ad9c0fb9936837866deb21d5f01f4223a24ac5.

## Implemented source scope
All four Profundus cryptographic libraries and the core candidate adapter implementation are byte-identical to the spearhead. No cryptographic library changes or dependency pin changes.
- Native encrypted descriptor-wallet custody (atomic record and mandatory format flag; separate Aurzola record keys and wrapping domain; no secret export).
- Explicit manager-backed regtest-only creation/recovery and payment construction, preview, approval-bound signing, and explicit output balance inspection. Requires pinned Aurzola regtest genesis, explicit existing fixture enforcement, matching attached wallet chain and unlocked encrypted local wallet.
- Native wallet record load checks, protected script discovery (not ordinary IsMine or coin selection), rescan coverage marking, filter/birthday bypass for marked wallets, ordinary rebroadcast exclusion.
- Native spend verification permits mature coinbase only for explicitly opted-in path, with consensus input checks; laboratory defaults unchanged. No automatic funding, signing, broadcasting or migration.
- Protected record format flag is mandatory; no-provider build refuses protected records. Ordinary wallets are not migrated or modified by these source changes.
- No exposed RPC or GUI entry points in this batch. Source only; no wallet or blockchain operated on.

## Remaining mandatory engineering
Native enforcement on historical chain is not achieved by this custody delta. Do not use Uminta genesis or hybrid policy. A separate forward-only Aurzola rule must select an approved height, resource budget, witness encoding and policy/consensus activation semantics; survey historical use of reserved witness version and witness deployment, ensure no loss of legacy ownership, bind all paths to active parent and fail closed on missing provider. Do not assign height or resource values without owner review. Regtest fixture values are not production policy.
Qualify reorg across activation, mempool/revalidation/template budget, block connection and replay, assume-valid interaction, provider fault vs invalid signature, wallet format/chain identity, backups and older binaries, full coverage and balances, protected receiving/payment RPCs and native GUI adapter. No production address generation or signing before enforcement. Review complete tracked inventory and native migration flow separately; existing sidecar lab remains isolated. Mainnet unchanged, production held; no ASIC operation or Uminta change.
