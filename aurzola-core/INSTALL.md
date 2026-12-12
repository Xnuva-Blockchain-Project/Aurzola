# Aurzola Core development build

See [repository installation instructions](../INSTALL) and [Linux node staging](../programme/docs/AURZOLA-TR2-NODE.md). Use a new build directory after the source directory rename; CMake caches absolute source paths.

Upstream platform dependency guidance is available in [doc/](doc/). Some inherited instructions still refer to Bitcoin executable names and are not production Aurzola deployment instructions.

Do not deploy or mine with the unqualified development candidate. Use isolated data directories and never overwrite original Europa wallets.

The generic build feature switches are `XNUVA_ENABLE_RANDOMX`, `XNUVA_NATIVE_CPU_MINING` and `XNUVA_ENABLE_QUANTUMSHIELD` (default ON in fresh configurations). Shield candidate support requires OpenSSL >= 3.5. Legacy Aurzola mining/Shield cache settings are accepted only when consistent; remove old cache keys before changing settings. `AURZOLA_BUILD_PREFLIGHT=ON` checks the complete development qualification profile, including GUI, wallet tool and supported IPC. It does not authorise deployment or consensus activation. `AURZOLA_PRODUCTION_CANDIDATE=ON` remains a hard hold.
