#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Run the exact integrated candidate on real mainnet, using a fresh walletless datadir."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import socket
import subprocess
import time

ROOT = Path(__file__).resolve().parents[3]
GENESIS = "3371d05fac15f3aa5ceb494538e736ea3b9fcb5c78613ef57c0abe3205ac44a3"

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--campaign", type=Path, required=True)
    p.add_argument("--expected-commit", required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--peer", action="append", required=True, help="trusted mainnet P2P host:port")
    p.add_argument("--rpcport", type=int, required=True, help="unused local staging RPC port")
    p.add_argument("--height", type=int, required=True, help="independently verified mainnet anchor height")
    p.add_argument("--hash", required=True, help="independently verified anchor hash")
    p.add_argument("--timeout-seconds", type=int, default=86400)
    a = p.parse_args()
    if not re.fullmatch(r"[0-9a-f]{40}", a.expected_commit) or not re.fullmatch(r"[0-9a-f]{64}", a.hash) or a.height < 1:
        p.error("invalid source or mainnet anchor")
    if not 1024 <= a.rpcport <= 65535 or a.timeout_seconds < 60:
        p.error("invalid RPC port or timeout")
    if any(not peer or peer.startswith("-") or any(c.isspace() for c in peer) or ":" not in peer for peer in a.peer):
        p.error("explicit P2P peer host:port required")
    actual = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip()
    if actual != a.expected_commit:
        p.error("wrong checkout revision")
    campaign = a.campaign.resolve(strict=True)
    summary = json.loads((campaign / "summary.json").read_text())
    if summary["source_commit"] != actual or summary["campaign"] != "integrated_core":
        p.error("wrong campaign source")
    # A failed regression need not prevent collecting separate network evidence,
    # provided the build and exact operator binary identity were captured.
    names = {item["name"]: item["sha256"] for item in summary["operator_identity"]["binaries"]}
    binaries = campaign / "core-build/bin"
    daemon, cli = (binaries / name for name in ("aurzolad", "aurzola-cli"))
    for binary in (daemon, cli):
        if digest(binary) != names.get(binary.name):
            p.error("binary differs from campaign evidence")
    output = a.output.resolve()
    if output == ROOT or ROOT in output.parents or output == campaign or campaign in output.parents:
        p.error("use a separate new directory outside source and campaign")
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", a.rpcport))
    os.umask(0o077)
    output.mkdir(mode=0o700, parents=True, exist_ok=False)
    data = output / "data"
    data.mkdir(mode=0o700)
    conf = output / "empty.conf"
    conf.touch(mode=0o600, exist_ok=False)
    common = ["-datadir=" + str(data), "-conf=" + str(conf), "-rpcport=" + str(a.rpcport)]
    base = [str(daemon), *common, "-server=1", "-daemon=0", "-disablewallet=1",
            "-listen=0", "-listenonion=0", "-discover=0", "-dnsseed=0", "-fixedseeds=0",
            "-rpcbind=127.0.0.1", "-rpcallowip=127.0.0.1",
            "-assumevalid=0", "-prune=0", "-printtoconsole=1"]
    client = [str(cli), *common, "-rpcconnect=127.0.0.1"]
    report = {"status": "FAILED", "source_commit": actual,
              "binary_sha256": {b.name: names[b.name] for b in (daemon, cli)},
              "anchor": {"height": a.height, "hash": a.hash}, "genesis": GENESIS,
              "wallet_disabled": True, "production_activation_claimed": False,
              "scope": "actual mainnet history and restart; no mining, wallet spending or consensus activation"}
    process = None
    log = None

    def rpc(method, *args):
        if method not in {"getblockchaininfo", "getblockhash", "getquantumshieldinfo", "getnetworkinfo", "stop"}:
            raise RuntimeError("unexpected RPC")
        return subprocess.check_output([*client, method, *args], text=True,
                                       stderr=subprocess.DEVNULL, timeout=30).strip()

    def start(phase, networking):
        nonlocal process, log
        log = (output / (phase + ".log")).open("xb")
        extra = ["-connect=" + peer for peer in a.peer] if networking else ["-networkactive=0", "-connect=0"]
        process = subprocess.Popen([*base, *extra], stdout=log, stderr=subprocess.STDOUT)

    def observe(deadline, restart):
        while time.monotonic() < deadline:
            if process.poll() is not None:
                raise RuntimeError("candidate daemon exited; inspect staging log")
            try:
                info = json.loads(rpc("getblockchaininfo"))
                genesis = rpc("getblockhash", "0")
            except (subprocess.SubprocessError, ValueError):
                time.sleep(5)
                continue
            if info["chain"] != "main" or genesis != GENESIS or info["pruned"] is not False:
                raise RuntimeError("unexpected mainnet chain identity or pruning")
            if info["blocks"] >= a.height:
                if rpc("getblockhash", str(a.height)) != a.hash:
                    raise RuntimeError("mainnet anchor mismatch")
                return {"chain": info, "quantumshield": json.loads(rpc("getquantumshieldinfo")),
                        "network": json.loads(rpc("getnetworkinfo"))}
            if restart:
                raise RuntimeError("restart lost the verified anchor")
            print(f"mainnet height {info['blocks']} / {a.height}", flush=True)
            time.sleep(15)
        raise TimeoutError("mainnet anchor not reached within operator timeout")

    def stop():
        nonlocal process, log
        if process is None:
            return
        try:
            if process.poll() is None:
                try:
                    rpc("stop")
                    process.wait(timeout=300)
                except (subprocess.SubprocessError, OSError):
                    process.terminate()
                    process.wait(timeout=300)
                    raise RuntimeError("clean RPC shutdown not verified")
            if process.returncode != 0:
                raise RuntimeError("daemon did not exit cleanly")
        finally:
            if process.poll() is not None:
                process = None
                log.close()
                log = None

    try:
        start("sync", True)
        report["before_restart"] = observe(time.monotonic() + a.timeout_seconds, False)
        stop()
        start("restart", False)
        report["after_restart"] = observe(time.monotonic() + 600, True)
        if report["after_restart"]["network"]["networkactive"] is not False:
            raise RuntimeError("offline restart unexpectedly enabled networking")
        if report["after_restart"]["chain"]["blocks"] < report["before_restart"]["chain"]["blocks"]:
            raise RuntimeError("restart lost previously observed height")
        stop()
        report["status"] = "MAINNET_ANCHOR_AND_RESTART_PASSED"
    except Exception as exc:
        report["error"] = str(exc)
    finally:
        try:
            if process is not None:
                stop()
        except Exception as exc:
            report["shutdown_error"] = str(exc)
            report["status"] = "FAILED"
        (output / "mainnet-summary.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
        print("Mainnet evidence:", output / "mainnet-summary.json", flush=True)
    return 0 if report["status"] == "MAINNET_ANCHOR_AND_RESTART_PASSED" else 1

if __name__ == "__main__":
    raise SystemExit(main())
