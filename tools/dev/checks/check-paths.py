#!/usr/bin/env python3
"""Guard against hardcoded migration prefixes in live scripts.

The S0-S1 baseline and its map lookup were archived with migration/ on
2026-11-25; the gate is strict-only. --strict stays as an alias.

  python3 tools/dev/checks/check-paths.py
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SKIP_DIRS = {"__pycache__", ".git"}
STRICT_SKIP = {"_archive", "archive", "blog", "addons", "vendor"}
# Files that carry archived-away paths by design: historical mappings, the
# archive legacy root, and the 404 compatibility prefix.
STRICT_ALLOW = {
    "tools/dev/checks/page-inventory.py",
    "tools/dev/checks/check-archived-paths.py",
    "tools/dev/checks/page-resolve.py",
    "tools/dev/checks/check-archive.py",
    "tools/dev/checks/check-doc-paths.py",
    "tools/dev/checks/check-paths.py",
    "tools/dev/checks/check-urls.py",
    "tools/apps/v1/build-aliases.mjs",
}
SUFFIXES = {".py", ".sh", ".mjs"}


def walk(base: Path, strict: bool):
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = [d for d in dirnames
                       if d not in SKIP_DIRS and not (strict and d in STRICT_SKIP)]
        for name in filenames:
            path = Path(dirpath) / name
            if path.suffix in SUFFIXES:
                yield path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()
    prefixes = ["development/wiki/", "dev/wiki/", "dev/work/", "work/common.json"]
    hits = []
    total = 0
    for base in (ROOT / "tools", ROOT / "development"):
        for path in walk(base, True):
            rel = path.relative_to(ROOT).as_posix()
            if rel == "tools/dev/paths.py" or rel in STRICT_ALLOW:
                continue
            text = path.read_text(errors="ignore")
            n = sum(text.count(p) for p in prefixes)
            if not n:
                continue
            total += n
            if n:
                hits.append((rel, n, 0))
    if hits:
        print(f"FAIL: {len(hits)} file(s) with hardcoded migration prefixes")
        for rel, n, allowed in hits[:30]:
            print(f"  {rel}: {n} > {allowed}")
        return 1
    print("OK: 0 hardcoded migration prefixes in live scripts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
