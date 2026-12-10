---
name: optimizy
description: >-
  Polish one file or page with only the stages it needs, in the order that
  avoids rework. Use for /optimizy <file|page> or /optimizy1–/optimizy5; an app
  is one run per page.
category: sys
checker_of:
  - https://flove.org/development/standards/frontend/frontend.md#1318-stages-3-minimum-4-function-5-craft
---

# optimizy

```text
data/ai/skills/
├─ optimizy/SKILL.md                   level orchestrator  ★ YOU
├─ newappy/SKILL.md · newappy/surfaces.md
├─ jsony/SKILL.md · jsony/export-surface.md
├─ validaty/SKILL.md
See also: ↑ frontend.md#1318 · → contract.md#the-floor
```

Take **one file or page** through only the stages it needs, in the order that
avoids rework: shrink first, then check the backbone and app placement. Copy and
language polish are separate categories. For an app, run `/optimizyN` per page;
distro packages are `updaty3`.

## Category

`sys` maintenance/orchestrator. Follow [Category guidance → sys](https://flove.org/development/standards/data/ai/skills/maintenance.md#sys-maintenance-and-checkers):
apply only scoped levels, report drift honestly, hand structural work to its
owner. It closes matching Frontend tasks and adds no ladder
([contract](https://flove.org/README.md#frontend-milestone-contract)).

## Depth

`/optimizyN` runs levels 1 → N and stops; default 5. Cumulative; skip what the
kind doesn't need.

1. **Clean** — `simplify` + `validaty` + `code-review` + privacy/security: no
   dead code, valid HTML/CSS/JS/JSON, a11y · mobile · i18n, least data, no
   third-party leak. Probes are `validaty` step 2 and level 3.
2. **Data & backbone** — `export` + `jsony`, plus `newappy` on an app; non-app
   targets use [Level 2 by target](#level-2-by-target). Copy/language out.
3. **Usability** — §13.18 owns the matrix, minimums and shell rows; a missing
   minimum fails. Improve motion, keyboard, timers, feedback; add no detail.
4. **Function** — compass, counters, publish/database; score canonical card/group
   `pct` in `development/index.html` `degStats`/`degGroups` (100 % closes, gaps
   named).
5. **Craft** — locking/tiers, trends, migration, motion; a prioritized list
   (impact × effort) and the asset-weight audit: measure inlined fonts/SVG/data
   images, propose cheap swaps, never a silent rewrite.

Extra modules: docs/help, tests/QA, PWA/install, share/OG card, print/export,
migration.

## Pick the file and its kind

Resolve the target: a path, `<app> <page>`, or an id in `tools/apps/routing.json`.
If two match, ask. Profile **the file**, not the app: one app can hold a hub, a
rated page and a gallery.

| Kind | Runs |
|---|---|
| rated JS (state, model, summary) | simplify · validaty · export · jsony · code-review |
| CSS-pure (zero JS) | validaty (jsony if routing/envelope touched) |
| hub / gallery | validaty |
| form / profile | validaty · export (envelope) · jsony · code-review |
| content (prose) | validaty · code-review light |

Run only what the row lists; name skips. No model → `export: N/A`; never
scaffold a summary.

<a id="level-2-by-target"></a>
### Level 2 by target

One run, one target; never the whole library.

| Target | Level 2 runs |
|---|---|
| app with `flove-fields` | `export` + `jsony --app` + `newappy` |
| `apps/` page/tool without a manifest | `validaty` + links/metadata; `export`/`newappy`: N/A |
| new `development/` page | `CONTEXT`, `pages.json`, sidebar, `INDEX`/port, vocabulary, links; then `check-content`, `check-docs-manifest`, `check-links`, `check-page-status` |
| `tools/` script | `scripty` (new/untracked from `git status`) |
| other | owner gate in [`development/AGENTS.md#sync`](https://flove.org/development/AGENTS.md#sync) |

`CONTEXT` carries `flove-page/1` + `id`/`path`/`trunk`/`topic`/`kind`/`status`/`html_place`/`owns`/`updated`/`read_next`;
`pages.json` matches its `id`/`path`. Owners:
[`schemas.md#development-workflow-schemas`](https://flove.org/development/standards/data/schemas/schemas.md#development-workflow-schemas)
and `check-docs-manifest`. Every applicable row `ok`/`N/A`.

## The order

| # | Stage | Why here |
|---|---|---|
| 1 | **simplify** | mechanical shrink: dead code, dupes, reuse. No bug-hunting. |
| 2 | **validaty** | validity + a11y · mobile · i18n readiness, on final code. |
| 3 | **export** + **jsony** (+ **newappy** on an app) | summary and save/share/import work; `jsony` checks the backbone, `newappy` the placement. |
| 4 | **code-review** | the bug pass on clean code; ignore its simplification findings. |

Levels 3–5 are not stages; they apply §13.18.

**Backbone gate.** Level 2 hands routing, `APP_ROUTING` and any
`flove-fields`/portrait envelope to `/jsony`; an app also runs `/newappy`.
Report both.

Stages 1 and 4 are flove-blind: list load-bearing walls before stage 1, brief
both stages do-not-touch/do-not-rename, re-verify navigation. CSS over JS is
normative.

## Running the stages

- `validaty`/`jsony` are skills; `simplify`/`code-review` built-ins. If missing,
  shrink without changing behavior, then find bugs; never claim it ran.
- Grep first, skip what holds. Tell each stage it runs under `/optimizy`; one
  ledger.
- **Stop on fail:** failed `html-validate`, dead export, empty summary, `node
  --check` error — halt and report.

## Levels 3–5

Read [§13.18](https://flove.org/development/standards/frontend/frontend.md#1318-stages-3-minimum-4-function-5-craft)
and [`contract.md#the-floor`](https://flove.org/contract.md#the-floor). Level 3
marks every row present/missing/N/A; a missing minimum fails. Levels 4–5
implement the concrete features. §13.18 owns scoring and the Handler column.

Shell rows: menu §13.5, tour §13.6, metadata §13.10, analytics §13.17 (run
`analyty`). Report gaps, never redesign. Level 5 asset weight is measured, never
silently rewritten.

## Survey

Batch findings into one inline survey
([standing rules](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01) 3):
finding, why, recommendation, alternatives, default; ask once. Apply chosen,
record refusals. Headless: recommendation, labelled pending.

## Definition of done

- `html-validate` exits 0.
- If level 2: `jsony` backbone clean; no silent routing/`APP_ROUTING`/envelope
  drift.
- If level 2 on an app: `newappy` placement clean; a dead/renamed link fails.
- No inline `style=`; helpers once; navigation resolves.
- Signals §13.10 · §13.6 · §13.14.
- Level 3+: no §13.18 minimum missing; level 4: `pct` per card/group (100 %
  closes, gap IDs).
- Report what ran, skipped and surveyed.

## Boundaries

- One file/page; per page for an app. Distro = `updaty3`; library = `skilly`;
  whole-backbone = `jsony`.
- Orchestrates and sequences; depth is in each stage skill and §13.18.
- No redesign, no new stages.

Standing rules: [standing rules](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01).
