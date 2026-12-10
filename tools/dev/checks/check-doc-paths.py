#!/usr/bin/env python3
"""Guard archived-away paths in the live Markdown docs.

check-paths.py scans scripts; this covers the prose that used to drift unseen.

Usage: python3 tools/dev/checks/check-doc-paths.py
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DOCS = [
    "tools/README.md",
    "development/AGENTS.md",
    "development/INDEX.md",
    "README.md",
    "contract.md",
    "development/tasks/pendings.md",
]
ARCHIVED_PATHS = [
    "dev/wiki/",
    "dev/work/",
    "work/common.json",
    "development/wiki/work/milestones.json",
    "development/standards/README.md",
    "development/standards/contract.md",
]


def main() -> int:
    errors = []
    for rel in DOCS:
        text = (ROOT / rel).read_text(encoding="utf-8", errors="ignore")
        for path in ARCHIVED_PATHS:
            if path in text:
                errors.append(f"{rel}: archived-away path {path}")
    if errors:
        print(f"FAIL: {len(errors)} archived-away path(s) in live docs")
        for error in errors:
            print("  " + error)
        return 1
    print(f"OK: {len(DOCS)} live docs, 0 archived-away paths")
    return 0


if __name__ == "__main__":
    sys.exit(main())
