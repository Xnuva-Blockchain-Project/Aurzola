# XnuvaTransactionStructure

Staged export candidate for output amount validation and input uniqueness.
The consumer supplies amounts, limits and outpoint identity. This is not
a complete transaction validator or authorization mechanism.
Exact source blob 7c2b6e3e58e0fa5368e4fbf8457e09ad9e9a2e72 from bc47bcd7382cb4fa7b4f92a2c1933484142d07f2.
Preserve license and provenance. Install the independently staged
XnuvaAtomicAmount package first; do not duplicate its implementation.

```sh
cmake -S . -B /tmp/xnuva-tx-structure-build -DCMAKE_BUILD_TYPE=Release -DCMAKE_PREFIX_PATH=/tmp/xnuva-module-prefix
cmake --build /tmp/xnuva-tx-structure-build
ctest --test-dir /tmp/xnuva-tx-structure-build --output-on-failure --no-tests=error
cmake --install /tmp/xnuva-tx-structure-build --prefix /tmp/xnuva-module-prefix
```

Downstream: find_package(XnuvaTransactionStructure CONFIG REQUIRED),
link Xnuva::TransactionStructure. No package or native tests executed yet.
Repository creation deferred to developer machine session.
