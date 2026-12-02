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

## R3M transaction lock extension

Absolute finality and relative sequence-lock calculation/evaluation.
The consumer supplies policy constants, activation state and authenticated
prevout heights and ancestor median time. Inherited integer arithmetic
preconditions remain mandatory. Exact source blob 5e43338bc849b5a3d30223f58d13a9752d523999
from 5710bc51f71cdefdae7b60d54bd41cb1df534bc0. Standalone lock contract and native transaction tests pending.

## R3N value conservation extension

Bounded accumulation and ordinary transaction fee computation through the
atomic amount dependency. Failed accumulation leaves the previous total
unchanged. Not a UTXO database, authorization or issuance mechanism;
not a coinstake reward validator. Exact source blob ea8c1fb493f76bc06b7fb0a904a89bb4e1535f7d
from ff8be27775b6fb9c492c4e5832281090cf2d34dd. Compile-time and native transaction contracts pending.
