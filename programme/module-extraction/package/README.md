# XnuvaFeeRatio

Staged export candidate. Signed 64-by-32 multiplication and rounded wide
division using the existing native and portable arithmetic paths.
Caller preconditions: positive divisor and representable rounded result.
No fee estimation, rate policy, currency labels or serialization.
Exact implementation blob 58b5862c8197a44db1cfc1ea0ed16d2833b8ed54 from 87e09a70f61156b60988d5c48387687dc300ff40.
Retain provenance and original license.

```sh
cmake -S . -B /tmp/xnuva-fee-build -DCMAKE_BUILD_TYPE=Release
cmake --build /tmp/xnuva-fee-build
ctest --test-dir /tmp/xnuva-fee-build --output-on-failure --no-tests=error
cmake --install /tmp/xnuva-fee-build --prefix /tmp/xnuva-module-prefix
```

Consumer: find_package(XnuvaFeeRatio CONFIG REQUIRED), Xnuva::FeeRatio.
Native/fallback fixtures and native consumer regressions remain to be
executed, as does downstream import. No standalone repository yet.
