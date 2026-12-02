# XnuvaPowTargetWork

Historical compact-target screening and per-block work calculation.
Consumers supply their exact compact decoder and fixed-width 256-bit
integer semantics. Network target limits are supplied by callers; no
algorithm selection, fork choice or block acceptance is implied.
Boost.Multiprecision is used only in the independent test fixture.
Exact implementation blob 960f2511ca7f5b3e4805fb49b0223724cea946e4 from 38ed2511b4a4575a7ae8b38b1f77d4c3a851235b.
Retain original attribution and provenance.

```sh
cmake -S . -B /tmp/xnuva-target-work-build -DCMAKE_BUILD_TYPE=Release
cmake --build /tmp/xnuva-target-work-build
ctest --test-dir /tmp/xnuva-target-work-build --output-on-failure --no-tests=error
cmake --install /tmp/xnuva-target-work-build --prefix /tmp/xnuva-module-prefix
```

Consumer: find_package(XnuvaPowTargetWork CONFIG REQUIRED),
link Xnuva::PowTargetWork. Independent contract, native pow_tests and
downstream package import must pass before pinning. This is a staged,
unqualified export; independent repository creation deferred.
