#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Run Profundus research checks or an isolated integrated test campaign."""
import argparse
import ast
import collections
import csv
import os
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

PIN = "343daac8f3507248311e9344bd7e8ca9e828a794"
SOURCE = Path(__file__).resolve().parent.parent
ROOT = SOURCE.parent.parent
NATIVE = {"quantumshield.verify_contract", "quantumshield.hybrid_contract",
          "quantumshield.openssl_roundtrip", "quantumshield.openssl_hybrid",
          "profundus.hybrid_candidate"}
MODELS = {
    "profundus-protected-output": ("test_reference.ReferenceTests", (
        "test_exact_witness_shape", "test_key_binding",
        "test_every_transaction_field_is_bound", "test_literal_serialization",
        "test_bounds", "test_checked_work_budget")),
    "profundus-wallet": ("test_migration_model.MigrationTests", (
        "test_exact_plan_approval", "test_readiness_fail_closed",
        "test_wrong_chain_key_or_tip", "test_conservation_and_duplicates",
        "test_reorg_and_conflict_status")),
}


def run(cmd, log, cwd=None):
    with log.open("xb") as out:
        result = subprocess.run(cmd, cwd=cwd, stdout=out, stderr=subprocess.STDOUT,
                                check=False)
    if result.returncode:
        raise RuntimeError(f"exit {result.returncode}: {log.name}")
    return log.read_text(encoding="utf-8", errors="replace")


def git_status(path, log):
    return run(["git", "-C", str(path), "status", "--porcelain",
                "--untracked-files=all"], log).strip()


def models(evidence):
    # A separate process for each suite avoids module-name collisions.
    # Require the exact expected test inventory and actual successful results.
    script = """
import json, sys, unittest
expected = set(json.loads(sys.argv[1]))
suite = unittest.defaultTestLoader.loadTestsFromName(sys.argv[2])
observed = {test.id() for test in suite}
if observed != expected or suite.countTestCases() != len(expected):
    raise SystemExit("test inventory mismatch")
result = unittest.TextTestRunner(verbosity=2).run(suite)
if (not result.wasSuccessful() or result.testsRun != len(expected)
        or result.skipped or result.expectedFailures or result.unexpectedSuccesses):
    raise SystemExit("not every expected test passed")
"""
    total = 0
    for folder, (suite, names) in MODELS.items():
        expected = [suite + "." + name for name in names]
        run([sys.executable, "-B", "-c", script, json.dumps(expected), suite],
            evidence / (folder + ".log"), SOURCE / folder)
        total += len(expected)
    return total


def native(evidence):
    build = evidence / "native-build"
    run(["cmake", "--version"], evidence / "cmake-version.log")
    run(["ctest", "--version"], evidence / "ctest-version.log")
    run(["cmake", "-S", str(SOURCE / "profundus-hybrid-candidate"),
         "-B", str(build), "-DCMAKE_BUILD_TYPE=Release", "-DBUILD_TESTING=ON"],
        evidence / "configure.log")
    dep = build / "_deps" / "qs_candidate-src"
    for stage in ("before",):
        actual = run(["git", "-C", str(dep), "rev-parse", "HEAD"],
                     evidence / ("qs-pin-" + stage + ".log")).strip()
        if actual != PIN or git_status(dep, evidence / ("qs-status-" + stage + ".log")):
            raise RuntimeError("unexpected dependency revision or modifications")
    run(["cmake", "--build", str(build), "--config", "Release"],
        evidence / "build.log")
    inventory = json.loads(run(["ctest", "--test-dir", str(build), "-C", "Release",
                                "--show-only=json-v1"], evidence / "inventory.json"))
    names = [item["name"] for item in inventory["tests"]]
    if len(names) != len(NATIVE) or set(names) != NATIVE:
        raise RuntimeError("native inventory mismatch")
    result_file = evidence / "results.xml"
    run(["ctest", "--test-dir", str(build), "-C", "Release", "--output-on-failure",
         "--no-tests=error", "--output-junit", str(result_file)], evidence / "ctest.log")
    cases = list(ET.parse(result_file).getroot().iter("testcase"))
    passed = [case.get("name") for case in cases
              if case.get("status", "run") == "run"
              and not any(case.find(tag) is not None for tag in ("failure", "error", "skipped"))]
    if len(cases) != len(NATIVE) or len(passed) != len(NATIVE) or set(passed) != NATIVE:
        raise RuntimeError("native tests missing, skipped or failed")
    actual = run(["git", "-C", str(dep), "rev-parse", "HEAD"],
                 evidence / "qs-pin-after.log").strip()
    if actual != PIN or git_status(dep, evidence / "qs-status-after.log"):
        raise RuntimeError("dependency changed")
    return sorted(passed)


