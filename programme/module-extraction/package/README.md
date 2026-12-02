# XnuvaPowTransition

Staged export candidate, not an independent repository or released dependency.
Parameter-only Scrypt/RandomX selection and seed heights. No network defaults.
Implementation header is the exact Git blob from Profundus baseline
95e1b9d3e823694c934543cf3d91334dd3b1f264: 1685cdd2f47a011661a90e266c0fbedb7ca2b3dd.
Keep original attribution and retain source branch/history when extracting.
No new repository until the developer-machine session.

Build from this directory:
```sh
cmake -S . -B /tmp/XnuvaPowTransition-build -DCMAKE_BUILD_TYPE=Release
cmake --build /tmp/XnuvaPowTransition-build
ctest --test-dir /tmp/XnuvaPowTransition-build --output-on-failure --no-tests=error
cmake --install /tmp/XnuvaPowTransition-build --prefix /tmp/xnuva-module-prefix
```

Downstream: find_package(XnuvaPowTransition CONFIG REQUIRED), link Xnuva::PowTransition.
Contract source copied verbatim from the core's qualification fixture.
No package build, installation, downstream import or test executed at staging.
After extraction, qualify the standalone package and a second consumer,
record reviewed revisions, then wire pinned packages into the currency core.
The exported copy is a staging artifact, not another production implementation.
