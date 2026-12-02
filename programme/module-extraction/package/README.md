# XnuvaChainAncestry

Staged export candidate, not an independent repository or released dependency.
Generic skip-height, ancestor, block locator and common-ancestor navigation.
The caller owns a valid rooted index graph and supplies hash extraction
and invariant checking. No consensus authentication, fork choice or
wire serialization. Exact implementation blob from 551eebb183eccb57889b395d347458eb3db573fd: 85c9b12e36a7886706a8fe39c8863a0916c355d8.
Preserve original license, attribution and provenance.

Build and test:
```sh
cmake -S . -B /tmp/xnuva-ancestry-build -DCMAKE_BUILD_TYPE=Release
cmake --build /tmp/xnuva-ancestry-build
ctest --test-dir /tmp/xnuva-ancestry-build --output-on-failure --no-tests=error
cmake --install /tmp/xnuva-ancestry-build --prefix /tmp/xnuva-module-prefix
```

Consumers use find_package(XnuvaChainAncestry CONFIG REQUIRED) and
Xnuva::ChainAncestry. Tests and installation not yet executed. Native
chain_tests and a downstream import must also pass. Repository creation
is deferred to the developer machine session.
