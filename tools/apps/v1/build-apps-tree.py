#!/usr/bin/env python3
"""Build the app tree used by apps/apps-tree.html.

The tree is grouped by the standard flove fields (metaphysics, science,
biology, language, psychosocial), never by the older editorial categories
(mating / inside / ling / social / economy). Those older categories survive
only as the entrance vocabulary of apps/apps-full.html.

Field resolution:
1. the app URL prefix (apps/<field>/ or docs/<field>/), then
2. the routing category as a fallback (ling -> language, the rest -> psychosocial).

Usage:
    python3 tools/apps/v1/build-apps-tree.py            # rewrite the page data
    python3 tools/apps/v1/build-apps-tree.py --check    # verify it is current
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ROUTING = ROOT / "tools" / "apps" / "routing.json"
PALETTE = ROOT / "tools" / "apps" / "field-palette.json"
PAGE = ROOT / "apps" / "apps-tree.html"

PALETTE_DATA = json.loads(PALETTE.read_text(encoding="utf-8"))
FIELDS = [(f["id"], f["name"]) for f in PALETTE_DATA["fields"]]
FIELD_NAMES = dict(FIELDS)
FIELD_CSS = {f["id"]: f"var({f['cssVar']})" for f in PALETTE_DATA["fields"]}

URL_PREFIX = {
    "apps/metaphysics/": "metaphysics",
    "docs/metaphysics/": "metaphysics",
    "apps/science/": "science",
    "docs/science/": "science",
    "apps/biology/": "biology",
    "docs/biology/": "biology",
    "apps/language/": "language",
    "docs/linguistics/": "language",
    "apps/psychosocial/": "psychosocial",
    "docs/psychosocial/": "psychosocial",
    "apps/language/sys/": "psychosocial",
}
CATEGORY_FALLBACK = {
    key: value["mapsTo"]
    for key, value in PALETTE_DATA["legacyCategories"].items()
}

# Demos, skills and addons are catalogue entries, not apps: keep them out of
# the app tree. They still live in apps/apps-full.html and the catalogue data.
CATALOGUE_ONLY = {
    "vizy", "vizy2", "minioffer", "rewardy", "questy", "profily",
}


def field_for(app: dict) -> str:
    url = app.get("url", "")
    for prefix, field in URL_PREFIX.items():
        if url.startswith(prefix):
            return field
    return CATEGORY_FALLBACK.get(app.get("category", ""), "psychosocial")


def group_for(app: dict) -> str:
    path = app.get("url", "").split("#", 1)[0].split("?", 1)[0]
    parts = [p for p in path.split("/") if p]
    if parts and "." in parts[-1]:
        parts = parts[:-1]

    if parts[:1] == ["apps"]:
        parts = parts[1:]
        if parts[:1] == ["sys"]:
            return "sys"
        if parts[:1] in (["metaphysics"], ["science"], ["biology"], ["language"], ["psychosocial"]):
            parts = parts[1:]
    elif parts[:1] == ["docs"]:
        parts = parts[1:]
        if parts[:1] in (["metaphysics"], ["science"], ["biology"], ["linguistics"], ["psychosocial"]):
            parts = parts[1:]
    elif parts[:1] == ["development"]:
        if parts[1:3] == ["addons", "demos"]:
            return "demos"
        if parts[1:2] == ["addons"]:
            return "addons"
        if parts[1:2] == ["standards"]:
            return "standards"
        parts = parts[1:]
    elif parts[:1] == ["projects"]:
        parts = parts[1:]

    return parts[0] if parts else ""


def build() -> list[dict]:
    routing = json.loads(ROUTING.read_text(encoding="utf-8"))
    groups: dict[str, dict[str, list[dict]]] = {key: {} for key, _ in FIELDS}
    for app in routing["apps"]:
        if app.get("id") in CATALOGUE_ONLY:
            continue
        field = field_for(app)
        folder = group_for(app)
        groups[field].setdefault(folder, []).append({
            "name": app["name"],
            "url": app["url"],
            "status": app.get("status", "complete"),
        })

    tree = []
    for key, name in FIELDS:
        folders = groups[key]
        out_groups = []
        for folder in sorted(folders, key=lambda f: (f == "", f.lower())):
            apps = sorted(folders[folder], key=lambda a: a["name"].lower())
            out_groups.append({"folder": folder, "apps": apps})
        count = sum(len(g["apps"]) for g in out_groups)
        tree.append({"id": key, "name": name, "groups": out_groups, "count": count})
    return tree


def data_line(tree: list[dict]) -> str:
    payload = json.dumps(tree, ensure_ascii=False, separators=(",", ":"))
    return f"const TREE = {payload};"


def css_line() -> str:
    return "    " + " ".join(f"{f['cssVar']}:{f['colour']};" for f in PALETTE_DATA["fields"])


def colors_line() -> str:
    body = ",".join(f"{key}:'{FIELD_CSS[key]}'" for key, _ in FIELDS)
    return f"const COLORS = {{{body}}};"


def main() -> int:
    tree = build()
    page = PAGE.read_text(encoding="utf-8")

    def one_line(prefix: str) -> tuple[int, int, str]:
        start = page.find(prefix)
        if start < 0:
            raise SystemExit(f"apps-tree: {prefix.strip()} block not found")
        end = page.find("\n", start)
        return start, end, page[start:end]

    tree_start, tree_end, tree_current = one_line("const TREE = ")
    css_start, css_end, css_current = one_line("    --f-meta:")
    col_start, col_end, col_current = one_line("const COLORS = {")

    expected_tree = data_line(tree)
    expected_css = css_line()
    expected_colors = colors_line()

    if "--check" in sys.argv:
        stale = []
        if tree_current != expected_tree:
            stale.append("TREE")
        if css_current != expected_css:
            stale.append("field CSS variables")
        if col_current != expected_colors:
            stale.append("COLORS map")
        if stale:
            print("apps-tree: stale " + ", ".join(stale) + "; run the generator", file=sys.stderr)
            return 1
        print("OK: apps-tree fields, palette and COLOURS are current")
        return 0

    updated = tree_current != expected_tree or css_current != expected_css or col_current != expected_colors
    if not updated:
        print("apps-tree: already current")
        return 0

    # replace from the bottom up so earlier offsets stay valid
    for start, end, value in sorted([
        (tree_start, tree_end, expected_tree),
        (css_start, css_end, expected_css),
        (col_start, col_end, expected_colors),
    ], reverse=True):
        page = page[:start] + value + page[end:]
    PAGE.write_text(page, encoding="utf-8")
    print("apps-tree: updated " + ", ".join(f"{f['name']} {f['count']}" for f in tree))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
