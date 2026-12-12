# Aurzola Core — technical specification (development)
Date: 2026-12-09. Source checkpoint: 94e7e6aa11131ede08b12676be151d110f8321ef.
Historical authority: Europa repository, f4ad062b85bf33205c726b4612714b4ea70c41b8.
This is a source-backed identity reference, not production qualification or a new consensus decision.

| Parameter | Historical / candidate value |
|---|---|
| Currency | Aurzola (AUZV), continuation of Europa (ERA) |
| Consensus | Proof of Work only; no staking |
| Atomic units | 100,000,000 Princeps (plural Principes) per AUZV |
| Mainnet genesis | 3371d05fac15f3aa5ceb494538e736ea3b9fcb5c78613ef57c0abe3205ac44a3 |
| Mainnet magic | 44 5c fb 14 |
| Mainnet P2P / RPC | 11342 / 11341 |
| Historical target spacing / timespan | 300 / 600 seconds |
| Original base subsidy / halving | 10 AUZV / 210000 blocks |
| Coinbase maturity | 20 blocks |
| Historical monetary range constant | 4,200,000 AUZV |
| Approved recovery activation (not yet activated, owner report) | 18000; Scrypt |
| Approved recovery allocation | 4,931 outputs × 10 AUZV = 49,310 AUZV |
| Recovery advance offset | 192,000 blocks of subsidy deductions; no increase to ceiling |
| Last Scrypt block | 18999 |
| Candidate RandomX activation / epoch | 19000 / 2048 blocks |
| Historical signing domain | Europa Signed Message: followed by newline |
| Candidate mainnet Base58 prefixes | public 34; script 5 and 33; secret 161 |
| Isolated development regtest P2P / RPC | 32337 / 32338 |
| Public development version | 1.0.0-transition3-dev |

Sources: historical Europa src/chainparams.cpp, src/chainparamsbase.cpp, src/amount.h, src/consensus/consensus.h and src/validation.cpp; current aurzola-core/src/kernel/chainparams.cpp, src/chainparamsbase.cpp, src/consensus/amount.h, src/consensus/consensus.h, src/common/signmessage.cpp, src/chain_identity_security.h, src/node/miner.cpp, CMakeLists.txt and localisation/identity/aurzola.json (current paths relative to aurzola-core except where prefixed).

The monetary range constant is not proof of cumulative issuance. Preserve the historical issuance ceiling objective; reconcile recovery and subsidy arithmetic against historical chain evidence before release. The configured RandomX boundary is not proof of live activation. Historical Scrypt validation must remain intact. Current source conditionally permits mainnet block templates when canonical identity, peer and synchronisation policy passes; the stale-tip exception is constrained and opt-in. No production deployment approval is implied.

Quantum Shield is a mandatory final release gate; the current candidate build option does not establish production activation. Future integration must preserve legacy history and use separately reviewed forward-compatible activation. Uminta is an engineering reference, not a donor of its genesis, monetary policy, staking or network identity. Modernising Aurzola does not reset or convert the chain; separate voluntary legacy-to-Uminta swap arrangements are outside this specification.

GitHub is authoritative for this development programme; Forgejo is backup. No live deployment, treasury changes or release claims are authorised by documentation.

Owner clarification, 9 December 2026: preserve the approved Europa recovery allocation; no new restitution programme. ASIC-assisted Scrypt recovery remains the planned temporary operational route to restore normal retargeting before the separately configured RandomX transition. Current live height, difficulty and recovery readiness require fresh operational evidence. No ASIC start, deployment or consensus alteration is authorised by this entry.
