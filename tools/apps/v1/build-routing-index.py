#!/usr/bin/env python3
"""Build a flat, colour-free index of routing fields for consumers.

The authored source stays tools/apps/routing.json. This read model makes it easy to
combine fields across apps without walking every tree:

  tools/apps/routing-index.json        (source tree)
  tools/routing-index.json             (flattened localhost distro)

It intentionally carries no colours (pending). Use it for lookups, cross links,
field pickers and future database import. The script detects either layout.

Usage:
  python3 tools/apps/v1/build-routing-index.py            # write the index
  python3 tools/apps/v1/build-routing-index.py --check    # exit 1 if stale
"""
from __future__ import annotations

import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from routing_paths import find_root, routing_path

ROOT = find_root(Path(__file__))
# Canonical source is tools/apps/routing.json; the flattened distro keeps it at
# tools/routing.json. No path is rewritten when the zip is built.
ROUTING = routing_path(Path(__file__))
INDEX = ROUTING.with_name("routing-index.json")


def index_targets() -> list[Path]:
    """Expected index copies in this layout (one in the repo, two in the distro).

    The canonical INDEX is always written; the other copies are targeted only
    when they already exist (e.g. in the flattened zip distro).
    """
    out: list[Path] = []
    for p in (INDEX, ROOT / "tools" / "routing-index.json",
              ROOT / "tools" / "apps" / "routing-index.json"):
        if (p == INDEX or p.is_file()) and p not in out:
            out.append(p)
    return out


def flatten(app, nodes, parent=""):
    out = []
    for f in nodes or []:
        if not isinstance(f, dict) or not f.get("id"):
            continue
        fid = str(f["id"])
        path = fid if not parent or fid.startswith(parent + ".") else parent + "." + fid
        item = {
            "app": app.get("id"),
            "appName": app.get("name"),
            "category": app.get("category"),
            "path": path,
            "id": fid,
            "label": f.get("label", ""),
            "type": f.get("type", ""),
            "parent": parent or None,
        }
        if f.get("options"):
            item["options"] = f["options"]
        out.append(item)
        if f.get("type") == "group":
            out += flatten(app, f.get("fields", []), path)
        if f.get("type") == "repeat":
            out += flatten(app, (f.get("item") or {}).get("fields", []), path)
    return out


def build():
    raw = ROUTING.read_bytes()
    data = json.loads(raw)
    fields = []
    for app in data.get("apps", []):
        fields += flatten(app, app.get("fields", []))
    fields.sort(key=lambda x: (x["app"] or "", x["path"] or ""))
    return {
        "schema": "flove-routing-index/1",
        "source": "tools/apps/routing.json",
        "sourceVersion": data.get("version"),
        "sourceHash": hashlib.sha256(raw).hexdigest(),
        "generatedAt": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "colors": "pending",
        "count": len(fields),
        "fields": fields,
    }


def main() -> int:
    index = build()
    text = json.dumps(index, ensure_ascii=False, indent=2, sort_keys=False) + "\n"
    targets = index_targets()
    names = ", ".join(str(p.relative_to(ROOT)) for p in targets)
    if "--check" in sys.argv:
        for p in targets:
            if not p.is_file():
                print(f"{p.relative_to(ROOT)} is missing — run tools/apps/v1/build-routing-index.py", file=sys.stderr)
                return 1
            # generatedAt is not part of freshness; compare the substantive payload.
            try:
                a = json.loads(p.read_text(encoding="utf-8"))
                b = json.loads(text)
                a.pop("generatedAt", None)
                b.pop("generatedAt", None)
                if a != b:
                    print(f"{p.relative_to(ROOT)} is stale — run tools/apps/v1/build-routing-index.py",
                          file=sys.stderr)
                    return 1
            except Exception:
                print(f"{p.relative_to(ROOT)} is invalid — run tools/apps/v1/build-routing-index.py",
                      file=sys.stderr)
                return 1
        print(f"ok: {names} matches {index['count']} fields")
        return 0
    for p in targets:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    print(f"wrote {names} ({index['count']} fields)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
