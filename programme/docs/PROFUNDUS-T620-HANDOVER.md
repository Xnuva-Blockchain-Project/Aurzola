# Profundus — T620 single-campaign handover

## Scope

Owner direction: complete production code before release; use one comprehensive qualification campaign on the T620, then controlled mainnet verification. Do not repeat separate already-green laboratory batches. Do not deploy development fixtures or spend real funds to test fault injection.

Verified checkpoint: native F4E3 run [46991866988](https://github.com/Xnuva-Blockchain-Project/Aurzola/actions/runs/46991866988); GUI [46991841966](https://github.com/Xnuva-Blockchain-Project/Aurzola/actions/runs/46991841966); campaign [46991841800](https://github.com/Xnuva-Blockchain-Project/Aurzola/actions/runs/46991841800). These are scoped development results, not proof of mainnet activation.

## Single build / qualification

Use an isolated VM or lab environment on the T620 with no production wallet, datadir, RPC credentials, or peer connections. The production T620 services remain untouched. Require CMake, C++ toolchain, Python 3, pkgconf, OpenSSL development package >=3.5, Boost, libevent, SQLite, Qt 6 and the existing build prerequisites. Do not replace system OpenSSL on the live host for this campaign.

Set FULL_SHA to the exact reviewed 40-character commit. For preliminary testing, use the current development checkpoint, but label the evidence developmental.

```bash
set -eu
: "${FULL_SHA:?Set exact reviewed 40-character commit}"
case "$FULL_SHA" in (*[!0-9a-f]*) exit 1;; esac
test "${#FULL_SHA}" -eq 40
WORK="$HOME/profundus-qualification-$(date -u +%Y%m%dT%H%M%SZ)"
mkdir -m 700 "$WORK"
git clone --no-checkout https://github.com/Xnuva-Blockchain-Project/Aurzola.git "$WORK/source"
git -C "$WORK/source" checkout --detach "$FULL_SHA"
git -C "$WORK/source" submodule update --init --recursive
cd "$WORK/source"
python3 -B programme/qualification/profundus-batch/run_batch.py "$WORK/evidence" \
  --core --expected-commit "$FULL_SHA" --isolated --jobs 4 --functional
```

Four jobs is an adjustable initial setting. The runner compiles in one fresh tree, verifies resolved module pins, runs the full CTest and extended functional inventories, explicitly executes the diagnostics and both recovery processes, captures operator identity and hashes evidence. Inspect summary.json and all failures; skipped/missing tests are not passes. For progress use tail -F on evidence/core-build.log or the corresponding active log. Fault-injection linker wrapping is confined to test_bitcoin (see aurzola-core/src/test/CMakeLists.txt), not aurzolad or aurzola-cli. Reuse these exact hashed node binaries for mainnet staging. Do not replace Phoenix or distribute the candidate as an approved production release.

## Actual mainnet node qualification — same compiled binaries

After the integrated build and operator identity capture, use mainnet_candidate.py with an independently verified real mainnet anchor, an explicit trusted P2P peer (not its RPC port), and an unused local RPC port. It starts a fresh wallet-disabled node, verifies the actual mainnet genesis and pinned block with assumevalid=0, shuts down cleanly, restarts offline, and records the real Quantum Shield status. The script does not modify Phoenix, mine, or spend funds. A failed regression does not by itself prevent gathering network evidence if the exact build identity is available.

```bash
python3 -B programme/qualification/profundus-batch/mainnet_candidate.py \
  --campaign "$WORK/evidence" --expected-commit "$FULL_SHA" \
  --output "$WORK/mainnet" --peer "$TRUSTED_PEER" \
  --rpcport "$STAGING_RPC_PORT" --height "$ANCHOR_HEIGHT" \
  --hash "$ANCHOR_HASH"
```

Set those variables to verified values on the T620. Review mainnet-summary.json and retain the staging datadir for the existing read-only historical evidence workflow; start only the staging daemon if RPC access is required again. The script stops the node after the restart check, and a passed anchor is not evidence of current-tip synchronisation, protected mainnet spending or final production readiness.

## Actual mainnet evidence — no live service changes

The existing programme/qualification/profundus-identity/witness_inventory.py captures pinned full history using read-only RPC, verifies the capture and compares candidate outpoints against a same-tip native UTXO scan. Use an independently verified, unpruned, isolated mainnet snapshot with undo data. Mainnet genesis is 3371d05fac15f3aa5ceb494538e736ea3b9fcb5c78613ef57c0abe3205ac44a3. Supply the actual absolute CLI/datadir and trusted snapshot tip/height; do not assume a live service path. Use --bind-prevouts on export and --track-unspent on verification, then existing scan-plan/native-batches comparison where applicable. Preserve the report and reviewed collision disposition. No wallet or transaction-changing RPC required.

## Release blockers

- Production protected witness format, activation and reorg behavior: the current native enforcement is explicitly fixture-only; getquantumshieldinfo reports production not configured. Historical collision evidence and independent review are required before selecting rules.
- Production wallet key custody, versioned records, protected receiving/spending, discovery/rescan, old-client handling, accounting and separate treasury evidence: current detached-wallet sidecar is not production storage.
- Independent cryptographic/provider review, deterministic resource limits, isolated multi-node compatibility, outstanding identity dispositions.
- Exact release build without test fault injection, reviewed deployment mechanism and operator readiness. No Phoenix modification or unilateral activation.
- Once authorised, actual mainnet block acceptance, protected receiving/spending, wallet/treasury accounting, recovery and 24–48h sustained operation. No chain reset, supply change or automatic migration.

A green integrated campaign is necessary, not sufficient. This handover deliberately does not select an activation height or pretend unimplemented code is complete.
