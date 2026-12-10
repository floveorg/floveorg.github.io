#!/usr/bin/env python3
"""Shared projections of milestones.json for Tracker, common.json and jsony.

`milestones.json` is the only authority. Every consumer that needs the archive,
the queue policy or the register counts calls this module so a new field can be
added once. Generated files never invent these values locally.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3] / "development"
MILESTONES = ROOT / "tasks/milestones.json"
WIKI = ROOT / "pages.json"
PENDINGS = ROOT / "tasks/pendings.md"
PENDING_ROW = re.compile(r"^- \*\*([A-Z0-9_]+(?: [A-Za-z][A-Za-z0-9 ]*)?)\*\* (.+)$")
# Matches the legacy `retirado` note text still stored in the register; the
# lifecycle label in prose is now `archived`.
PENDING_CLOSED_NOTE = re.compile(r"\b(hecho|retirado|done)\b", re.I)


def load_register(path: Path | None = None) -> dict:
    return json.loads((path or MILESTONES).read_text(encoding="utf-8"))


def resolve_task_id(task_id):
    """One-cycle compat for the Work → Tracker id rename.

    `work-NN…` was the pre-migration id family; it resolves to `tracker-NN…`
    so tasky lookups, move validation and imports keep working until S10.
    """
    if isinstance(task_id, str) and task_id.startswith("work-") and task_id[5:6].isdigit():
        return "tracker-" + task_id[5:]
    return task_id


def hitos(register: dict) -> list[dict]:
    return [m for area in register.get("sections", [])
            for box in area.get("subsections", [])
            for m in box.get("milestones", [])]


def live_tasks(register: dict) -> dict[str, dict]:
    return {t.get("id"): t for m in hitos(register) for t in (m.get("tasks") or [])}


def pendings_rows(path: Path | None = None) -> list[dict]:
    """The live pendings rows (id, title, heading) as parsed from `pendings.md`.

    One parser for `common.json`, the embedded Tracker block and the counts: the
    register carries the 326 hitos and 37 tickets, `pendings.md` carries the 75
    rows, and the join reports all three.
    """
    source = path or PENDINGS
    if not source.exists():
        return []
    rows: list[dict] = []
    seen: set[str] = set()
    heading = ""
    for line in source.read_text(encoding="utf-8").splitlines():
        mh = re.match(r"^###\s+(.+)$", line.strip())
        if mh:
            heading = mh.group(1).strip()
            continue
        m = PENDING_ROW.match(line)
        if not m:
            continue
        bold, rest = m.group(1), m.group(2).strip()
        # "REV01 Tours" → id REV01, title "Tours — …"
        if " " in bold:
            rid, tail = bold.split(" ", 1)
            title = tail + " \u2014 " + rest.lstrip("\u2014 ").strip()
        else:
            rid, title = bold, rest
        if rid in seen:
            continue
        # Archived / resolved items are out of scope for the tracker.
        if title.startswith("~~") or "\u2705" in title or PENDING_CLOSED_NOTE.search(title):
            continue
        seen.add(rid)
        rows.append({"id": rid, "title": title, "heading": heading})
    rows.sort(key=lambda r: r["id"])
    return rows


class LinkIndex:
    """Page-migration links: hito field → standards page → plans/ page.

    `pages.json` is the page registry (29 pages, 19 plans) and its `field_map`
    maps the 29 hito fields to the 19 standards topic pages. The link is keyed
    by the real page path and the real plan path, never by a reconstructed
    `standards/<topic>.md`, so it survives every rename.
    """

    def __init__(self, path: Path | None = None):
        data = json.loads((path or WIKI).read_text(encoding="utf-8"))
        self.field_map = dict(data.get("field_map") or {})
        self.plan_ids: dict[str, str] = {}
        self.plan_pages: dict[str, str] = {}
        self.page_paths = {
            p.get("id"): (p.get("path") or "").split("#", 1)[0]
            for p in data.get("pages") or [] if p.get("id") and p.get("path")
        }
        for plan in data.get("plans") or []:
            pid = plan.get("id") or ""
            path_value = plan.get("path") or ""
            if not pid or not path_value:
                continue
            page = self.page_paths.get(pid)
            if page:
                self.plan_ids[page] = pid
            self.plan_pages[pid] = path_value

    def owner_for(self, section: str, field: str) -> str:
        return self.field_map.get("%s/%s" % (section or "", field or ""), "")

    def plan_for(self, page: str) -> tuple[str, str]:
        pid = self.plan_ids.get((page or "").split("#", 1)[0], "")
        return pid, self.plan_pages.get(pid, "")

    def hito_links(self, section: str, field: str) -> dict:
        owner = self.owner_for(section, field)
        pid, page = self.plan_for(owner)
        return {"owner": owner, "plan_id": pid, "plan_page": page,
                "standard": owner}

    def task_links(self, task: dict) -> dict:
        owner = task.get("owner") or ""
        pid, page = self.plan_for(owner)
        pointer = ((task.get("evidence") or {}).get("pointer") or {})
        standard = pointer.get("value") or owner if pointer.get("kind") == "anchor" else owner
        return {"owner": owner, "plan_id": pid, "plan_page": page,
                "standard": standard or owner}


def task_row(task: dict, links: "LinkIndex | None" = None) -> dict:
    """One task row shape for every projection — Tracker, common.json and Plan.

    The register stores the done criterion in `evidence.gaps[0]` and no link
    columns; the PROC-02 row adds `criterion`, `owner`, `plan_id`, `plan_page`
    and `standard` from that one owner. Every builder must call this, so a task
    cannot read one way in Plan and another way in Tracker.
    """
    row = dict(task)
    # The register stores the canonical `milestone_id` (hito == milestone).
    # An older snapshot with `hito_id` is still accepted on read.
    if "milestone_id" not in row and "hito_id" in row:
        row["milestone_id"] = row.pop("hito_id")
    row["criterion"] = ((task.get("evidence") or {}).get("gaps") or [""])[0]
    row.update((links or LinkIndex()).task_links(task))
    return row


def reason_code(reason: str | None) -> str:
    """Short taxonomy label for a free-text closed_reason."""
    r = (reason or "").lower()
    if r.startswith("hito state on") or "archived by task-set-plan" in r:
        return "closed_hito"
    if "supersed" in r:
        return "superseded"
    if "optimization" in r:
        return "optimization"
    if "done" in r or "apply-moves" in r:
        return "done"
    return "other"


def archive_projection(register: dict, detailed: bool = False) -> list[dict]:
    """Compact archive rows; `detailed` adds the fields only Tracker renders."""
    owner = {}
    field_of = {}
    for area in register.get("sections", []):
        for box in area.get("subsections", []):
            for m in box.get("milestones", []):
                owner[m.get("id")] = area.get("section")
                field_of[m.get("id")] = m.get("section")
    links = LinkIndex()
    out = []
    for t in register.get("tasks_archive") or []:
        row = {
            "id": t.get("id"),
            "milestone_id": t.get("milestone_id") or t.get("hito_id"),
            "stage": t.get("stage"),
            "state": t.get("state"),
            "effort": t.get("effort"),
            "title": t.get("en"),
            "closed_reason": t.get("closed_reason"),
            "closed_on": t.get("closed_on"),
            "reason_code": reason_code(t.get("closed_reason")),
        }
        if detailed:
            ev = t.get("evidence") or {}
            hid = t.get("milestone_id") or t.get("hito_id")
            ln = links.hito_links(owner.get(hid, ""), field_of.get(hid, ""))
            row.update({
                "section": owner.get(hid, ""),
                "title_es": t.get("es"),
                "criterion": (ev.get("gaps") or [""])[0],
                "owner": ln["owner"],
                "plan_id": ln["plan_id"],
                "plan_page": ln["plan_page"],
                "standard": ln["standard"],
            })
        out.append(row)
    return out


def queue_policy(register: dict) -> dict:
    return dict((register.get("taskSet") or {}).get("queuePolicy") or {})


def counts(register: dict) -> dict:
    ms = hitos(register)
    tickets = len(register.get("new_tickets") or [])
    rows = len(pendings_rows())
    return {
        "hitos": len(ms),
        "open": sum(1 for m in ms if m.get("state") != "on"),
        "closed": sum(1 for m in ms if m.get("state") == "on"),
        "live_tasks": len(live_tasks(register)),
        "archived_tasks": len(register.get("tasks_archive") or []),
        "tickets": tickets,
        "rows": rows,
        "features": len(ms) + tickets + rows,
    }


# PROC-03: impact is orthogonal to effort. It scores the decision consequence of
# a task (how many open hitos it unlocks), so tasky knows how much to ask and
# Tracker can filter by it. Never changes a stage, a state or the PROC-04 order —
# it only adds a question depth. Five classes, keyed by unlock count u:
#   direct(u=0) · simple(u=1) · branched(u=2) · complex(u≥3) · structuring(canonical)
IMPACT_CLASSES = ("direct", "simple", "branched", "complex", "structuring")
IMPACT_DEPTH = {"direct": 0, "simple": 1, "branched": 1, "complex": 3, "structuring": 3}
DECISION_KEYWORDS = ("vs", "or", "which", "who")
CANONICAL_OWNERS = (
    (r"(^|/)routing\.json$", "route"),
    (r"(^|/)frontend\.md$", "route"),
    (r"(^|/)vocabulary\.html$", "route"),
    (r"flove-[a-z0-9-]+|flove-fields|common\.json|milestones\.json|tasks-moves\.json",
     "envelope"),
    (r"(^|/)(INDEX|README)\.md$|(^|/)index\.md$", "index"),
    (r"(^|/)backend\.md$|(^|/)export\.md$|(^|/)schema", "schema"),
)


def canonical_owner(path: str) -> str:
    """Kind of canonical artefact an owner path edits, or '' for a local doc."""
    for pattern, kind in CANONICAL_OWNERS:
        if re.search(pattern, path or "", re.I):
            return kind
    return ""


def decision_of(hito: dict) -> str:
    notes = hito.get("notes") or ""
    return notes.split(" Decision: ", 1)[1].strip() if " Decision: " in notes else ""


def decision_options(decision: str) -> tuple[str, str]:
    """A = owner default, B = the explicit alternative or the open question."""
    text = (decision or "").strip().rstrip(".")
    parts = re.split(r"\s+(?:vs|or)\s+", text, flags=re.I)
    if len(parts) >= 2:
        return parts[0].strip(), parts[1].strip()
    if text:
        return text, "Resolve “%s” in the owner doc and record the answer in the hito Decision" % text
    return "", ""


def unlocked_by(register: dict) -> Counter:
    """Open hitos depending on each open hito — the PROC-04 unlock rank."""
    open_h = [m for m in hitos(register) if m.get("state") != "on"]
    open_ids = {m["id"] for m in open_h}
    return Counter(dep for m in open_h for dep in (m.get("depends_on") or [])
                   if dep in open_ids)


class ImpactIndex:
    """Precomputed graph signals behind PROC-03; one instance per command/build."""

    def __init__(self, register: dict):
        self.register = register
        all_hitos = hitos(register)
        self.open = [m for m in all_hitos if m.get("state") != "on"]
        live = live_tasks(register)
        self.unlock = unlocked_by(register)
        # g = dependencies this task generates: other live tasks naming it.
        self.generated = Counter(
            dep for t in live.values() for dep in (t.get("depends_on") or [])
            if dep in live)
        # fan-out = open hitos that reference the artefact as source, standard
        # or task owner (counted once per hito).
        fan = Counter()
        for m in self.open:
            paths = set()
            if m.get("source"):
                paths.add(m["source"])
            for u in (m.get("standards") or []):
                paths.add(u.replace("https://flove.org/", "").split("#")[0])
            for t in (m.get("tasks") or []):
                if t.get("owner"):
                    paths.add(t["owner"])
            for path in paths:
                fan[path] += 1
        self.fanout = fan

    def weight(self, hito: dict, task: dict | None = None) -> dict:
        t = task or {}
        u = self.unlock[hito["id"]]
        g = self.generated.get(t.get("id"), 0)
        owner = t.get("owner") or hito.get("source") or ""
        fan = self.fanout[owner]
        canon = canonical_owner(owner)
        decision = decision_of(hito)
        keywords = [k for k in DECISION_KEYWORDS
                    if re.search(r"\b" + re.escape(k) + r"\b", decision, re.I)]
        # impact: canonical owner -> structuring; else keyed by unlock count u.
        reasons = []
        if canon:
            reasons.append("canonical %s" % canon)
        if u >= 3:
            reasons.append("u≥3 (%d)" % u)
        elif u == 2:
            reasons.append("u=2")
        elif u == 1:
            reasons.append("u=1")
        else:
            reasons.append("u=0")
        if keywords:
            reasons.append("Decision: " + "/".join(keywords))
        if canon:
            kind = "structuring"
        elif u >= 3:
            kind = "complex"
        elif u == 2:
            kind = "branched"
        elif u == 1:
            kind = "simple"
        else:
            kind = "direct"
        score = IMPACT_CLASSES.index(kind) + 1
        override = t.get("impact_override")
        reason = t.get("impact_reason") or ""
        if override in IMPACT_CLASSES:
            kind = override
            reason = reason or "user override"
        return {
            "class": kind,
            "score": score,
            "depth": IMPACT_DEPTH[kind],
            "unlock": u,
            "generated": g,
            "fanout": fan,
            "canonical": canon,
            "decision": decision,
            "reasons": reasons,
            "override": override if override in IMPACT_CLASSES else None,
            "impact_reason": reason,
        }

    def hito_impact(self, hito: dict) -> str:
        """A hito carries its most consequential task's class (Tracker filter)."""
        tasks = hito.get("tasks") or []
        classes = [self.weight(hito, t)["class"] for t in tasks]
        if not classes:
            classes = [self.weight(hito)["class"]]
        return max(classes, key=IMPACT_CLASSES.index)
