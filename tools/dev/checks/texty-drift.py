#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Drift survey for the flovy field pipeline.

Survey: compare the matrix (the optional vocabulary addon) with
tools/apps/routing.json field labels per app:

    matrix input slots (kind=="input")  ~=  routing app field labels

Routing carries the full app field trees (groups/repeats), so differences are
expected where the matrix is a curated subset. This is advisory, not a gate.

Run by `texty` level 3 at sync time (Q11 invariant of the flove workflow): a slot whose
kind flips input↔display in the matrix but not in the catalog is a silent
divergence — flovy would keep asking (or stop asking) about a field the
other side no longer treats as user data. Nothing crashes; it quietly ships a
stale questionnaire.

Also reports (advisory, never fail the gate):
  - matrix apps absent from the catalog (e.g. hoty, removed)
  - routing apps absent from the matrix (expected: the signature-only extras)
  - flovy's hand-copied INPUT_FIELDS/CATEGORIES vs the catalog, when
    --with-consumers is given (the real drift this gate eventually removes)

Never edits anything: it surveys, prints, and exits 0 (advisory only, never a
gate). Regenerate-from-source stays the rule — checking never mutates.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools", "apps", "v1"))
from routing_paths import routing_path

VOCAB = os.path.join(ROOT, "development", "standards")
MATRIX = os.path.join(ROOT, "development", "addons", "vocabulary", "index.html")
CATALOG = str(routing_path(Path(__file__).resolve()))
QF = os.path.join(VOCAB, "data", "ai", "skills", "flovy", "index.html")

CONSUMER_ALIASES = {"MoralY": "cathy", "Crumbly": "crumbly"}  # display name → canonical id (Q5)


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def brace_block(text, start):
    """Return the brace-balanced text starting at `start` (the opening brace)."""
    i = text.index("{", start)
    depth = 0
    for j in range(i, len(text)):
        if text[j] == "{":
            depth += 1
        elif text[j] == "}":
            depth -= 1
            if depth == 0:
                return text[i:j + 1]
    raise ValueError("unbalanced braces")


def parse_app_id_list(text, const_name):
    m = re.search(rf"const\s+{const_name}\s*=\s*\[(.*?)\];", text, re.S)
    if not m:
        return []
    return re.findall(r'"([^"]+)"', m.group(1))


def parse_kinds(text):
    block = brace_block(text, text.index("const slotKinds ="))
    kinds = {}
    for m in re.finditer(r'"?([A-Za-z][\w ]*)"?\s*:\s*\{', block):
        app = m.group(1)
        styles = re.findall(r'"([^"]+)"\s*:\s*"(input|display|action|nav)"', block[m.end():])
        kinds[app] = {s: k for s, k in styles}
        for s, k in styles:
            if s == "Menu" and k == "nav":
                pass
        start = block.find("}", block.index("{", m.start() + 1))
    # Brace-split per app is unreliable with the regex above; fall back to a
    # proper scan: walk depth-1 entries and read each object fully.
    return kinds


def parse_slot_kinds(text):
    # slotKinds was archived from vocabulary.html; this survey is advisory only,
    # so degrade to an empty matrix instead of crashing the gate with a traceback.
    marker = text.find("const slotKinds =")
    if marker < 0:
        return {}
    start = marker
    block = brace_block(text, text.index("{", start))
    i = 0
    kinds = {}
    while i < len(block):
        m = re.match(r'\s*"?([\w ]+)"?\s*:\s*\{', block[i:])
        if m:
            obj_start = i + len(m.group(0)) - 1  # point at the opening brace
            body = brace_block(block, obj_start)
            app = m.group(1)
            styles = dict(re.findall(r'"([^"]+)"\s*:\s*"(input|display|action|nav)"', body))
            kinds[app] = styles
            i = obj_start + len(body)
        else:
            i += 1
    return kinds


def parse_consumer_inputs(text):
    """Parse flovy's INPUT_FIELDS and CATEGORIES (depth-1 consts)."""
    fields, cats = {}, []
    for cname, out in (("INPUT_FIELDS", fields),):
        m = re.search(rf"const\s+{cname}\s*=\s*\{{", text)
        if not m:
            continue
        start = text.index("{", m.start())
        block = brace_block(text, start)
        i = 0
        while i < len(block):
            mm = re.match(r'\s*(?:["\'])?([\w ]+)(?:["\'])?\s*:\s*\[', block[i:])
            if mm:
                arr_start = i + len(mm.group(0)) - 1
                body = block[arr_start:block.index("]", arr_start) + 1]
                # Alternate on the quote character: a label may contain an
                # apostrophe ("Friend's name"), which the old class-based
                # pattern split into junk entries.
                pairs = re.findall(r'"([^"]*)"|\'([^\']*)\'', body)
                out[mm.group(1)] = [a or b for a, b in pairs]
                i = arr_start + len(body)
            else:
                i += 1
    catm = re.search(r"const\s+CATEGORIES\s*=\s*\[(.*?)\];", text, re.S)
    if catm:
        block = catm.group(1)
        for m in re.finditer(r"apps:\s*\[(.*?)\]", block, re.S):
            cats += re.findall(r"[\"']([^\"']+)[\"']", m.group(1))
    return fields, cats


