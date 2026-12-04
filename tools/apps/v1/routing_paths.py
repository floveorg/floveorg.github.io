#!/usr/bin/env python3
"""Shared routing.json path resolution for the v1 distro builders and gates.

Both layouts are supported: the repo keeps the authored registry at
``tools/apps/routing.json``; the flattened localhost zip keeps a copy at
``tools/routing.json``. Consumers must not hardcode either path.
"""
from __future__ import annotations

from pathlib import Path


def find_root(start: Path) -> Path:
    """Repo root in both layouts: tools/apps/v1 (source) and tools/v1 (zip)."""
    for d in (start.resolve(), *start.resolve().parents):
        if (d / "index.html").is_file() and (d / "tools").is_dir():
            return d
    raise SystemExit("cannot find the flove root from " + str(start))


def routing_path(start: Path) -> Path:
    """The canonical routing.json for the layout ``start`` lives in."""
    root = find_root(start)
    canon = root / "tools" / "apps" / "routing.json"
    flat = root / "tools" / "routing.json"
    return canon if canon.is_file() else flat


def routing_targets(start: Path) -> list[Path]:
    """Every routing copy that must stay in sync in the current layout."""
    root = find_root(start)
    primary = routing_path(start)
    out: list[Path] = []
    for path in (primary, root / "tools" / "apps" / "routing.json",
                 root / "tools" / "routing.json", root / "routing.json"):
        if path.is_file() and path not in out:
            out.append(path)
    return out
