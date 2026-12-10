#!/usr/bin/env python3
"""Launcher parity check (W46).

The four launcher bodies must expose a coherent, working set of app links.
The Grid · Field · Ring · Graph selector was removed on 2026-12-08, so this
check now covers links and body coverage only. The bodies are deliberately
different (the catalogue, the Puzzy field, the Trusty ring and the graph).

Usage: python3 tools/dev/checks/check-launcher-parity.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
APP = ROOT / "apps"

PAGES = [
    ("grid", APP / "index.html", None, 0),
    ("field", APP / "language" / "puzzy" / "index.html", None, 15),
    ("ring", APP / "psychosocial" / "trusty" / "index.html", None, 8),
    ("graph", APP / "apps-graph.html", None, 30),
]

HREF = re.compile(r'href="([^"#?]+\.html)(?:[#?][^"]*)?"')


def links(page: Path) -> list[str]:
    text = page.read_text(encoding="utf-8", errors="ignore")
    out = []
    for raw in HREF.findall(text):
        if raw.startswith(("http:", "https:", "mailto:", "data:")):
            continue
        target = (page.parent / raw).resolve()
        out.append(str(target))
    return out


def main() -> int:
    errors: list[str] = []
    for name, page, scope, minimum in PAGES:
        if not page.exists():
            errors.append(f"{name}: missing {page.relative_to(ROOT)}")
            continue
        found = links(page)
        uniq = sorted(set(found))
        for target in uniq:
            p = Path(target)
            if not p.exists():
                errors.append(f"{name}: broken link {p.relative_to(ROOT) if p.is_relative_to(ROOT) else p}")
        if minimum and len(uniq) < minimum:
            errors.append(f"{name}: only {len(uniq)} unique app links (expected ≥ {minimum})")
        print(f"{name:5} {len(found):3} links · {len(uniq):3} unique")

    if errors:
        print("FAIL: launcher parity", file=sys.stderr)
        for e in errors:
            print("  - " + e, file=sys.stderr)
        return 1
    print("OK: launcher parity — links resolve, bodies keep their expected coverage")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