def catalog_apps(data):
    return {a["id"]: a for a in data["apps"]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--with-consumers", action="store_true",
                    help="also survey flovy's hand-copied consts (advisory)")
    ap.add_argument("--matrix", metavar="PATH",
                    help="optional vocabulary addon to survey; by default it is not read")
    args = ap.parse_args()

    if not args.matrix:
        print("advisory: vocabulary addon not loaded — pass --matrix PATH for the "
              "slot-set survey")
        return 0
    matrix_text = read(args.matrix)
    catalog = json.loads(read(CATALOG))
    matrix_apps = parse_app_id_list(matrix_text, "APPS")
    slot_kinds = parse_slot_kinds(matrix_text)
    apps = catalog_apps(catalog)
    cat_order = list(catalog.get("categories", {}).keys())

    problems = []
    advisory = []
    if not slot_kinds:
        advisory.append("vocabulary addon not loaded — pass --matrix PATH for the "
                        "per-app slot-set survey (advisory)")

    matrix_inputs = {a: {s for s, k in slot_kinds.get(a, {}).items() if k == "input"}
                     for a in matrix_apps if a in slot_kinds}
    catalog_inputs = {
        a["id"]: {node.get("label") for node in (a.get("fields") or []) if node.get("label")}
        for a in catalog["apps"]
    }

    for app in sorted(catalog_inputs):
        if app not in matrix_apps:
            if slot_kinds.get(app):
                advisory.append(
                    f"half-imported app — slotKinds present but missing from APPS: {app}")
            else:
                advisory.append(f"routing-only app not in matrix APPS: {app}")
            continue
        if not slot_kinds:
            continue
        mi = set(slot_kinds.get(app, {}))
        ci = catalog_inputs[app]
        only_matrix = {s for s in mi if slot_kinds.get(app, {}).get(s) == "input"} - ci
        only_catalog = ci - {s for s, k in slot_kinds.get(app, {}).items() if k == "input"}
        if only_matrix or only_catalog:
            problems.append(
                f"slot-set drift in {app}: matrix-input-only {sorted(only_matrix)} · "
                f"routing-only {sorted(only_catalog)}")

    for app in sorted(matrix_apps):
        if app not in catalog_inputs:
            if slot_kinds.get(app):
                problems.append(f"matrix app {app} missing from routing (has {len(slot_kinds[app])} slots)")
            else:
                advisory.append(f"matrix app with no slotKinds entry: {app}")

    if args.with_consumers:
        try:
            qf_text = read(QF)
            qf_fields, qf_cats = parse_consumer_inputs(qf_text)
        except OSError:
            qf_fields, qf_cats = {}, []
            advisory.append("flovy/index.html not found — consumer survey skipped")
        missing = []
        titles = set()
        for a in qf_cats:
            cid = CONSUMER_ALIASES.get(a, a.lower())
            titles.add(cid)
            if cid not in catalog_inputs:
                missing.append(a)
        if missing:
            advisory.append(f"flovy CATEGORIES apps not in catalog: {sorted(set(missing))}")
        not_askable = sorted(t for t in titles if t not in matrix_apps)
        in_catalog_only = sorted(a for a in catalog_inputs
                                 if a not in titles
                                 and a not in ("hoty",))
        if not_askable:
            advisory.append(f"flovy picker includes matrix-less apps: {not_askable}")
        if in_catalog_only:
            advisory.append(f"routing apps with fields not in flovy picker: {in_catalog_only}")
        for cname, slots in qf_fields.items():
            cid = CONSUMER_ALIASES.get(cname, cname.lower())
            if cid not in catalog_inputs:
                continue
            want = sorted(s for s, k in slot_kinds.get(cid, {}).items() if k == "input")
            have = sorted(slots)
            if set(have) != set(want):
                advisory.append(f"flovy INPUT_FIELDS[{cname}] drifts from catalog: "
                                f"has {have} · catalog {want}")

    print(f"matrix apps: {len(matrix_apps)} · routing apps: {len(apps)} · "
          f"routing input slots: {sum(len(v) for v in catalog_inputs.values())}")
    print(f"survey (matrix inputs vs routing fields): {'ALIGNED' if not problems else 'DIFFERENCES'}")
    for p in problems:
        print(f"  DRIFT  {p}")
    for a in advisory:
        print(f"  note   {a}")
    return 0


if __name__ == "__main__":
    sys.exit(main())