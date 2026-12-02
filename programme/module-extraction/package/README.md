# XnuvaMerkleCommitment

Staged export candidate for historical duplicate-last Merkle reduction.
The consumer supplies the exact hash and in-place pair reduction.
Equal siblings must be detected before padding, and the consumer must
enforce mutation rejection wherever its protocol requires it. This
historical tree has ambiguous roots and is not recommended for a new
commitment format. No Quantum Shield changes.
Exact implementation blob 982305540ccfa5b6ae0f1af5820a583870ad42c8 from 145c2f6cf9e660f1f683d1090a188055603d6614.
Retain original attribution and provenance.

```sh
cmake -S . -B /tmp/xnuva-merkle-build -DCMAKE_BUILD_TYPE=Release
cmake --build /tmp/xnuva-merkle-build
ctest --test-dir /tmp/xnuva-merkle-build --output-on-failure --no-tests=error
cmake --install /tmp/xnuva-merkle-build --prefix /tmp/xnuva-module-prefix
```

Downstream: find_package(XnuvaMerkleCommitment CONFIG REQUIRED),
link Xnuva::MerkleCommitment. Standalone fixture uses noncryptographic
hashes only. Native merkle_tests and downstream package checks remain
mandatory. No tests executed yet; repository creation deferred.

## R3P inclusion path extension

Historical fixed-depth inclusion path generation and bounded root
reconstruction. Requires an independently authenticated root and leaf
count. No proof of full-tree mutation freedom or transaction validity.
Exact source blob b128f06361fedda6dfc6df031c4280fb3b1b25ea from fd2b9005796c75ec46536b00d652a6715c9dd198. Standalone fixture
and native merkle regression execution pending.
