# AUZ-R01E — Test identity reconciliation
Status: source review; native reference regeneration and dependency review pending.
Baseline: b7e0d4f991a0ffde25974717489fe54bd807fd08

The inherited Denzuve snapshot text file is not interchangeable with the current isolated native regtest fixture.

| Field | Donor text | Active native test expectation |
|---|---|---|
| Height | 110 | 110 |
| Block hash | 5c97e9cb92ef0fecd33e7d61346af610af69437807f5e7bf0296287231c4e21b | afb46860c883230844ee216ebe80c0a7b1dc7b71e1dae2d323b85934222f406b |
| Serialized UTXO hash | b952555c8ab81fec46f3d4253b7af256d766ceb39fb7752b9d18cdf4a0141327 | c83019854ce2c7f30e8fd3a6e542a109e53229c410b0b8ade7d122c7a4e71a2f |
| Base units | 550000000000 | 110000000000 (generator assertion: 110 * 10 * COIN) |

Sources: aurzola-core/src/test/data/denzuve_native_snapshot_reference.txt; src/test/util/setup_common.cpp; src/test/validation_tests.cpp; src/test/validation_chainstate_tests.cpp; src/consensus/amount.h (paths relative to aurzola-core except where prefixed).

The active hashes are test expectations, not fresh qualification evidence. Do not relabel the donor values as Aurzola data. Preserve foreign negative address/URI fixtures, copyright, existing cryptographic domains, obsolete-option rejection and historical provenance. Review automation and test-name dependencies before renaming fixture identifiers or emitted evidence keys. Archive the donor text only after dependency review. Generate and verify the native reference on isolated regtest as part of the consolidated build qualification; do not register production snapshot metadata.

No consensus, monetary, network or production state change is authorized by this branding batch.
