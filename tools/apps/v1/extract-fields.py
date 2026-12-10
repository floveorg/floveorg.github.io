#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extract embedded app field manifests into tools/apps/routing.json.

Every self-contained app can declare its full field tree in an inert JSON
script:

    <script type="application/json" id="flove-fields">
    {"schema":"flove-fields/1","app":"goddy","status":"complete","fields":[...]}
    </script>

The manifest is part of the app (no external file, no runtime dependency).
This extractor scans apps/**/*.html, validates each manifest, and copies its
fields / status / fieldCount into the matching routing.json app.

Usage:
  python3 tools/apps/v1/extract-fields.py            # report only
  python3 tools/apps/v1/extract-fields.py --apply    # write routing.json
  python3 tools/apps/v1/extract-fields.py --check    # exit 1 if routing is stale

In the flattened localhost distro the same script lives at tools/v1/ and keeps
tools/routing.json, tools/apps/routing.json and the root copy in sync.
"""
from __future__ import annotations

import json
import os
import re
import stat
import sys
import tempfile
from pathlib import Path

from fields_manifest import find_manifest
from routing_paths import find_root, routing_path
from routing_paths import routing_targets as _routing_targets


ROOT = str(find_root(Path(__file__)))
# The authored registry is tools/apps/routing.json; routing_path() also finds
# the flattened copy in the localhost zip.
ROUTING = str(routing_path(Path(__file__)))


def routing_targets() -> list[str]:
    """Every routing copy that must stay in sync in the current layout."""
    return [str(p) for p in _routing_targets(Path(__file__))]


APP_ROOTS = [os.path.join(ROOT, "apps"), os.path.join(ROOT, "central", "apps"),
              os.path.join(ROOT, "decentral"), os.path.join(ROOT, "development", "standards", "skills")]

TYPES = {"text", "text[]", "number", "file", "date", "time", "boolean", "pick", "multi", "unknown", "group", "repeat"}


def field_count(nodes: list) -> int:
    n = 0
    for f in nodes:
        t = f.get("type")
        if t == "repeat":
            mult = f.get("max") or f.get("min") or 1
            n += mult * field_count(f.get("item", {}).get("fields", []))
        elif t == "group":
            n += field_count(f.get("fields", []))
        else:
            n += 1
    return n


def validate_puzzy(pz, where: str) -> None:
    """Validate the optional `puzzy` annotability block (standards/puzzy.md §8.13.1).

    Absent means not annotable. The block is copied verbatim into routing.json so
    downstream consumers (questy, appy) can read it; this gate keeps typos from
    becoming silent drift.
    """
    if pz is None:
        return
    if not isinstance(pz, dict):
        raise ValueError(f"{where}.puzzy: must be an object")
    for key in ("annotate", "free", "auto"):
        if key in pz and not isinstance(pz[key], bool):
            raise ValueError(f"{where}.puzzy.{key}: must be a boolean")
    if pz.get("auto"):
        raise ValueError(f"{where}.puzzy.auto: reserved — must be false in flove-puzzy/1")
    if "free" in pz and "annotate" not in pz:
        raise ValueError(f"{where}.puzzy: `free` is only meaningful with `annotate`")
    kinds = pz.get("kinds")
    if kinds is not None:
        if not isinstance(kinds, list) or not all(isinstance(k, str) for k in kinds):
            raise ValueError(f"{where}.puzzy.kinds: must be an array of strings")
        allowed = {"word", "concept", "act", "person", "app", "place", "frame"}
        bad = sorted(set(kinds) - allowed)
        if bad:
            raise ValueError(f"{where}.puzzy.kinds: unknown {bad}")


def validate(nodes: list, where: str) -> None:
    if not isinstance(nodes, list):
        raise ValueError(f"{where}: fields must be an array")
    if not nodes:
        return
    seen = set()
    for f in nodes:
        if not isinstance(f, dict):
            raise ValueError(f"{where}: field is not an object")
        fid, label, typ = f.get("id"), f.get("label"), f.get("type")
        if not fid or not label:
            raise ValueError(f"{where}: field missing id/label: {f!r}")
        if fid in seen:
            raise ValueError(f"{where}: duplicate field id {fid!r}")
        seen.add(fid)
        if typ not in TYPES:
            raise ValueError(f"{where}.{fid}: unknown type {typ!r}")
        validate_puzzy(f.get("puzzy"), f"{where}.{fid}")
        if typ in ("pick", "multi"):
            opts = f.get("options")
            if not isinstance(opts, list) or not opts:
                raise ValueError(f"{where}.{fid}: {typ} needs options")
        if typ == "group":
            validate(f.get("fields", []), f"{where}.{fid}")
        if typ == "repeat":
            item = f.get("item")
            if not isinstance(item, dict):
                raise ValueError(f"{where}.{fid}: repeat needs item")
            for key in ("min", "max"):
                if key in f:
                    value = f[key]
                    if (isinstance(value, bool) or not isinstance(value, int)
                            or value < 0):
                        raise ValueError(f"{where}.{fid}: {key} must be a non-negative integer")
            validate(item.get("fields", []), f"{where}.{fid}.item")


def app_dirs(routing: dict) -> list[str]:
    """Directories that hold a routed app — a manifest can live outside the main roots
    (repo-root stubs, `projects/…`, a skill folder)."""
    dirs = set(APP_ROOTS)
    for app in routing.get("apps", []):
        url = app.get("url") or ""
        if url and os.path.exists(os.path.join(ROOT, url)):
            dirs.add(os.path.join(ROOT, os.path.dirname(url)))
    # drop any root nested inside another, or its files would be scanned twice
    kept = []
    for d in sorted(dirs):
        if not any(d == k or d.startswith(k + os.sep) for k in kept):
            kept.append(d)
    return kept


def manifests(routing: dict | None = None) -> list[tuple[str, dict]]:
    found = []
    for root in app_dirs(routing or {}):
      for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in {"node_modules", ".git"}]
        for name in filenames:
            if not name.endswith(".html"):
                continue
            path = os.path.join(dirpath, name)
            try:
                text = open(path, encoding="utf-8").read()
            except UnicodeDecodeError:
                continue
            raw = find_manifest(text)
            if raw is None:
                continue
            rel = os.path.relpath(path, ROOT)
            try:
                data = json.loads(raw)
            except Exception as exc:  # noqa: BLE001
                raise ValueError(f"{rel}: invalid manifest JSON: {exc}") from exc
            if data.get("schema") != "flove-fields/1":
                raise ValueError(f"{rel}: schema must be flove-fields/1")
            if not data.get("app"):
                raise ValueError(f"{rel}: manifest missing app id")
            validate(data.get("fields", []), rel)
            found.append((rel, data))
    return found


def apply_manifest(routing: dict, rel: str, data: dict) -> None:
    app_id = data["app"]
    app = next((a for a in routing.get("apps", []) if a.get("id") == app_id), None)
    if not app:
        raise ValueError(f"{rel}: app {app_id!r} is not in routing.json")
    app["fields"] = data["fields"]
    app["fieldCount"] = field_count(data["fields"])
    app["status"] = data.get("status", "complete")
    app["fieldsSource"] = rel
    if data.get("displayOnly"):
        app["displayOnly"] = True
    else:
        app.pop("displayOnly", None)


def write_atomic(path: str, text: str) -> None:
    """Replace path with text via a temp file in the same directory."""
    fd, tmp = tempfile.mkstemp(prefix=".extract-fields-", suffix=".tmp",
                               dir=os.path.dirname(os.path.abspath(path)), text=True)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        if os.path.exists(path):
            os.chmod(tmp, stat.S_IMODE(os.stat(path).st_mode))
        else:
            os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def main() -> int:
    with open(ROUTING, encoding="utf-8") as f:
        routing = json.load(f)
    found = manifests(routing)
    routed = {a["id"]: a for a in routing.get("apps", [])}
    by_app = {}
    for rel, data in found:
        if data["app"] in by_app:
            # Two files declare the same app (e.g. an app moved and the old copy kept
            # its manifest). The one routing points at wins; the other is left alone.
            keep = by_app[data["app"]]
            url = (routed.get(data["app"]) or {}).get("url") or ""
            if rel == url and keep != url:
                print(f"  note  {data['app']}: using {rel} (routing URL); {keep} is stale")
                by_app[data["app"]] = rel
                apply_manifest(routing, rel, data)
            else:
                print(f"  note  {data['app']}: ignoring stale manifest in {rel}")
            continue
        by_app[data["app"]] = rel
        apply_manifest(routing, rel, data)

    routed = {a["id"]: a for a in routing.get("apps", [])}
    missing = sorted(set(routed) - set(by_app))
    unknown = sorted(set(by_app) - set(routed))
    for app_id in missing:
        print(f"  warn  {app_id}: no flove-fields manifest ({routed[app_id].get('url')})")
    for app_id in unknown:
        print(f"  warn  {app_id}: manifest has no routing entry")

    text = json.dumps(routing, ensure_ascii=False, indent=2) + "\n"
    targets = routing_targets()
    names = ", ".join(os.path.relpath(p, ROOT) for p in targets)
    if "--apply" in sys.argv:
        for p in targets:
            write_atomic(p, text)
        print(f"wrote {names} ({len(found)} manifests)")
        return 0
    if "--check" in sys.argv:
        for p in targets:
            with open(p, encoding="utf-8") as f:
                current = f.read()
            if current != text:
                print(f"{os.path.relpath(p, ROOT)} is stale — run tools/apps/v1/extract-fields.py --apply",
                      file=sys.stderr)
                return 1
        print(f"ok: {len(found)} manifests match {names}")
        return 0

    print(f"{len(found)} manifests found; run --apply to write {names}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
