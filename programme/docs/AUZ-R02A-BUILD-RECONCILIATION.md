# AUZ-R02A — Build and dependency reconciliation
Date: 9 December 2026. Aurzola parent c4c078642a4eaab318d947c33bcee84865c5a144; Uminta engineering reference f9ad9c0fb9936837866deb21d5f01f4223a24ac5 (latest compiled source ffffb343b57d3b23d6e6452e758c3d5ebd90d942).
Scope: configuration, dependency linkage and documentation only.

| Item | Source disposition |
|---|---|
| Generic feature options | XNUVA RandomX, CPU mining and Shield candidate enabled by default in new caches. Conflicting legacy settings rejected; existing compatible legacy values preserved. |
| Build preflight | Explicit complete-profile option requires daemon, CLI, GUI, wallet, wallet utility, shared localisation, RandomX, native mining, Shield candidate and IPC on supported non-Windows targets. Production declaration remains blocked. |
| RandomX target | Existing pin and engine target preserved; offline wallet executable links adapter privately when enabled. |
| Protected wallet linkage | Candidate records access cs_main and concrete chainstate; explicitly model mutually dependent static node/wallet archives when Shield and wallet are built. No PoS library. |
| Mining target | Fail configuration if pinned shared mining target absent. Preserve native runtime permission and current GUI compile guards. |
| Existing pins | RandomX 908a466710c252cc7f19563018d0924f24658d5c; resilience 082379b78a55634a85a5eb6d497cd4ed78207a97; mining 57fbf4ad24149f08f6ff51f7052c195653aabc1f; localisation e78d15a0db30585363ff8e4363e07c20d72c1c45. No pin changes. |
| Toolchain | C++20; OpenSSL >= 3.5 with candidate Shield; Qt6 and Cap'n Proto/IPC as supported. Exact platform dependencies, effective pins and link lines require consolidated build evidence. |

Keep headless default BUILD_GUI=OFF; full preflight explicitly requires GUI. Do not interpret a default build flag as permission to mine, activate Shield or deploy. Preserve all Europa consensus parameters, historical recovery, monetary policy, wallet format and network identity. No hybrid code, no GUI dependency change (scheduled R02E), no Uminta changes.

Qualification pending: fresh/legacy conflicting cache cases, missing feature profile rejection, actual effective dependency sources, complete Linux target link (including offline wallet), Windows/macOS separately, real operational acceptance. No native build or test executed in this source batch. Historical CI recipes still use supported legacy settings; historical evidence is not new qualification.