def functional_inventory(runner):
    """Extract the exact extended list without importing or executing runner code.
    Only the pinned literal list schema and two known named entries are supported.
    BUILD_BENCH is explicitly OFF for this campaign.
    """
    tree = ast.parse(runner.read_text(encoding="utf-8"))
    named_entries = {"TOOL_BENCH_SANITY_CHECK":"tool_bench_sanity_check.py",
                     "TEST_FRAMEWORK_UNIT_TESTS":"feature_framework_unit_tests.py"}
    values = {}
    for node in tree.body:
        if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name):
            name = node.targets[0].id
            if name in ("EXTENDED_SCRIPTS","BASE_SCRIPTS","ALL_SCRIPTS") or name in named_entries:
                if name in values:
                    raise ValueError("duplicate functional inventory assignment")
                values[name] = node.value
    for name,expected in named_entries.items():
        if name not in values or ast.literal_eval(values[name])!=expected:
            raise ValueError("missing or unexpected named functional entry: "+name)
    combined = values["ALL_SCRIPTS"]
    if not (isinstance(combined,ast.BinOp) and isinstance(combined.op,ast.Add)
            and isinstance(combined.left,ast.Name) and combined.left.id=="EXTENDED_SCRIPTS"
            and isinstance(combined.right,ast.Name) and combined.right.id=="BASE_SCRIPTS"):
        raise ValueError("unexpected functional runner combined inventory")
    names = []
    for group in ("EXTENDED_SCRIPTS","BASE_SCRIPTS"):
        if not isinstance(values[group],ast.List):
            raise ValueError("unsupported functional list schema")
        for item in values[group].elts:
            if isinstance(item,ast.Name):
                if item.id not in named_entries:
                    raise ValueError("unsupported named functional entry: "+item.id)
                name = named_entries[item.id]
            else:
                name = ast.literal_eval(item)
            if not isinstance(name,str) or not name.split() or not name.split()[0].endswith(".py"):
                raise ValueError("invalid functional test name")
            names.append(name)
    if not names or len(names)!=len(set(names)):
        raise ValueError("empty or duplicate functional inventory")
    if not set(named_entries.values()).issubset(names):
        raise ValueError("missing required named functional test")
    return names


def result_summary(expected, rows, exit_code):
    """Account for every expected entry; never silently accept missing or skipped tests."""
    if not expected or len(expected)!=len(set(expected)):
        raise ValueError("invalid expected test inventory")
    observed = [name for name,_ in rows]
    categories = {status:sorted(name for name,s in rows if s==status)
                  for status in ("Passed","Failed","Skipped")}
    missing = sorted(set(expected)-set(observed))
    unexpected = sorted(set(observed)-set(expected))
    duplicates = sorted(n for n,count in collections.Counter(observed).items() if count>1)
    unknown = sorted((name,status) for name,status in rows if status not in categories)
    return {"passed":categories["Passed"],"failed":categories["Failed"],
            "skipped":categories["Skipped"],"missing":missing,"unexpected":unexpected,
            "duplicates":duplicates,"unknown_status":unknown,"exit_code":exit_code,
            "complete":not (exit_code or categories["Failed"] or categories["Skipped"]
                            or missing or unexpected or duplicates or unknown)}


