#!/usr/bin/env python3
"""Validate tools/apps/routing.json without changing it.

Checks:
  - schema/version and required top-level keys
  - unique app ids and urls
  - app urls and file names are lowercase (display case lives in `name`)
  - categories referenced by apps
  - field tree shape, unique ids, allowed types, options, fieldCount
  - cross links point at known apps/fields
  - routing stays colour-free (colours are a separate pending map)
  - apps with no fields are reported as warnings
  - catalogue metadata: each ficha has an EN+ES slogan; each routed app has an
    about. Catalogue/router id or category drift and routed apps without a ficha
    are reported as warnings.

Usage:
  python3 tools/dev/checks/check-routing.py
  python3 tools/dev/checks/check-routing.py --strict   # warnings become errors
  python3 tools/dev/checks/check-routing.py --app wizy
  python3 tools/dev/checks/check-routing.py --app wizy --json
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ROUTING = ROOT / "tools" / "apps" / "routing.json"
CATALOGUE = ROOT / "apps" / "apps-full.html"
TYPES = {"text", "text[]", "number", "file", "date", "time", "boolean", "pick", "multi", "unknown", "group", "repeat"}
COLOR_KEYS = {"color", "colour", "colors", "colours", "palette"}


def field_count(nodes):
    n = 0
    for f in nodes or []:
        t = f.get("type")
        if t == "repeat":
            n += (f.get("max") or f.get("min") or 1) * field_count((f.get("item") or {}).get("fields", []))
        elif t == "group":
            n += field_count(f.get("fields", []))
        else:
            n += 1
    return n


def flatten(nodes, parent=""):
    out = []
    for f in nodes or []:
        if not isinstance(f, dict) or not f.get("id"):
            continue
        fid = str(f["id"])
        path = fid if not parent or fid.startswith(parent + ".") else parent + "." + fid
        out.append(path)
        if f.get("type") == "group":
            out += flatten(f.get("fields", []), path)
        if f.get("type") == "repeat":
            out += flatten((f.get("item") or {}).get("fields", []), path)
    return out


def strip_html(value):
    return html.unescape(re.sub(r"<[^>]+>", "", value)).strip()


def catalogue_fichas():
    """Return the catalogue cubes with id, category and EN/ES slogan."""
    text = CATALOGUE.read_text(encoding="utf-8")
    out = []
    pattern = r'<div class="cube ([^"]*)" id="([^"]+)">(.*?)(?=<div class="cube |\Z)'
    for classes, raw_id, body in re.findall(pattern, text, re.S):
        tag = re.search(r'<p class="cube-tag">(.*?)</p>', body, re.S)
        en = es = ""
        if tag:
            en_match = re.search(r'<span class="en" lang="en">(.*?)</span>', tag.group(1), re.S)
            es_match = re.search(r'<span class="es" lang="es">(.*?)</span>', tag.group(1), re.S)
            en = strip_html(en_match.group(1)) if en_match else ""
            es = strip_html(es_match.group(1)) if es_match else ""
        cats = [c[len("cube-cat-"):] for c in classes.split() if c.startswith("cube-cat-")]
        out.append({
            "id": raw_id,
            "suffix": raw_id.split("-", 1)[1] if "-" in raw_id else raw_id,
            "category": cats[0] if cats else "",
            "en": en,
            "es": es,
        })
    return out


def check_catalogue_metadata(apps, ids, errors, warnings):
    if not CATALOGUE.exists():
        errors.append(f"catalogue missing: {CATALOGUE.relative_to(ROOT)}")
        return
    fichas = catalogue_fichas()
    if not fichas:
        errors.append("catalogue has no cube fichas")
        return

    slogan_gaps = 0
    for ficha in fichas:
        if not ficha["en"] or not ficha["es"]:
            slogan_gaps += 1
            missing = " / ".join(lang for lang in ("en", "es") if not ficha[lang])
            errors.append(f"{ficha['id']}: slogan missing {missing}")
    about_gaps = 0
    for app in apps:
        if not str(app.get("description") or "").strip():
            about_gaps += 1
            errors.append(f"{app.get('id')}: about/description missing")

    seen = set()
    drift = 0
    for ficha in fichas:
        seen.add(ficha["suffix"])
        app = ids.get(ficha["suffix"])
        if not app:
            drift += 1
            warnings.append(f"catalogue {ficha['id']}: no routing row for {ficha['suffix']!r}")
        elif ficha["category"] and app.get("category") != ficha["category"]:
            drift += 1
            warnings.append(
                f"catalogue {ficha['id']}: category {ficha['category']!r} "
                f"!= routing {app.get('category')!r}")
    no_ficha = sorted(set(ids) - seen)
    if no_ficha:
        warnings.append(f"metadata: {len(no_ficha)} routing app(s) have no catalogue ficha")
    print(f"metadata: {len(fichas)} fichas, {slogan_gaps} slogan gap(s), "
          f"{about_gaps} about gap(s), {drift} catalogue/router drift(s)")


def app_brief(data, query: str, as_json: bool) -> int:
    """Print one app row instead of loading the whole routing file."""
    q = query.strip().lower()
    app = next((a for a in data.get("apps", [])
                if str(a.get("id", "")).lower() == q
                or str(a.get("name", "")).lower() == q), None)
    if not app:
        print(f"app not found: {query}", file=sys.stderr)
        return 2
    row = {k: app.get(k) for k in
           ("id", "name", "url", "category", "field", "fieldPage",
            "fieldCount", "status", "folder", "tags")}
    row = {k: v for k, v in row.items() if v not in (None, "", [])}
    if as_json:
        print(json.dumps(row, ensure_ascii=False, indent=2))
        return 0
    width = max(len(k) for k in row)
    for k, v in row.items():
        print(f"{k:>{width}}: {v}")
    return 0


def main() -> int:
    errors = []
    warnings = []
    try:
        data = json.loads(ROUTING.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        print(f"routing.json does not parse: {exc}", file=sys.stderr)
        return 1

    if "--app" in sys.argv:
        i = sys.argv.index("--app")
        if i + 1 >= len(sys.argv):
            print("--app needs an id or name", file=sys.stderr)
            return 2
        return app_brief(data, sys.argv[i + 1], "--json" in sys.argv)

    for key in ("schema", "version", "apps", "categories", "cross", "consumers", "pending"):
        if key not in data:
            errors.append(f"missing top-level key: {key}")
    if data.get("schema") != "flove-routing/3":
        errors.append(f"unexpected schema: {data.get('schema')!r}")

    apps = data.get("apps", [])
    categories = data.get("categories", {})
    ids = {}
    urls = {}
    for app in apps:
        app_id = app.get("id")
        url = app.get("url")
        if not app_id:
            errors.append("app without id")
            continue
        if app_id in ids:
            errors.append(f"duplicate app id: {app_id}")
        ids[app_id] = app
        if not url:
            errors.append(f"{app_id}: missing url")
        elif url in urls:
            errors.append(f"duplicate app url: {url} ({app_id}, {urls[url]})")
        else:
            urls[url] = app_id
            if any(ch.isupper() for ch in url):
                errors.append(
                    f"{app_id}: url must be lowercase, display case belongs in `name`: {url}")
        cat = app.get("category")
        if cat and cat not in categories:
            errors.append(f"{app_id}: unknown category {cat!r}")

        def walk(nodes, where):
            seen = set()
            for f in nodes or []:
                if not isinstance(f, dict):
                    errors.append(f"{where}: field is not an object")
                    continue
                fid = f.get("id")
                label = f.get("label")
                typ = f.get("type")
                if not fid or not label:
                    errors.append(f"{where}: field missing id/label")
                    continue
                if fid in seen:
                    errors.append(f"{app_id}.{fid}: duplicate field id")
                seen.add(fid)
                if typ not in TYPES:
                    errors.append(f"{app_id}.{fid}: unknown type {typ!r}")
                if typ in ("pick", "multi") and not f.get("options"):
                    errors.append(f"{app_id}.{fid}: {typ} needs options")
                if typ == "group":
                    walk(f.get("fields", []), f"{app_id}.{fid}")
                if typ == "repeat":
                    item = f.get("item")
                    if not isinstance(item, dict):
                        errors.append(f"{app_id}.{fid}: repeat needs item")
                    else:
                        walk(item.get("fields", []), f"{app_id}.{fid}")

        walk(app.get("fields", []), app_id)
        if app.get("fieldCount") != field_count(app.get("fields", [])):
            errors.append(f"{app_id}: fieldCount {app.get('fieldCount')} != {field_count(app.get('fields', []))}")
        if not app.get("fields") and not app.get("displayOnly"):
            warnings.append(f"{app_id}: no fields declared")

    # colour-free router
    for app in apps:
        for f in app.get("fields", []) or []:
            for k in COLOR_KEYS & set(f.keys()):
                errors.append(f"{app.get('id')}: field {f.get('id')} carries {k}; colours belong in the separate map")
    for cat, meta in categories.items():
        for k in COLOR_KEYS & set(meta.keys()):
            errors.append(f"category {cat}: carries {k}; colours belong in the separate map")

    # cross links
    for cross in data.get("cross", []):
        src = (cross.get("source") or {}).get("app")
        tgt = (cross.get("target") or {}).get("app")
        if src and src != "*" and src not in ids:
            errors.append(f"cross {cross.get('id')}: unknown source app {src}")
        if tgt and tgt != "*" and tgt not in ids:
            errors.append(f"cross {cross.get('id')}: unknown target app {tgt}")
        for field in (cross.get("target") or {}).get("fields", []) or []:
            if tgt in ids and field not in flatten(ids[tgt].get("fields", [])):
                warnings.append(f"cross {cross.get('id')}: target field {tgt}.{field} not found")

    # pending apps
    for item in data.get("pending", []):
        for app_id in item.get("apps", []) or []:
            if app_id not in ids:
                warnings.append(f"pending {item.get('kind')}: unknown app {app_id}")

    check_catalogue_metadata(apps, ids, errors, warnings)

    for warning in warnings:
        print(f"warn  {warning}")
    for error in errors:
        print(f"error {error}", file=sys.stderr)

    if errors or (warnings and "--strict" in sys.argv):
        print(f"routing check failed: {len(errors)} error(s), {len(warnings)} warning(s)", file=sys.stderr)
        return 1
    print(f"ok: {len(apps)} apps, {len(data.get('cross', []))} cross, {len(data.get('pending', []))} pending, {len(warnings)} warning(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
