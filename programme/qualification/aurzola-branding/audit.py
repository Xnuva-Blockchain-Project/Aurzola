#!/usr/bin/env python3
"""Read-only pinned Aurzola branding inventory; matches require classification."""
import argparse
import collections
import json
import pathlib
import re
import subprocess

FOREIGN = (r"denzuve|dzuv|duprezo|sestovi|sezq|asveru|asvr|numoneta|numt|"
           r"uminta|umta|taocoin|taox|toax|hopium|amltoken|frankenstein|"
           r"(^|[^[:alnum:]_])tao([^[:alnum:]_]|$)|tao_")
INHERITED = r"bitcoin|litecoin|europa|europazeus|(^|[^[:alnum:]_])(btc|ltc|era)([^[:alnum:]_]|$)"
SCOPES = {"foreign": FOREIGN, "inherited_or_historical": INHERITED}
PY_PATTERNS = {k: re.compile(v.replace("[:alnum:]", "A-Za-z0-9"), re.I)
               for k, v in SCOPES.items()}

def git(root, *args, allow_no_match=False):
    p = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
    if p.returncode and not (allow_no_match and p.returncode == 1):
        raise RuntimeError(p.stderr.decode("utf-8", "replace"))
    return p.stdout

def category(path):
    if "/qt/locale/" in path or path.endswith(".ts"):
        return "translation"
    if any(s in path for s in ("/test/", "/tests/", "/test_framework/")):
        return "test"
    if path.endswith((".md", ".txt", ".rst")):
        return "documentation"
    return "source/resource"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=pathlib.Path, required=True)
    parser.add_argument("--output", type=pathlib.Path, required=True)
    parser.add_argument("--ref", default="HEAD")
    args = parser.parse_args()
    root, output = args.root.resolve(), args.output.resolve()
    if output == root or root in output.parents:
        parser.error("write evidence outside source checkout")
    commit = git(root, "rev-parse", "--verify", args.ref + "^{commit}").decode().strip()
    paths = [p.decode("utf-8", "surrogateescape") for p in
             git(root, "ls-tree", "-r", "--name-only", "-z", commit,
                 "--", "aurzola-core").split(b"\0") if p]
    if not paths:
        raise RuntimeError("no tracked aurzola-core paths")
    report = {"schema": 1, "commit": commit, "tracked_paths": len(paths),
              "scope": "tracked active aurzola-core; historical archives and external modules excluded",
              "note": "Matches are candidates, not automatic defects. Preserve Europa history, attribution and legitimate fixtures.",
              "groups": {}}
    for label, pattern in SCOPES.items():
        hits = collections.defaultdict(list)
        raw = git(root, "grep", "-n", "-I", "-i", "-E", pattern, commit,
                  "--", "aurzola-core", allow_no_match=True)
        for row in raw.decode("utf-8", "replace").splitlines():
            prefix, path, line, content = row.split(":", 3)
            hits[path].append({"line": int(line), "text": content})
        names = {p for p in paths if PY_PATTERNS[label].search(p)}
        files = [{"path": p, "category": category(p), "filename_match": p in names,
                  "matches": hits[p]} for p in sorted(names | hits.keys())]
        report["groups"][label] = {"matching_files": len(files),
            "matching_lines": sum(len(f["matches"]) for f in files),
            "filename_matches": len(names), "files": files}
        print(label, "files:", len(files), "lines:",
              report["groups"][label]["matching_lines"], "paths:", len(names))
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print("SOURCE CHECKPOINT:", commit)
    print("EVIDENCE:", output)

if __name__ == "__main__":
    main()
