#!/usr/bin/env python3
"""Qualify exact ERH-02 staged packages, not production integrations."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

PACKAGES = [
  [
    "MOD-09",
    "82c1010e938e22b0dd10b7d0202fbad264965260",
    "XnuvaPowTransition",
    "PowTransition",
    1
  ],
  [
    "MOD-10",
    "570c9f1b4badb143c2b7adcea4606b066dbb0df1",
    "XnuvaPowSeedTracker",
    "PowSeedTracker",
    1
  ],
  [
    "MOD-11",
    "850d7a75cea474365c32d47b5daaf201bf0916e1",
    "XnuvaPowRetarget",
    "PowRetarget",
    1
  ],
  [
    "MOD-12",
    "7f520a51ab797551274a6f299e21526d98f05fcf",
    "XnuvaPowTargetWork",
    "PowTargetWork",
    1
  ],
  [
    "MOD-13",
    "d81d7c53e17f227a4288968b137642657cd9af35",
    "XnuvaChainAncestry",
    "ChainAncestry",
    1
  ],
  [
    "MOD-14",
    "fddff0e502c41240b9fb0a8ad0fc61af061e1fc1",
    "XnuvaAtomicAmount",
    "AtomicAmount",
    2
  ],
  [
    "MOD-15",
    "7d47165d5cedbb2a8bab9aa122b9a5d46bc73a1e",
    "XnuvaFeeRatio",
    "FeeRatio",
    2
  ],
  [
    "MOD-16",
    "4f1d44fdaece4a6672f78fd31fc97e85139fd8d5",
    "XnuvaTransactionStructure",
    "TransactionStructure",
    3
  ],
  [
    "MOD-17",
    "0e58c69f58e251939aec120b95b6222d680c0fe6",
    "XnuvaMerkleCommitment",
    "MerkleCommitment",
    2
  ]
]
ROOT = Path(__file__).resolve().parents[3]
PACKAGE_PATH = "programme/module-extraction/package"

def run(*args, **kwargs):
    return subprocess.run(args, check=True, **kwargs)

def inventory(build, expected):
    result = run("ctest", "--test-dir", str(build), "--show-only=json-v1",
                 stdout=subprocess.PIPE, text=True)
    names = [t["name"] for t in json.loads(result.stdout)["tests"]]
    if len(names) != len(set(names)) or set(names) != set(expected):
        raise RuntimeError(f"Unexpected test inventory: {names}")
    run("ctest", "--test-dir", str(build), "--output-on-failure", "--no-tests=error")

def main():
    with tempfile.TemporaryDirectory(prefix="profundus-exports-") as tmp:
        root = Path(tmp)
        prefix = root / "prefix"
        for module, revision, package, target, count in PACKAGES:
            print(f"=== {module} {revision} {package} ===", flush=True)
            src = root / module / "source"
            src.mkdir(parents=True)
            # Fetch the immutable reviewed commit, never a moving staging branch.
            # The CI checkout's origin is the same Aurzola repository.
            run("git", "-C", str(ROOT), "fetch", "--no-tags", "--depth=1", "origin", revision)
            got = run("git", "-C", str(ROOT), "rev-parse", "FETCH_HEAD",
                      stdout=subprocess.PIPE, text=True).stdout.strip()
            if got != revision:
                raise RuntimeError("Staging revision mismatch")
            archive = src.parent / "package.tar"
            with archive.open("xb") as out:
                run("git", "-C", str(ROOT), "archive", revision + ":" + PACKAGE_PATH,
                    stdout=out)
            run("tar", "-xf", str(archive), "-C", str(src))
            build = src.parent / "build"
            # Debug keeps assertions enabled even for older package fixtures.
            opts = ["-DCMAKE_BUILD_TYPE=Debug", "-DCMAKE_PREFIX_PATH=" + str(prefix),
                    "-DCMAKE_INSTALL_PREFIX=" + str(prefix),
                    "-DCMAKE_FIND_USE_PACKAGE_REGISTRY=OFF",
                    "-DCMAKE_FIND_USE_SYSTEM_PACKAGE_REGISTRY=OFF"]
            run("cmake", "-S", str(src), "-B", str(build), *opts, "-DBUILD_TESTING=ON")
            run("cmake", "--build", str(build), "--parallel", "2")
            extra = {"MOD-14": ["decimal_contract"], "MOD-15": ["fallback"],
                     "MOD-16": ["lock_contract", "value_contract"],
                     "MOD-17": ["path_contract"]}.get(module, [])
            expected = [package + ".contract"] + [package + "." + x for x in extra]
            if len(expected) != count:
                raise RuntimeError("Incorrect expected fixture count")
            inventory(build, expected)
            run("cmake", "--install", str(build))
            consumer = src.parent / "consumer"
            consumer.mkdir()
            # Separate downstream project: compile the existing contract using
            # installed headers and exported targets, not source include paths.
            shutil.copyfile(src / "tests/contract.cpp", consumer / "main.cpp")
            (consumer / "CMakeLists.txt").write_text(
                "cmake_minimum_required(VERSION 3.22)\n"
                "project(ExportConsumer LANGUAGES CXX)\n"
                f"find_package({package} CONFIG REQUIRED PATHS \"{prefix}\" NO_DEFAULT_PATH)\n"
                "add_executable(consumer main.cpp)\n"
                + ("find_package(Boost REQUIRED)\n" if module == "MOD-12" else "")
                + f"target_link_libraries(consumer PRIVATE Xnuva::{target}"
                + (" Boost::headers" if module == "MOD-12" else "") + ")\n"
                + "enable_testing()\nadd_test(NAME imported_contract COMMAND consumer)\n",
                encoding="utf-8")
            imported = src.parent / "imported"
            run("cmake", "-S", str(consumer), "-B", str(imported), *opts)
            run("cmake", "--build", str(imported), "--parallel", "2")
            inventory(imported, ["imported_contract"])
            print(f"PASS: {module} staged standalone and installed consumer", flush=True)
        print("PASS: nine staged exports; no independent repository or coin qualification claimed")

if __name__ == "__main__":
    main()
