# XnuvaAtomicAmount

Staged export candidate. Signed 64-bit atomic amounts, range predicates
and checked nonnegative addition/subtraction. No currency identity,
denomination, lifetime cap or issuance policy is selected here.
Exact implementation blob 47d69794d893248f013630e37ae4d9eb901b347a from 5bcfe46bee24653d0d379feefb634822fd788f1b.
Preserve attribution and provenance.

Build:
```sh
cmake -S . -B /tmp/xnuva-amount-build -DCMAKE_BUILD_TYPE=Release
cmake --build /tmp/xnuva-amount-build
ctest --test-dir /tmp/xnuva-amount-build --output-on-failure --no-tests=error
cmake --install /tmp/xnuva-amount-build --prefix /tmp/xnuva-module-prefix
```

Use find_package(XnuvaAtomicAmount CONFIG REQUIRED) and
Xnuva::AtomicAmount. Package and downstream import not yet tested.
Native amount_tests remain required. Checked arithmetic is not yet
adopted in consensus input summation; review separately. No independent
repository creation until developer-machine session.

## R3J decimal extension

Locale-independent signed formatting and checked nonnegative parsing with
consumer-selected decimal precision and text policy. Exact implementation
blob 42840e3fc126488dab4711652958527d27273ca1 from 2d8fb0c2b25cbf0d537d7c6aa8b974c3419d599c. Native util_tests and standalone decimal
contract are required. Fee fraction arithmetic remains in the core pending
review; no changes to currency monetary policy. New tests not executed.