def ctest_summary(expected, xml, exit_code):
    rows = []
    for case in ET.parse(xml).getroot().iter("testcase"):
        name = case.get("name")
        if not name:
            raise ValueError("missing JUnit test name")
        if any(case.find(tag) is not None for tag in ("failure","error")):
            status = "Failed"
        elif case.find("skipped") is not None or case.get("status")=="notrun":
            status = "Skipped"
        elif case.get("status")=="run":
            status = "Passed"
        else:
            status = "Unknown"
        rows.append((name,status))
    return result_summary(expected,rows,exit_code)


def functional_summary(expected, output, exit_code):
    with output.open(newline="",encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames!=["test","status","duration(seconds)"]:
            raise ValueError("unexpected functional result header")
        rows = list(reader)
    if any(set(row)!={"test","status","duration(seconds)"} or
           not row["test"] or not row["status"] or not row["duration(seconds)"]
           for row in rows):
        raise ValueError("malformed functional result row")
    totals = [r for r in rows if r["test"]=="ALL"]
    result = result_summary(expected,[(r["test"],r["status"]) for r in rows if r["test"]!="ALL"],exit_code)
    result["total_status"] = totals[0]["status"] if len(totals)==1 else "INVALID"
    result["complete"] = result["complete"] and result["total_status"]=="Passed"
    return result


def file_digest(path):
    # Build and test logs can be very large; never read the whole log into RAM.
    with path.open("rb") as inp:
        digest = hashlib.sha256()
        for chunk in iter(lambda:inp.read(1024*1024),b""):
            digest.update(chunk)
        return digest.hexdigest()


def operator_identity(build, evidence, headless, core=None):
    """Reuse the qualified native build for operator-facing identity evidence."""
    core = core if core is not None else ROOT / "aurzola-core"
    manifest = core / "localisation/identity/aurzola.json"
    identity = json.loads(manifest.read_text(encoding="utf-8"))
    roles = ["launcher", "daemon", "cli", "wallet", "transaction", "utility"]
    if not headless:
        roles.append("gui")
    names = [identity["executables"][role] for role in roles]
    if len(names) != len(set(names)):
        raise ValueError("duplicate operator executable name")
    bindir = build / "bin"
    manuals = evidence / "operator-manuals"
    command = [sys.executable, "-B", str(core/"contrib/devtools/generate-manuals.py"),
               "--manifest", str(manifest), "--bin-dir", str(bindir),
               "--output-dir", str(manuals)]
    for role in roles:
        command.extend(["--role", role])
    run(command, evidence/"operator-manuals.log")
    records = json.loads((manuals/"manual-evidence.json").read_text(encoding="utf-8"))
    binaries = records["binaries"]
    if records["status"] != "candidate-review-required" or [r["name"] for r in binaries] != names:
        raise ValueError("unexpected native manual inventory")
    for item in binaries:
        if item["sha256"] != file_digest(bindir/item["name"]):
            raise ValueError("operator binary changed after manual capture")
        if "1.0.0-transition3-dev" not in item["version"]:
            raise ValueError("unexpected Profundus public version: " + item["name"])
    config = evidence/"aurzola.conf.example"
    run([sys.executable,"-B",str(core/"contrib/devtools/generate-config-reference.py"),
         "--daemon",str(bindir/identity["executables"]["daemon"]),
         "--output",str(config)],evidence/"operator-config.log")
    if any(not line.startswith("#") for line in config.read_text(encoding="utf-8").splitlines()):
        raise ValueError("configuration reference contains active settings")
    if any(item["sha256"] != file_digest(bindir/item["name"]) for item in binaries):
        raise ValueError("operator binary changed during identity capture")
    files = [manuals/(name+".1") for name in names] + [manuals/"manual-evidence.json",config]
    return {"status":"CAPTURED_REVIEW_REQUIRED","roles":roles,
            "gui_omitted":headless,"binaries":binaries,
            "files":{str(p.relative_to(evidence)):file_digest(p) for p in files},
            "scope":"native help/version and candidate reference capture only; no service or install qualification"}


def verify_checkout(path, expected):
    """Verify a resolved dependency, not just the configured revision."""
    path = path.resolve(strict=True)
    def git(*args):
        return subprocess.check_output(["git","-C",str(path),*args],text=True).strip()
    if Path(git("rev-parse","--show-toplevel")).resolve() != path:
        raise RuntimeError("dependency is not its own checkout: " + str(path))
    actual = git("rev-parse","HEAD")
    if actual != expected or git("status","--porcelain","--untracked-files=all","--ignore-submodules=none"):
        raise RuntimeError("dependency revision or clean-tree mismatch: " + str(path))
    return {"revision":actual,"path":str(path)}


def resolved_modules(build, expected, headless, root=None):
    root = ROOT if root is None else root
    cache = {}
    for line in (build/"CMakeCache.txt").read_text(encoding="utf-8").splitlines():
        if line and not line.startswith(("#","//")) and "=" in line:
            key, value = line.split("=",1)
            cache[key.split(":",1)[0]] = value
    base = (build/"_deps").resolve()
    if not cache.get("FETCHCONTENT_BASE_DIR") or Path(cache["FETCHCONTENT_BASE_DIR"]).resolve() != base:
        raise RuntimeError("unexpected FetchContent base directory")
    mapping = {"Xnuva-RandomX-Engine":"xnuva_shared_randomx_foundation",
               "Xnuva-Difficulty-Resilience":"aurzola_shared_resilience",
               "Xnuva-Mining-Module":"aurzola_shared_mining"}
    manifest = json.loads((root/"aurzola-core/cmake/ProfundusModulePins.json").read_text(encoding="utf-8"))
    if manifest["schema"] != 1 or len(manifest["modules"]) != 9:
        raise ValueError("unexpected Profundus header module inventory")
    for module in manifest["modules"]:
        mapping[module["repository"]] = module["key"]
    if set(expected) != set(mapping) | {"Localisation"}:
        raise ValueError("unexpected direct module inventory")
    if cache.get("FETCHCONTENT_SOURCE_DIR_TAOX_SHARED_RANDOMX_FOUNDATION"):
        raise RuntimeError("obsolete RandomX source override")
    results = {}
    for name,key in mapping.items():
        if cache.get("FETCHCONTENT_SOURCE_DIR_"+key.upper()):
            raise RuntimeError("unreviewed dependency override: "+name)
        if name == "Xnuva-Mining-Module":
            if cache.get("AURZOLA_NATIVE_CPU_MINING") != "OFF":
                raise RuntimeError("unexpected experimental native mining mode")
            results[name] = {"status":"NOT_ENABLED","configured_pin":expected[name]}
        else:
            results[name] = verify_checkout(base/(key+"-src"),expected[name])
    if headless:
        results["Localisation"] = {"status":"NOT_ENABLED","configured_pin":expected["Localisation"]}
    else:
        if cache.get("XNUVA_SHARED_LOCALISATION") != "ON":
            raise RuntimeError("shared localisation not enabled")
        results["Localisation"] = verify_checkout(root/"modules/localisation",expected["Localisation"])
    return results


def explicit_native_campaign(build, evidence, env):
    """Run existing explicit native fixtures from the same integrated build."""
    result = {}
    clean_env = dict(env)
    for key in ("PROFUNDUS_BACKUP_ROOT", "PROFUNDUS_BACKUP_PHASE"):
        clean_env.pop(key, None)

    def execute(name, command, child_env, timeout, marker=None):
        log = evidence / (name + ".log")
        try:
            with log.open("xb") as out:
                completed = subprocess.run(command, stdout=out, stderr=subprocess.STDOUT,
                    env=child_env, timeout=timeout, check=False)
            if completed.returncode:
                raise RuntimeError(f"exit {completed.returncode}")
            if marker is not None:
                with log.open(encoding="utf-8", errors="replace") as inp:
                    if not any(marker in line for line in inp):
                        raise RuntimeError("required execution marker absent")
            result[name] = {"status": "PASS", "log": log.name}
            return True
        except Exception as exc:
            result[name] = {"status": "FAIL", "log": log.name, "error": str(exc)}
            return False

    for name in ("xnuva-randomx-selftest", "xnuva-randomx-wrong-seed-test",
                 "xnuva-headerssync-regression"):
        execute(name, [str(build / "bin" / name)], clean_env, 900)

    with tempfile.TemporaryDirectory(prefix="disposable-wallet-", dir=evidence) as tmp:
        root = Path(tmp)
        fixture_env = dict(clean_env, PROFUNDUS_BACKUP_ROOT=str(root))
        command = [str(build / "bin/test_bitcoin"),
            "--run_test=profundus_adapter_tests/regtest_cross_process_wallet_backup",
            "--catch_system_error=no", "--log_level=message", "--", "DEBUG_LOG_OUT"]
        writer = execute("cross-process-writer", command,
            dict(fixture_env, PROFUNDUS_BACKUP_PHASE="write"), 600,
            "F4E3 writer: encrypted backup pair and public commitment created")
        backup = root / "fixture-backup"
        if writer and all((backup / n).is_file() and (backup / n).stat().st_size > 0
                          for n in ("owner.sqlite", "sidecar.sqlite", "commitment.bin")) and (
                              backup / "commitment.bin").stat().st_size == 32:
            execute("cross-process-reader", command,
                dict(fixture_env, PROFUNDUS_BACKUP_PHASE="read"), 600,
                "F4E3 reader: independent process restored keys and mined protected spend")
        else:
            result["cross-process-reader"] = {"status": "BLOCKED",
                "error": "writer failed or expected backup pair is incomplete"}

    return {"complete": all(item["status"] == "PASS" for item in result.values()),
            "cases": result,
            "scope": "existing offline diagnostics and disposable regtest fixture; not mainnet activation"}


def core_campaign(evidence, args, report):
    """Fresh integrated build, all registered CTests, optional extended functional suite."""
    # The pinned localisation tools import sibling Python modules during CMake/build.
    # Suppress generated bytecode before either subprocess starts, not only during tests.
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    build = evidence / "core-build"
    for cmd, name in ((["cmake","--version"],"cmake"),(["ctest","--version"],"ctest"),
                      (["c++","--version"],"compiler"),(["pkgconf","--modversion","openssl"],"openssl")):
        run(cmd,evidence / ("core-" + name + "-version.log"))
    run(["pkgconf","--atleast-version=3.5","openssl"],evidence / "core-openssl-check.log")
    flags = ["-DCMAKE_BUILD_TYPE=Release","-DAURZOLA_ENABLE_QUANTUMSHIELD=ON",
             "-DXNUVA_ENABLE_RANDOMX=ON","-DENABLE_IPC=OFF","-DENABLE_WALLET=ON",
             "-DBUILD_TESTS=ON","-DBUILD_DAEMON=ON","-DBUILD_CLI=ON","-DBUILD_BENCH=OFF",
             "-DBUILD_BITCOIN_BIN=ON","-DBUILD_WALLET_TOOL=ON","-DBUILD_TX=ON","-DBUILD_UTIL=ON",
             "-DWITH_CCACHE=OFF","-DPROFUNDUS_TEST_QUEUED_IMPORT_FAULT=ON",
             "-DBUILD_GUI=" + ("OFF" if args.headless else "ON"),
             "-DBUILD_GUI_TESTS=" + ("OFF" if args.headless else "ON"),
             "-DWITH_QRENCODE=OFF","-DWITH_DBUS=OFF"]
    flags.append("-DAURZOLA_NATIVE_CPU_MINING=OFF")
    if not args.headless:
        flags.append("-DXNUVA_SHARED_LOCALISATION=ON")
    pin_report = json.loads(run([sys.executable,"-B",str(ROOT/"programme/qualification/profundus-identity/module_pin_inventory.py"),
                                "--root",str(ROOT)],evidence/"configured-module-pins.json"))
    if pin_report["commit"] != report["source_commit"]:
        raise RuntimeError("module inventory source revision differs")
    expected = {m["module"]:m["revision"] for m in pin_report["modules"]}
    if len(expected) != len(pin_report["modules"]):
        raise RuntimeError("duplicate configured module")
    if not args.headless:
        verify_checkout(ROOT/"modules/localisation",expected["Localisation"])
    report["core_configure_flags"] = flags
    run(["cmake","-S",str(ROOT/"aurzola-core"),"-B",str(build),*flags],evidence/"core-configure.log")
    cache = (build/"CMakeCache.txt").read_text(encoding="utf-8").splitlines()
    for flag in flags:
        key,value = flag[2:].split("=",1)
        if key == "CMAKE_BUILD_TYPE":
            continue
        if f"{key}:BOOL={value}" not in cache and f"{key}:INTERNAL={value}" not in cache:
            raise RuntimeError("configured option differs: " + key)
    report["resolved_modules_before_build"] = resolved_modules(build,expected,args.headless)
    with (evidence/"core-build.log").open("xb") as log:
        subprocess.run(["cmake","--build",str(build),"--parallel",str(args.jobs),
                        "--target","all","xnuva-headerssync-regression"],
                       stdout=log,stderr=subprocess.STDOUT,check=True)
    report["resolved_modules_after_build"] = resolved_modules(build,expected,args.headless)
    if report["resolved_modules_before_build"] != report["resolved_modules_after_build"]:
        raise RuntimeError("resolved dependency evidence changed during build")
    inventory = json.loads(run(["ctest","--test-dir",str(build),"--show-only=json-v1"],
                               evidence/"core-inventory.json"))
    names = [item["name"] for item in inventory["tests"]]
    required = {"profundus.pq_provider_smoke","profundus.protected_tx",
                "profundus.validation_candidate","profundus.wallet_keys_candidate",
                "profundus_adapter_tests","validation_tests","wallet_tests"}
    if not args.headless:
        required.add("test_bitcoin-qt")
    if not required.issubset(names) or len(set(names)) != len(names):
        raise RuntimeError("missing or duplicate required core tests")
    report["core_inventory_count"] = len(names)
    report["core_required_tests"] = sorted(required)
    env = dict(os.environ)
    env["QT_QPA_PLATFORM"] = "minimal"
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    for key in ("PROFUNDUS_BACKUP_ROOT", "PROFUNDUS_BACKUP_PHASE"):
        env.pop(key, None)
    xml = evidence/"core-results.xml"
    with (evidence/"core-ctest.log").open("xb") as log:
        result = subprocess.run(["ctest","--test-dir",str(build),"--parallel",str(args.jobs),
            "--output-on-failure","--no-tests=error","--output-junit",str(xml)],
            stdout=log,stderr=subprocess.STDOUT,env=env,check=False)
    report["core_results"] = ctest_summary(names,xml,result.returncode)
    complete = report["core_results"]["complete"]
    report["explicit_native"] = explicit_native_campaign(build, evidence, env)
    complete = complete and report["explicit_native"]["complete"]
    if args.functional:
        runner = build/"test"/"functional"/"test_runner.py"
        if not runner.is_file():
            raise RuntimeError("configured functional runner missing")
        expected = functional_inventory(runner)
        (evidence/"functional-inventory.json").write_text(json.dumps(expected,indent=2)+"\n",encoding="utf-8")
        report["functional_inventory_count"] = len(expected)
        output = evidence/"functional-results.csv"
        scratch = evidence/"functional-tmp"
        scratch.mkdir()
        # Isolated host/VM is an operator prerequisite, not a sandbox created here.
        with (evidence/"functional.log").open("xb") as log:
            result = subprocess.run([sys.executable,"-B",str(runner),"--extended",
                "--jobs",str(args.jobs),"--tmpdirprefix",str(scratch),"--resultsfile",str(output)],
                stdout=log,stderr=subprocess.STDOUT,cwd=build,env=env,check=False)
        report["functional_results"] = functional_summary(expected,output,result.returncode)
        complete = complete and report["functional_results"]["complete"]
    else:
        report["functional_results"] = "NOT_RUN"
        complete = False
    # Use the same binaries; no second build. Failure must remain visible
    # without suppressing the already collected regression evidence.
    try:
        report["operator_identity"] = operator_identity(build,evidence,args.headless)
    except Exception as exc:
        report["operator_identity"] = {"status":"FAILED","error":str(exc)}
        complete = False
    return complete


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path, help="New directory outside the repository")
    parser.add_argument("--native", action="store_true", help="Also build OpenSSL >=3.5 laboratory suite")
    parser.add_argument("--core",action="store_true",help="Fresh integrated campaign instead of legacy lab mode")
    parser.add_argument("--expected-commit",help="Exact frozen 40-hex source revision")
    parser.add_argument("--jobs",type=int,default=2,help="Operator-controlled parallelism")
    parser.add_argument("--headless",action="store_true",help="Explicitly omit GUI")
    parser.add_argument("--functional",action="store_true",help="Run extended functional suite in isolated lab")
    parser.add_argument("--isolated",action="store_true",help="Confirm isolated lab, no production data or peers")
    args = parser.parse_args()
    if not 1 <= args.jobs <= 64:
        parser.error("--jobs must be between 1 and 64")
    if args.core and (not args.expected_commit or len(args.expected_commit)!=40 or
            any(c not in "0123456789abcdef" for c in args.expected_commit) or not args.isolated or args.native):
        parser.error("--core requires --expected-commit and --isolated, not --native")
    if not args.core and (args.functional or args.headless or args.isolated or args.expected_commit):
        parser.error("integrated campaign options require --core")
    evidence = args.evidence.resolve()
    if evidence == ROOT or ROOT in evidence.parents:
        parser.error("evidence must be outside the source repository")
    evidence.mkdir(parents=True, exist_ok=False)
    report = {"status": "FAILED", "research_only": True, "native_requested": args.native,
              "python": sys.version, "platform": platform.platform(),
              "production_gates_passed": [], "network_tests": "NOT_RUN",
              "production_release_eligible": False,
              "build_scope": "isolated qualification; fault injection confined to test executable; no production release approval" if args.core else "laboratory"}
    try:
        report["source_commit"] = run(["git", "-C", str(ROOT), "rev-parse", "HEAD"],
                                      evidence / "source-before.log").strip()
        if git_status(ROOT, evidence / "source-status-before.log"):
            raise RuntimeError("source checkout is dirty")
        if args.core:
            if report["source_commit"] != args.expected_commit:
                raise RuntimeError("source revision does not match frozen candidate")
            report["campaign"] = "integrated_core"
            report["core_complete"] = core_campaign(evidence,args,report)
        else:
            report["model_tests_passed"] = models(evidence)
        if args.native:
            report["native_tests_passed"] = native(evidence)
        elif not args.core:
            report["native_tests"] = "NOT_RUN"
        after = run(["git", "-C", str(ROOT), "rev-parse", "HEAD"],
                    evidence / "source-after.log").strip()
        if after != report["source_commit"] or git_status(ROOT, evidence / "source-status-after.log"):
            raise RuntimeError("source checkout changed")
        if args.core:
            report["status"] = "INTEGRATED_TESTS_PASSED" if report["core_complete"] else "INTEGRATED_REVIEW_REQUIRED"
            return 0 if report["core_complete"] else 1
        report["status"] = "LAB_TESTS_PASSED" if args.native else "MODEL_TESTS_PASSED_ONLY"
        return 0
    except Exception as exc:
        report["error"] = str(exc)
        print(f"Qualification failed: {exc}")
        return 1
    finally:
        (evidence / "summary.json").write_text(json.dumps(report, indent=2, sort_keys=True)+"\n",
                                               encoding="utf-8")
        files = sorted(p for p in evidence.iterdir() if p.is_file())
        (evidence / "SHA256SUMS").write_text("".join(
            file_digest(p)+"  "+p.name+"\n" for p in files),
            encoding="utf-8")
        print(f"Evidence: {evidence / 'summary.json'}")


if __name__ == "__main__":
    raise SystemExit(main())
