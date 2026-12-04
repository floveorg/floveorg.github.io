#!/usr/bin/env python3
"""Resolve old register paths to the new wiki pages.

Reads `development/wiki/register-path-inventory.json` (the phase-0/current
inventory) and rewrites the register fields it covers. Owners are already
migrated; this tool handles sources, standards URLs, gaps, notes, tickets, docs
and the moves inbox.

Usage:
  python3 tools/dev/checks/page-resolve.py --plan
  python3 tools/dev/checks/page-resolve.py --write
  python3 tools/dev/checks/page-resolve.py --check
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REGISTER = ROOT / "development/tasks/milestones.json"
INV = ROOT / "development/register-path-inventory.json"

FIELDS = {"owner", "source", "notes", "standards", "docs", "gaps", "moves_inbox"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    if not (args.plan or args.write or args.check):
        ap.error("choose --plan, --write or --check")

    inv = json.loads(INV.read_text())
    items = inv["items"]

    by_old: dict[str, Counter] = defaultdict(Counter)
    for item in items:
        if item["action"] == "keep" or not item["target"]:
            continue
        old = item["old"]
        by_old[old][item["target"]] += 1

    mapping: dict[str, str] = {}
    ambiguous = []
    for old, counter in by_old.items():
        target, n = counter.most_common(1)[0]
        mapping[old] = target
        if len(counter) > 1:
            ambiguous.append({"old": old, "chosen": target, "alternatives": dict(counter)})

    olds = sorted(mapping, key=len, reverse=True)
    changes = 0
    by_kind = Counter()
    # --check must not depend on the inventory's action filter: with all items
    # marked "keep" the mapping is empty and a mapping-only gate is vacuous.
    # Use the canonical archived-path list, plus any real inventory moves.
    spec = importlib.util.spec_from_file_location(
        "check_archived_paths", Path(__file__).with_name("check-archived-paths.py"))
    archived_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(archived_mod)
    ARCHIVED_PATHS = archived_mod.ARCHIVED_PATHS

    targets = sorted(set(ARCHIVED_PATHS) | set(mapping), key=len, reverse=True)

    def rewrite(text: str) -> tuple[str, int]:
        count = 0
        for old in olds:
            if old and old in text:
                count += text.count(old)
                text = text.replace(old, mapping[old])
        return text, count

    def transform(text: str, key: str, residual: list | None) -> tuple[str, int]:
        """Rewrite in write mode; in check mode collect residual paths only."""
        if residual is not None:
            for old in targets:
                if old and old in text:
                    residual.append((key, old))
            return text, 0
        return rewrite(text)

    data = json.loads(REGISTER.read_text(encoding="utf-8"))

    def walk(node, field=None, residual=None):
        """One traversal for both modes: FIELDS leaves, containers, skip provenance."""
        nonlocal changes
        if isinstance(node, dict):
            for k, v in list(node.items()):
                if k in ("owner_origin", "origin", "provenance"):
                    continue
                key = k if k in FIELDS else field
                if isinstance(v, str):
                    if key:
                        new, n = transform(v, key, residual)
                        if n:
                            node[k] = new
                            changes += n
                            by_kind[key] += n
                elif isinstance(v, (dict, list)):
                    walk(v, key, residual)
        elif isinstance(node, list):
            for i, v in enumerate(node):
                if isinstance(v, str):
                    if field:
                        new, n = transform(v, field, residual)
                        if n:
                            node[i] = new
                            changes += n
                            by_kind[field] += n
                elif isinstance(v, (dict, list)):
                    walk(v, field, residual)

    if args.check:
        if not targets:
            print("FAIL: no archived paths defined for --check", file=sys.stderr)
            return 1
        residual: list[tuple[str, str]] = []
        walk(data, residual=residual)
        moving = sum(1 for item in items if item["action"] != "keep")
        print(f"inventory: {inv['counts']['occurrences']} occurrences, {moving} moving, "
              f"{len(targets)} archived paths checked")
        if residual:
            print("FAIL: %d old path(s) still in register (canonical archived-path gate)"
                  % len(residual))
            for field, old in residual[:10]:
                print("  %s: %s" % (field, old))
            return 1
        print("OK: no archived-away or moving paths remain in the register")
        return 0

    walk(data)
    report = {
        "schema": "flove-register-path-migration/1",
        "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "inventory": str(INV.relative_to(ROOT)),
        "changes": changes,
        "by_field": dict(sorted(by_kind.items())),
        "ambiguous": ambiguous[:50],
        "ambiguous_count": len(ambiguous),
    }

    if args.plan:
        print(json.dumps({"changes": changes, "by_field": dict(by_kind), "ambiguous": len(ambiguous)}, indent=2))
        for a in ambiguous[:10]:
            print("ambiguous:", a["old"], "->", a["chosen"], "| alternatives", len(a["alternatives"]))
        return 0

    REGISTER.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote {REGISTER.relative_to(ROOT)}; {changes} replacements")
    print(json.dumps(report["by_field"], indent=2))
    if ambiguous:
        print(f"warning: {len(ambiguous)} ambiguous old paths used the majority target")
    return 0


if __name__ == "__main__":
    sys.exit(main())
