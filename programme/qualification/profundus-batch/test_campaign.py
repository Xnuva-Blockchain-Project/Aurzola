# SPDX-License-Identifier: MIT
import csv
import hashlib
import json
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
from run_batch import (ROOT, functional_inventory, result_summary, ctest_summary,
                       functional_summary, file_digest, operator_identity, resolved_modules, verify_checkout,
                       explicit_native_campaign)

class CampaignTests(unittest.TestCase):
    def test_actual_runner_inventory(self):
        names = functional_inventory(ROOT/"aurzola-core/test/functional/test_runner.py")
        self.assertGreater(len(names),100)
        self.assertIn("feature_pruning.py",names)
        self.assertIn("tool_bench_sanity_check.py",names)
        self.assertIn("feature_framework_unit_tests.py",names)
        self.assertIn("p2p_node_network_limited.py --v1transport",names)
        self.assertEqual(len(names),len(set(names)))

    def test_inventory_fail_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"runner.py"
            source=('TOOL_BENCH_SANITY_CHECK="tool_bench_sanity_check.py"\n'
                    'TEST_FRAMEWORK_UNIT_TESTS="feature_framework_unit_tests.py"\n'
                    'EXTENDED_SCRIPTS=["a.py"]\n'
                    'BASE_SCRIPTS=[TOOL_BENCH_SANITY_CHECK,TEST_FRAMEWORK_UNIT_TESTS,"b.py"]\n'
                    'ALL_SCRIPTS=EXTENDED_SCRIPTS+BASE_SCRIPTS\n')
            path.write_text(source)
            self.assertEqual(functional_inventory(path),["a.py","tool_bench_sanity_check.py","feature_framework_unit_tests.py","b.py"])
            for changed in (source.replace('"b.py"','"a.py"'),
                            source.replace('EXTENDED_SCRIPTS+BASE_SCRIPTS','BASE_SCRIPTS'),
                            source.replace('"b.py"','dangerous()'),
                            source.replace('"b.py"','UNKNOWN_ENTRY'),
                            source.replace('feature_framework_unit_tests.py','unexpected.py'),
                            source.replace(',TEST_FRAMEWORK_UNIT_TESTS,',',')):
                path.write_text(changed)
                self.assertRaises(ValueError,functional_inventory,path)

    def test_result_accounting(self):
        expected=["a","b"]
        good=[("a","Passed"),("b","Passed")]
        self.assertTrue(result_summary(expected,good,0)["complete"])
        for rows,rc in ((good,1),(good[:1],0),(good+[("c","Passed")],0),
                        (good+[good[0]],0),([("a","Skipped"),good[1]],0),
                        ([("a","Failed"),good[1]],0),([("a","Unknown"),good[1]],0)):
            self.assertFalse(result_summary(expected,rows,rc)["complete"])

    def test_junit_status(self):
        with tempfile.TemporaryDirectory() as tmp:
            xml=Path(tmp)/"junit.xml"
            def check(body):
                xml.write_text("<testsuite>"+body+"</testsuite>")
                return ctest_summary(["a","b"],xml,0)
            first='<testcase name="a" status="run"/>'
            self.assertTrue(check(first+'<testcase name="b" status="run"/>')["complete"])
            self.assertFalse(check(first+'<testcase name="b" status="run"><failure/></testcase>')["complete"])
            self.assertFalse(check(first+'<testcase name="b" status="notrun"><skipped/></testcase>')["complete"])
            self.assertFalse(check(first+'<testcase name="b"/>')["complete"])
            self.assertFalse(check(first)["complete"])

    def test_functional_exact_csv(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"results.csv"
            good=[["a.py","Passed","1"],["b.py --mode","Passed","2"]]
            def check(rows,total="Passed"):
                with path.open("w",newline="") as out:
                    w=csv.writer(out)
                    w.writerow(["test","status","duration(seconds)"])
                    w.writerows(rows)
                    if total is not None: w.writerow(["ALL",total,"3"])
                return functional_summary(["a.py","b.py --mode"],path,0)
            self.assertTrue(check(good)["complete"])
            self.assertFalse(check(good[:1])["complete"])
            self.assertFalse(check(good+[good[0]])["complete"])
            self.assertFalse(check([good[0],["b.py --mode","Skipped","0"]])["complete"])
            self.assertFalse(check(good,"Failed")["complete"])
            self.assertFalse(check(good,None)["complete"])

    def test_native_operator_capture_fixture(self):
        import json
        core = ROOT/"aurzola-core"
        identity = json.loads((core/"localisation/identity/aurzola.json").read_text())
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp)
            build=base/"build"
            bindir=build/"bin"
            bindir.mkdir(parents=True)
            for name in identity["executables"].values():
                p=bindir/name
                p.write_text('#!/bin/sh\ncase "$1" in\n--version) echo "Aurzola Core version v1.0.0-transition3-dev";;\n--help) echo "-datadir -conf";;\n*) exit 1;;\nesac\n')
                p.chmod(0o700)
            evidence=base/"evidence"
            evidence.mkdir()
            result=operator_identity(build,evidence,False)
            self.assertEqual(result["status"],"CAPTURED_REVIEW_REQUIRED")
            self.assertEqual(len(result["binaries"]),7)
            self.assertEqual(len(result["files"]),9)
            for name,digest in result["files"].items():
                self.assertEqual(file_digest(evidence/name),digest)
            headless=base/"headless"
            headless.mkdir()
            (bindir/identity["executables"]["gui"]).unlink()
            self.assertEqual(len(operator_identity(build,headless,True)["binaries"]),6)
            failed=base/"failed"
            failed.mkdir()
            (bindir/identity["executables"]["daemon"]).write_text('#!/bin/sh\necho "Aurzola Core version v1.0.0-transition2-dev"\n')
            with self.assertRaises(ValueError):
                operator_identity(build,failed,True)

    def test_resolved_module_pins(self):
        import subprocess
        def git(path,*args):
            return subprocess.check_output(["git","-C",str(path),*args],text=True,stderr=subprocess.STDOUT).strip()
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            build=root/"build"
            base=build/"_deps"
            base.mkdir(parents=True)
            expected={}
            manifest = ROOT/"aurzola-core/cmake/ProfundusModulePins.json"
            fixture_manifest = root/"aurzola-core/cmake/ProfundusModulePins.json"
            fixture_manifest.parent.mkdir(parents=True)
            fixture_manifest.write_text(manifest.read_text())
            modules=json.loads(manifest.read_text())["modules"]
            pairs=[("Xnuva-RandomX-Engine","xnuva_shared_randomx_foundation"),
                   ("Xnuva-Difficulty-Resilience","aurzola_shared_resilience")]
            pairs.extend((m["repository"],m["key"]) for m in modules)
            for name,key in pairs:
                path=base/(key+"-src")
                path.mkdir()
                git(path,"init","-q")
                (path/"fixture").write_text("original")
                git(path,"add","fixture")
                git(path,"-c","user.name=Fixture","-c","user.email=fixture@example.invalid","commit","-qm","fixture")
                expected[name]=git(path,"rev-parse","HEAD")
            expected["Xnuva-Mining-Module"]="0"*40
            expected["Localisation"]="1"*40
            cache=build/"CMakeCache.txt"
            good=f"FETCHCONTENT_BASE_DIR:PATH={base}\nAURZOLA_NATIVE_CPU_MINING:BOOL=OFF\n"
            cache.write_text(good)
            result=resolved_modules(build,expected,True,root)
            self.assertEqual(result["Xnuva-RandomX-Engine"]["revision"],expected["Xnuva-RandomX-Engine"])
            self.assertEqual(len(result),13)
            for m in modules:
                self.assertEqual(result[m["repository"]]["revision"],expected[m["repository"]])
            self.assertEqual(result["Localisation"]["status"],"NOT_ENABLED")
            self.assertEqual(result["Xnuva-Mining-Module"]["status"],"NOT_ENABLED")
            cache.write_text(good+"FETCHCONTENT_SOURCE_DIR_XNUVA_SHARED_RANDOMX_FOUNDATION:PATH=/tmp/override\n")
            with self.assertRaises(RuntimeError):
                resolved_modules(build,expected,True,root)
            cache.write_text(good+"FETCHCONTENT_SOURCE_DIR_TAOX_SHARED_RANDOMX_FOUNDATION:PATH=/tmp/override\n")
            with self.assertRaises(RuntimeError):
                resolved_modules(build,expected,True,root)
            cache.write_text(good)
            wrong=dict(expected, **{"Xnuva-RandomX-Engine":"2"*40})
            with self.assertRaises(RuntimeError):
                resolved_modules(build,wrong,True,root)
            path=base/"xnuva_shared_randomx_foundation-src"
            (path/"untracked").write_text("unexpected")
            with self.assertRaises(RuntimeError):
                verify_checkout(path,expected["Xnuva-RandomX-Engine"])

    def test_canonical_randomx_build_identity(self):
        core=ROOT/"aurzola-core/src"
        cmake=(core/"CMakeLists.txt").read_text()
        self.assertIn("FetchContent_Declare(xnuva_shared_randomx_foundation",cmake)
        self.assertIn("FetchContent_MakeAvailable(xnuva_shared_randomx_foundation)",cmake)
        self.assertNotIn("FetchContent_Declare(taox_shared_randomx_foundation",cmake)
        for canonical,legacy in (("xnuva-randomx-selftest","tao-randomx-selftest"),
                                 ("xnuva-randomx-wrong-seed-test","tao-randomx-wrong-seed-test"),
                                 ("xnuva-headerssync-regression","taox-headerssync-regression")):
            self.assertIn("OUTPUT_NAME "+canonical,cmake)
            self.assertIn("add_custom_target("+canonical+")",cmake)
            self.assertNotIn("OUTPUT_NAME "+legacy,cmake)
        for path in ("headerssync.h","headerssync.cpp","net_processing.cpp","test/pow_tests.cpp"):
            source=(core/path).read_text()
            for legacy in ("<tao/","taox::consensus::","m_taox_","taox_randomx_"):
                self.assertNotIn(legacy,source,path)

    def test_no_active_tao_compatibility(self):
        import re
        import subprocess
        prefix="aurzola-core/src/"
        tracked=subprocess.check_output(["git","-C",str(ROOT),"ls-files","-z"],text=True).split("\0")
        self.assertFalse(any(p.startswith(prefix+"tao/") for p in tracked))
        pattern=re.compile(r"(?:\btaox?\s*::|\bnamespace\s+taox?\b|[<\"]tao/|\btao_randomx\b|\btaox_shared_randomx_foundation\b|\bTAO_ENABLE_RANDOMX\b|\bFETCHCONTENT_SOURCE_DIR_TAOX_SHARED_RANDOMX_FOUNDATION\b|\b(?:tao|taox)[-_](?:randomx|headerssync)[\w-]*|\bm_taox_\w+|\btaox_randomx_\w+)")
        reject="if(DEFINED TAO_ENABLE_RANDOMX OR DEFINED FETCHCONTENT_SOURCE_DIR_TAOX_SHARED_RANDOMX_FOUNDATION)"
        hits=[]
        excluded=("secp256k1/","leveldb/","minisketch/","univalue/","ipc/libmultiprocess/","crc32c/")
        for name in tracked:
            if not name.startswith(prefix) or name[len(prefix):].startswith(excluded):
                continue
            p=ROOT/name
            if p.suffix not in (".cpp",".h",".hpp",".c",".cmake",".in") and p.name!="CMakeLists.txt":
                continue
            for n,line in enumerate(p.read_text(encoding="utf-8").splitlines(),1):
                if name==prefix+"CMakeLists.txt" and line.strip()==reject:
                    continue
                if pattern.search(line):
                    hits.append(f"{name}:{n}: {line.strip()}")
        self.assertEqual(hits,[],"\n".join(hits))

    def test_explicit_native_campaign(self):
        from types import SimpleNamespace
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            evidence = root / "evidence"
            evidence.mkdir()
            calls = []
            def fake(command, **kw):
                phase = kw["env"].get("PROFUNDUS_BACKUP_PHASE")
                calls.append((Path(command[0]).name, phase))
                if phase == "write":
                    backup = Path(kw["env"]["PROFUNDUS_BACKUP_ROOT"]) / "fixture-backup"
                    backup.mkdir()
                    for name in ("owner.sqlite", "sidecar.sqlite"):
                        (backup / name).write_bytes(b"fixture")
                    (backup / "commitment.bin").write_bytes(b"x" * 32)
                    kw["stdout"].write(b"F4E3 writer: encrypted backup pair and public commitment created\n")
                elif phase == "read":
                    kw["stdout"].write(b"F4E3 reader: independent process restored keys and mined protected spend\n")
                return SimpleNamespace(returncode=0)
            with patch("run_batch.subprocess.run", side_effect=fake):
                result = explicit_native_campaign(root / "build", evidence,
                    {"PROFUNDUS_BACKUP_PHASE": "untrusted", "PROFUNDUS_BACKUP_ROOT": "/untrusted"})
            self.assertTrue(result["complete"])
            self.assertEqual([phase for _, phase in calls], [None, None, None, "write", "read"])
            self.assertFalse(list(evidence.glob("disposable-wallet-*")))
            bad = root / "bad"
            bad.mkdir()
            with patch("run_batch.subprocess.run", return_value=SimpleNamespace(returncode=0)):
                result = explicit_native_campaign(root / "build", bad, {})
            self.assertFalse(result["complete"])
            self.assertEqual(result["cases"]["cross-process-reader"]["status"], "BLOCKED")

    def test_streaming_digest(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"log"
            data=b"a"*(1024*1024)+b"end"
            path.write_bytes(data)
            self.assertEqual(file_digest(path),hashlib.sha256(data).hexdigest())

if __name__=="__main__":
    unittest.main()
