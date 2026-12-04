#!/usr/bin/env python3
"""Single path registry for the flove development scripts.

S0 keeps the current paths. S2 flips these constants to the v4.0 tree in one
commit; every script that imports this module follows the move.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEVELOPMENT = ROOT / "development"
STANDARDS = DEVELOPMENT / "standards"

# --- S2 tree ---------------------------------------------------------------
PLANS = DEVELOPMENT / "plans"
TASKS = DEVELOPMENT / "tasks"
PAGES = DEVELOPMENT / "pages.json"
INDEX = DEVELOPMENT / "INDEX.md"
ARCHIVE = DEVELOPMENT / "archive"

# --- stable ----------------------------------------------------------------
AGENTS = DEVELOPMENT / "AGENTS.md"
ROOT_README = ROOT / "README.md"
ROOT_CONTRACT = ROOT / "contract.md"
CHECKS = ROOT / "tools" / "dev" / "checks"
MILESTONES = TASKS / "milestones.json"
COMMON = TASKS / "common.json"
PENDINGS = TASKS / "pendings.md"
MOVES = TASKS / "tasks-moves.json"

