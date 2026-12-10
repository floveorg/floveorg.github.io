#!/usr/bin/env python3
"""Check the flove-app-metadata/1 header in every apps/**/*.html file.

Owner: development/standards/frontend/apps/apps.md#app-file-metadata
The Types table in development/index.html is the read-only projection of
tools/apps/routing.json; this checker compares the header with that table.

Checks:
  - every apps/**/*.html starts with the header
  - schema is flove-app-metadata/1
  - type is one of the canonical types and matches the Types table
  - standard points at apps.md#app-types
  - registry points at tools/apps/routing.json
  - manifest is flove-fields/1 when the page has a manifest, otherwise N/A

Usage:
  python3 tools/dev/checks/check-app-metadata.py --check
  python3 tools/dev/checks/check-app-metadata.py --json
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
INDEX = ROOT / "development" / "index.html"
APPS = ROOT / "apps"
STANDARD = "development/standards/frontend/apps/apps.md#app-types"
REGISTRY = "tools/apps/routing.json"
TYPES = {"standard", "demo", "launcher", "page", "skill", "project", "backend"}
HEADER_RE = re.compile(r"<!-- flove-app-metadata\n(.*?)\n-->", re.S)


def types_table() -> dict[str, str]:
    """path -> type from development/index.html → Apps → Types."""
    out: dict[str, str] = {}
    if not INDEX.exists():
        return out
    text = INDEX.read_text(encoding="utf-8", errors="ignore")
    for typ, _cat, body in re.findall(
        r'<tr data-type="([^"]+)" data-cat="([^"]*)">(.*?)</tr>', text, re.S
    ):
        m = re.search(r'<td class="apath"><code>([^<]+)</code>', body)
        if m:
            out[m.group(1)] = typ
    return out


def expected_type(path: str, types: dict[str, str]) -> str:
    if path in types:
        return types[path]
    name = Path(path).name
    if name == "index.html":
        return "launcher"
    if name in {"apps-full.html", "apps-graph.html"}:
        return "page"
    return "standard"


def has_manifest(text: str) -> bool:
    return (
        'id="flove-fields"' in text
        or '"schema": "flove-fields/1"' in text
        or "'schema': 'flove-fields/1'" in text
    )


def parse_header(text: str) -> dict[str, str] | None:
    m = HEADER_RE.search(text)
    if not m:
        return None
    out: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            out[key.strip()] = value.strip()
    return out


def main() -> int:
    want_json = "--json" in sys.argv
    types = types_table()
    errors: list[dict[str, str]] = []
    checked = 0
    for path in sorted(APPS.rglob("*.html")):
        rel = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding="utf-8", errors="ignore")
        header = parse_header(text)
        checked += 1
        if header is None:
            errors.append({"path": rel, "error": "missing flove-app-metadata header"})
            continue
        if header.get("schema") != "flove-app-metadata/1":
            errors.append({"path": rel, "error": "schema must be flove-app-metadata/1"})
        typ = header.get("type")
        if typ not in TYPES:
            errors.append({"path": rel, "error": f"type {typ!r} is not canonical"})
        else:
            expected = expected_type(rel, types)
            if typ != expected:
                errors.append({
                    "path": rel,
                    "error": f"type {typ!r} != Types table {expected!r}",
                })
        if header.get("standard") != STANDARD:
            errors.append({"path": rel, "error": f"standard must be {STANDARD}"})
        if header.get("registry") != REGISTRY:
            errors.append({"path": rel, "error": f"registry must be {REGISTRY}"})
        expected_manifest = "flove-fields/1" if has_manifest(text) else "N/A"
        if header.get("manifest") != expected_manifest:
            errors.append({
                "path": rel,
                "error": f"manifest {header.get('manifest')!r} != {expected_manifest!r}",
            })

    if want_json:
        print(json.dumps({"checked": checked, "errors": errors}, indent=2))
    else:
        for e in errors:
            print(f"FAIL: {e['path']}: {e['error']}")
        if errors:
            print(f"FAIL: {len(errors)} metadata issue(s) in {checked} app file(s)")
        else:
            print(f"OK: {checked} app metadata header(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
