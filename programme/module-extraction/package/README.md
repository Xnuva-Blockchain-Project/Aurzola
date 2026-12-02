# XnuvaPowRetarget

Staged export candidate, not an independent repository or released dependency.
Historical shift/multiply/divide/shift/clamp helper. Requires matching fixed-width target semantics. Not a universal difficulty policy.
Implementation header is the exact Git blob from Profundus baseline
95e1b9d3e823694c934543cf3d91334dd3b1f264: 1077756cd7d516b44ea9192cacf92e5523583358.
Keep original attribution and retain source branch/history when extracting.
No new repository until the developer-machine session.

Build from this directory:
```sh
cmake -S . -B /tmp/XnuvaPowRetarget-build -DCMAKE_BUILD_TYPE=Release
cmake --build /tmp/XnuvaPowRetarget-build
ctest --test-dir /tmp/XnuvaPowRetarget-build --output-on-failure --no-tests=error
cmake --install /tmp/XnuvaPowRetarget-build --prefix /tmp/xnuva-module-prefix
```

Downstream: find_package(XnuvaPowRetarget CONFIG REQUIRED), link Xnuva::PowRetarget.
Standalone test uses a small unsigned integer fixture; does not establish fixed-width 256-bit arithmetic equivalence. Native pow_tests remain mandatory.
No package build, installation, downstream import or test executed at staging.
After extraction, qualify the standalone package and a second consumer,
record reviewed revisions, then wire pinned packages into the currency core.
The exported copy is a staging artifact, not another production implementation.
