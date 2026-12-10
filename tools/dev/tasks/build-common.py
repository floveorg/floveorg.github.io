#!/usr/bin/env python3
"""Page-facing join for development/index.html: hitos + tasks in one file.

  --build  write tasks/common.json from milestones.json
  --check  verify common.json is in sync with the register, and the narrative
           count statements in README.md, tasks/pendings.md and
           INDEX.md agree with common.json["counts"]

`milestones.json` stays canonical for hitos and tasks; the PROC chapter is
canonical in `development/AGENTS.md` (see `procedures_source`). `common.json` is
a generated projection: every hito's info-box spec (Deliverable / Done when /
Decision), its owner page and plan page, its live task ids, a flat task index,
the archive summary and the PROC mirror. Every task row carries the PROC-02
standard — title, criterion, owner, evidence pointer — plus the wiki-migration
links `plan_id` / `plan_page` (development/plans/) and `standard` (the
owner page section that proves it done). Never hand-edit common.json; edit the
owning source and rebuild.

Schema: flove-common/1
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

import register_projection as projection
import procedures_source

ROOT = Path(__file__).resolve().parents[3] / "development"
MILESTONES = ROOT / "tasks/milestones.json"
COMMON = ROOT / "tasks/common.json"
SCHEMA = "flove-common/1"

# Narrative counts are checked against the projection, never hard-coded here.
NARRATIVE_FILES = (
    ROOT / "README.md",
    ROOT / "tasks/pendings.md",
    ROOT / "INDEX.md",
)
NUM = r"([0-9][0-9,]*)"
# Skip fragments such as "level 4–5 hitos" and "§13.18 rows".
START = r"(?<![0-9.§–—-])\b"
PATTERNS = (
    ("features", re.compile(START + NUM + r"\s+items\s+—")),
    ("features", re.compile(START + NUM + r"-item\b")),
    ("features", re.compile(START + NUM + r"\s+ítems\b")),
    ("features", re.compile(r"=\s*\*\*" + NUM + r"\*\*\s+features\b")),
    ("hitos", re.compile(START + NUM + r"\s+(?:milestones|hitos)\b")),
    ("tickets", re.compile(START + NUM + r"\s+(?:debate tickets|tickets de debate)\b")),
    ("rows", re.compile(START + NUM + r"\s+(?:pendings\s+)?rows\b")),
    ("rows", re.compile(START + NUM + r"\s+filas de pendings\b")),
    ("live", re.compile(START + NUM + r"\s+live tasks\b")),
    ("archived", re.compile(START + NUM + r"\s+(?:archived|archivadas)\b")),
)
# Spanish standards note lists "326 / 37 / 1,559 / 7 / 438"; the 7 is a
# section count, which common.json does not carry.
SEQUENCE_RE = re.compile(r"conteos\s+([0-9][0-9,]*(?:\s*/\s*[0-9][0-9,]*)+)")
SEQUENCE_KEYS = ("hitos", "tickets", "live", None, "features")

SPEC_RE = re.compile(
    r"Deliverable:\s*(?P<deliverable>.*?)\s*"
    r"(?P<done_marker>Done when|Done \(generated from [^)]+\)):?\s*"
    r"(?P<done>.*?)\s*Decision:\s*(?P<decision>.*)$",
    re.S,
)


def parse_spec(notes: str) -> dict:
    m = SPEC_RE.match(notes.strip())
    if not m:
        return {"deliverable": "", "done": "", "decision": "", "source": ""}
    marker = m.group("done_marker")
    source = ""
    if marker.startswith("Done (generated from"):
        source = re.search(r"generated from ([^)]+)\)", marker).group(1)
    return {
        "deliverable": m.group("deliverable").strip(),
        "done": m.group("done").strip(),
        "decision": m.group("decision").strip(),
        "source": source,
    }


def task_row(t: dict, links: projection.LinkIndex) -> dict:
    """The shared PROC-02 row, trimmed to the join's stable field set.

    `criterion`, `owner`, `plan_id`, `plan_page` and `standard` come from
    `projection.task_row`, so common.json and the Tracker block cannot diverge.
    """
    shared = projection.task_row(t, links)
    ev = shared.get("evidence") or {}
    pointer = ev.get("pointer") or {}
    return {
        "id": shared.get("id"),
        "stage": shared.get("stage"),
        "state": shared.get("state"),
        "effort": shared.get("effort"),
        "title": shared.get("en"),
        "title_es": shared.get("es"),
        "criterion": shared.get("criterion"),
        "apps": list(ev.get("apps") or []),
        "depends_on": list(shared.get("depends_on") or []),
        "evidence": {
            "by": ev.get("by") or "",
            "apps": list(ev.get("apps") or []),
            "gaps": list(ev.get("gaps") or []),
            "pointer": {
                "kind": pointer.get("kind"),
                "value": pointer.get("value"),
            },
        },
        "owner": shared.get("owner"),
        "plan_id": shared.get("plan_id"),
        "plan_page": shared.get("plan_page"),
        "standard": shared.get("standard"),
    }


def build() -> dict:
    data = json.loads(MILESTONES.read_text(encoding="utf-8"))
    impact = projection.ImpactIndex(data)
    links = projection.LinkIndex()
    hitos = []
    tasks: dict[str, dict] = {}
    documents: dict[str, list[str]] = {}
    counts = projection.counts(data)
    for section in data.get("sections", []):
        for box in section.get("subsections", []):
            for m in box.get("milestones", []):
                spec = parse_spec(m.get("notes", ""))
                doc = m.get("source") or ""
                row = {
                    "id": m.get("id"),
                    "title": m.get("en"),
                    "title_es": m.get("es"),
                    "state": m.get("state"),
                    "stage": m.get("stage"),
                    "section": section.get("section"),
                    "field": m.get("section"),
                    "doc": doc,
                    "standards": list(m.get("standards") or []),
                    "depends_on": list(m.get("depends_on") or []),
                    "impact": impact.hito_impact(m),
                    "spec": spec,
                    "tasks": [],
                }
                row.update(links.hito_links(section.get("section"), m.get("section")))
                for t in m.get("tasks") or []:
                    tr = task_row(t, links)
                    tr["milestone_id"] = m.get("id")
                    # PROC-03: tasky, Tracker and this join share one classifier.
                    tr["impact"] = impact.weight(m, t)["class"]
                    # One task store: the hito points at its live task ids and
                    # the flat index below owns the standard row.
                    row["tasks"].append(tr["id"])
                    tasks[tr["id"]] = dict(tr)
                hitos.append(row)
                if doc:
                    documents.setdefault(doc.split("#", 1)[0], []).append(m.get("id"))
    archive = projection.archive_projection(data, detailed=True)
    return {
        "schema": SCHEMA,
        "generated": date.today().isoformat(),
        "sources": {
            "register": "development/tasks/milestones.json",
            "pendings": "development/tasks/pendings.md",
            "page": "development/index.html",
        },
        "counts": counts,
        "queuePolicy": projection.queue_policy(data),
        "stageNames": list(data.get("stageNames") or []),
        "documents": [
            {"path": p, "hitos": ids}
            for p, ids in sorted(documents.items(), key=lambda kv: (-len(kv[1]), kv[0]))
        ],
        "hitos": hitos,
        "tasks": tasks,
        "archive": archive,
        "procedures": procedures_source.load(),
    }


def narrative_statements(text: str):
    found = []
    for key, rx in PATTERNS:
        for match in rx.finditer(text):
            found.append((key, match.group(1), match.group(0).strip()))
    for match in SEQUENCE_RE.finditer(text):
        values = [v.strip() for v in match.group(1).split("/")]
        for key, value in zip(SEQUENCE_KEYS, values):
            if key:
                found.append((key, value, "/".join(values)))
    return found


def check_narrative(counts: dict) -> int:
    expected = {
        "hitos": counts["hitos"],
        "live": counts["live_tasks"],
        "archived": counts["archived_tasks"],
        "tickets": counts["tickets"],
        "rows": counts["rows"],
        "features": counts["features"],
    }
    checked, hits = 0, []
    for path in NARRATIVE_FILES:
        if not path.exists():
            continue
        for key, raw, snippet in narrative_statements(
                path.read_text(encoding="utf-8", errors="ignore")):
            checked += 1
            if key in expected and int(raw.replace(",", "")) != expected[key]:
                try:
                    rel = path.relative_to(ROOT.parent).as_posix()
                except ValueError:
                    rel = str(path)
                hits.append((rel, key, raw, expected[key], snippet))
    if hits:
        print("FAIL: %d narrative count(s) disagree with common.json" % len(hits))
        for rel, key, raw, want, snippet in hits:
            print("  %s: %s %s (expected %s) in %r" % (rel, key, raw, want, snippet))
        return 1
    print("OK: %d narrative count(s) match common.json" % checked)
    return 0


def check() -> int:
    if not COMMON.exists():
        print("FAIL: missing " + str(COMMON))
        return 1
    got = json.loads(COMMON.read_text(encoding="utf-8"))
    want = build()
    if got.get("schema") != SCHEMA:
        print("FAIL: schema %r, expected %r" % (got.get("schema"), SCHEMA))
        return 1
    for key in ("sources", "counts", "queuePolicy", "stageNames", "documents",
                "hitos", "tasks", "archive", "procedures"):
        if got.get(key) != want.get(key):
            print("FAIL: %s differs from the register" % key)
            return 1
    print("OK: common.json — %d hitos, %d live tasks, %d archived"
          % (want["counts"]["hitos"], want["counts"]["live_tasks"],
             want["counts"]["archived_tasks"]))
    return check_narrative(want["counts"])


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--build", action="store_true")
    g.add_argument("--check", action="store_true")
    args = ap.parse_args()
    if args.check:
        return check()
    data = build()
    COMMON.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                      encoding="utf-8")
    print("built %s — %d hitos, %d live tasks, %d archived"
          % (COMMON.relative_to(ROOT.parent), data["counts"]["hitos"],
             data["counts"]["live_tasks"], data["counts"]["archived_tasks"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
