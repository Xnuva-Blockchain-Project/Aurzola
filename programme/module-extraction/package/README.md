# XnuvaPowSeedTracker

Staged export candidate, not an independent repository or released dependency.
Generic sequential seed tracker. Callers authenticate ancestry and perform actual PoW checks; not a validator.
Implementation header is the exact Git blob from Profundus baseline
95e1b9d3e823694c934543cf3d91334dd3b1f264: 54cbd21ceb54d109ef333fe1d0c763c8306f43d3.
Keep original attribution and retain source branch/history when extracting.
No new repository until the developer-machine session.

Build from this directory:
```sh
cmake -S . -B /tmp/XnuvaPowSeedTracker-build -DCMAKE_BUILD_TYPE=Release -DCMAKE_PREFIX_PATH=/tmp/xnuva-module-prefix
cmake --build /tmp/XnuvaPowSeedTracker-build
ctest --test-dir /tmp/XnuvaPowSeedTracker-build --output-on-failure --no-tests=error
cmake --install /tmp/XnuvaPowSeedTracker-build --prefix /tmp/xnuva-module-prefix
```
Install the separately staged XnuvaPowTransition package first. No vendored duplicate transition header and no moving remote dependency.

Downstream: find_package(XnuvaPowSeedTracker CONFIG REQUIRED), link Xnuva::PowSeedTracker.
Contract source copied verbatim from the core's qualification fixture.
No package build, installation, downstream import or test executed at staging.
After extraction, qualify the standalone package and a second consumer,
record reviewed revisions, then wire pinned packages into the currency core.
The exported copy is a staging artifact, not another production implementation.
