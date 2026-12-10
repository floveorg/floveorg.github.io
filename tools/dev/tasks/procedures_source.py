#!/usr/bin/env python3
"""procedures_source — the ten PROC blocks live in one owner doc.

`development/AGENTS.md` owns the whole process: the work-style principles, the
process chain and PROC-01–10. The root `AGENTS.md` holds only the routing index.
The `### Process chain` table owns the order; the ten `### PROC-nn — title`
blocks own the fields. Each block carries one field per line:

    - Checker: jsony
    - Mode: gate
    - Standard: https://flove.org/...
    - Definition of done: ...
    - Advice: ...
    - Inputs: ...
    - Outputs: ...
    - Branches: ...
    - Gates: ...

An indented line continues the previous field. `Branches:` lists the four
single-word sub-processes that may grow inside a step without changing its id or
anchor. tasky, common.json, the embedded Tracker block and every gate call `load()`
here, so no other file holds a second copy of the policy. `milestones.json` owns
only hitos and tasks.
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3] / "development"
SOURCES = (ROOT / "AGENTS.md",)          # PROC-01–10, one owner

HEADING = re.compile(r"^###\s+(PROC-\d{2})\s+[—–-]\s+(.+?)\s*$")
LABEL = re.compile(r"^-\s+([^:]+):\s*(.*)$")
PROC_ID = re.compile(r"PROC-\d{2}\Z")
FIELDS = {
    "Checker": "checker",
    "Mode": "mode",
    "Standard": "standard",
    "Definition of done": "definition_of_done",
    "Advice": "advice",
    "Inputs": "inputs",
    "Outputs": "outputs",
    "Branches": "branches",
    "Gates": "gates",
}


def _parse(path: Path) -> list[dict]:
    """Read the PROC blocks from their owner, in document order."""
    text = path.read_text(encoding="utf-8")
    rows: list[dict] = []
    current: dict | None = None
    last: str | None = None
    for line in text.splitlines():
        heading = HEADING.match(line)
        if heading:
            current = {"id": heading.group(1), "title": heading.group(2).strip()}
            rows.append(current)
            last = None
            continue
        if line.startswith("#"):
            current = None
            last = None
            continue
        if current is None:
            continue
        field = LABEL.match(line)
        if field and field.group(1).strip() in FIELDS:
            last = FIELDS[field.group(1).strip()]
            current[last] = field.group(2).strip()
        elif line.startswith(("  ", "\t")) and last:
            current[last] += " " + line.strip()
    return rows


def _chain(path: Path) -> list[str]:
    """Read the authoritative ID order from the `### Process chain` table."""
    lines = path.read_text(encoding="utf-8").splitlines()
    order: list[str] = []
    in_chain = False
    for line in lines:
        if line.strip() == "### Process chain":
            in_chain = True
            continue
        if in_chain and line.startswith('<a id="proc-'):
            break
        if not in_chain or not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if cells and PROC_ID.fullmatch(cells[0]):
            order.append(cells[0])
    if len(order) != len(set(order)):
        raise ValueError(f"{path}: duplicate PROC id in the process chain")
    return order


def load(path: Path | None = None) -> list[dict]:
    """Read the blocks from their owner, ordered by the process chain.

    The chain is the authority for order; the blocks are the authority for
    fields. A missing or duplicate id is a hard error, never a silent fallback
    to ID order.
    """
    owner = Path(path) if path is not None else SOURCES[0]
    by_id = {row["id"]: row for row in _parse(owner)}
    order = _chain(owner)
    if len(order) != len(by_id) or set(order) != set(by_id):
        raise ValueError(f"{owner}: process chain and PROC blocks disagree")
    return [by_id[pid] for pid in order]
