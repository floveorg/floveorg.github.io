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
├─ README.md · CONFIG.md · skills.md
├─ optimizy/SKILL.md                   level orchestrator  ★ YOU
├─ jsony/SKILL.md · jsony/export-surface.md
├─ validaty/SKILL.md · updaty/SKILL.md
└─ optimizy/levels-detail.md      ✗    merged into optimizy/SKILL.md
See also: ↑ data/content/json.md · → frontend.md#1318 · → ../../../../../../contract.md#the-floor
```

Take **one file or page** to a finished state by running only the stages it needs,
in the one order that avoids rework. Shrink first, check the backbone next:
`/simplify` deletes code, so later stages read less; `/jsony` validates the JSON
backbone before export and usability work. Copy and language polish are separate
categories, not optimizy levels.

For an app, run `/optimizyN` per page. Distro packages are `updaty3`.

## Category

`sys` maintenance/orchestrator. Follow [Category guidance → sys](https://flove.org/development/standards/data/ai/skills/maintenance.md#sys-maintenance-and-checkers): apply only scoped levels, report drift/issues honestly, hand structural contract work to owning checker/skill.

## Frontend milestone contract

See [Frontend milestone contract](https://flove.org/README.md#frontend-milestone-contract):
`/optimizy` closes matching Frontend tasks; it adds no ladder.

### Level 4 · flove standards only

Level 4 is flove-only: canonical matrix, six cards × 1–5, milestone groups and
their `pct` (100 % closes). Bug/improvement probes sit in levels 1 and 3.

<a id="level-4-flove-sweep"></a>
#### Flove standards sweep

`code-review` checks the file; this sweep checks the **single source** of the
flove standards behind it. Read the canonical degree matrix in
`development/index.html` (`degStats` / `degGroups`) — never a copied table — and
enumerate every card (six axes) × degree 1–5 and every milestone group by
subsection. Score each group with the flove rule
`round(100 * (done + 0.5 * part) / total)`: **closed means 100 %**; otherwise
report `done / part / total`, the exact percentage and the failing IDs with
their Done-when and owner evidence.

- **Claim probe** — for each card/group, confirm the file actually implements
  the state the milestone claims; prose alone never closes a row.

Report the sweep as a ledger beside the stage ledgers: per card and per group
`pct`, `closed` or `gap`, with the IDs. This adds no ladder and changes no
canonical row — it only measures and reports.

## Depth

`/optimizyN` runs levels 1 → N and stops; default `/optimizy` = 5. Levels are
cumulative and skip what the kind doesn't need.

1. **Clean** — `simplify` + `validaty` + `code-review`, plus privacy/security:
   no dead code or bugs, valid HTML/CSS/JS/JSON, a11y · mobile · i18n readiness,
   the least data, no third-party leak, clear consent; artifact/selector probes.
2. **Data & backbone** — `export` + `jsony`: the portrait round-trips,
   save/share/import work, then routing, `APP_ROUTING` and the envelopes
   validated and clean. Copy and language work are out of scope here.
3. **Usability** — the matrix, its minimums and the shell rows are owned by
   [`Frontend/frontend.md#1318-stages-3-minimum-4-function-5-craft`](https://flove.org/development/standards/frontend/frontend.md#1318-stages-3-minimum-4-function-5-craft);
   a missing minimum fails the level. Improve motion, keyboard, timers and stale
   feedback; do not add new standard detail.
4. **Function** — compass, counters, publish/database and deeper jobs; flove-only
   card/group `pct`, 100 % to close.
5. **Craft** — the level-5 features: locking/tiers, trends, migration, motion
   and the rest, plus a prioritized recommendation list (impact × effort),
   including the [asset-weight audit](#level-5-asset-weight):
   measured, never a silent rewrite.

### Extra modules (any level)

docs/help, tests/QA, PWA/install, share/OG card, print/export, migration.
Copy and language polish are separate categories, not optimizy levels.

### Bug probes (levels 1–3)

These are technical checks on the file, not flove-standard rows.

#### Level 1 — artifact and selector

Delegated to `validaty` step 2, so run them inside the Clean stage:

- **Artifact probe** — extract local paths from `href`, `src`, `fetch()`, audio
  bases and cited comment paths; check each exists relative to the repo. A
  missing asset, generated-only JSON or renamed route is a bug, not a note.
- **Selector probe** — confirm balanced CSS braces and that every selector list
  ends in a block (no trailing comma); verify language-specific width and
  animation overrides survived the parse. No selector may be load-bearing and
  silently dropped.

#### Level 3 — improving probes

- **Motion/state** — reduced-motion must keep the same semantic state as the
  animated one (the right actor, staged reveals), and hidden rails must stay
  keyboard reachable.
- **Timing** — one owner for navigation timers; `requestAnimationFrame` fades
  must reach their end state when the tab is backgrounded; failure paths must
  clear blocking veils.
- **Feedback** — clipboard success only after the promise resolves; late async
  data must repaint every derived UI (URL text, QR), not only its state.

### Standard areas → handler map

The [§13.18 matrix](https://flove.org/development/standards/frontend/frontend.md#1318-stages-3-minimum-4-function-5-craft)
owns the full table of standard areas. Its **Handler** column names the skill or
rule that handles each area inside the optimizy levels (for example `optimizy1 ·
validaty` for the a11y floor, `optimizy2 · export` for the portrait, `optimizy4 ·
§13.4` for the compass). Read that column beside the levels above; optimizy keeps
no second copy of the table.

## Pick the file and its kind

Resolve the target: a path as written (`apps/metas/souls.html`), `<app> <page>`, or
an app id in `tools/apps/routing.json`. If two files match, ask — never guess. Profile
**the file**, not the app: one app can hold a hub, a rated page and a gallery.

| Kind | Looks like | Run |
|---|---|---|
| rated JS | JS state, a model, a summary | simplify · validaty · export · jsony · code-review |
| CSS-pure | zero JS; navigation is CSS | validaty (jsony if routing/envelope touched) |
| hub / gallery | navigation or brand only | validaty |
| form / profile | Appy-style surface | validaty · export (envelope) · jsony · code-review |
| content | prose only | validaty · code-review light |

Run only what the row lists; name every skip and why. A page with no user model
gets `export: N/A` — never scaffold a summary it never had.

## The order

| # | Stage | Why here |
|---|-------|----------|
| 1 | **simplify** | mechanical shrink: dead code, dupes, reuse. No bug-hunting. |
| 2 | **validaty** | validity (HTML · CSS · JS · JSON) + a11y · mobile · i18n *readiness*, on final code. |
| 3 | **export** + **jsony** | selections lively in the summary, every save/share/import button works; at level 2, `jsony` validates routing, `APP_ROUTING` and the envelope the file uses. |
| 4 | **code-review** | the **bug** pass on clean code; ignore its simplification findings. |

Levels 3–5 are not stages: they apply the usability matrix (minimum, function,
craft).

**Backbone gate.** Level 2 hands the JSON backbone to `/jsony` whenever the pass
touched `tools/apps/routing.json`, Appy's `APP_ROUTING` or a `flove-fields` / portrait
envelope; the run reports jsony's result beside the stage ledgers.

Stages 1 and 4 are flove-blind: a `:has(#tab-3:checked)` selector or a `for=`/`id`
pair is a load-bearing wall. List every wall before stage 1, hand both stages a
do-not-touch/do-not-rename brief, and re-verify navigation after each. Brief
code-review with §3 too — CSS over JS is normative.

## Running the stages

- `/validaty`, `/jsony --app` (export stage), `/jsony --strict` are flove skills. `/simplify` and
  `/code-review` are built-ins; if one is missing, shrink without changing
  behavior (dead code, duplicate helpers, reusable patterns), then find bugs
  (navigation selectors, `for=`/`id`, event wiring, export parse-back). Record
  the baseline, re-verify navigation, and never claim a missing stage ran.
- Grep the file before each stage and skip what already holds.
- Tell each stage it is running under `/optimizy`: it drops its own survey, report
  and commit and hands them up; the orchestrator writes the batch.
- One ledger.

**Stop-on-fail: never advance a broken file.** A failed `html-validate`, a dead
export button, a summary that never shows selections, a `node --check` error —
halt before the next level and report the gate.

## Levels 3–5 · usability

Read [§13.18](https://flove.org/development/standards/frontend/frontend.md#1318-stages-3-minimum-4-function-5-craft)
and [`contract.md#the-floor`](https://flove.org/contract.md#the-floor)
before judging. Level 3 marks every applicable row **present / missing / N/A**;
a missing minimum fails. Level 4 implements the concrete level-4 features;
level 5 the level-5 ones. The §13.18 matrix owns scoring and the **Handler**
column; optimizy keeps no second copy of it.

Shell rows: menu (§13.5), tour (§13.6), metadata (§13.10 + head / Open Graph /
`flove-fields`) and stats (§13.17). Audit every section the same way; report
gaps, never redesign.

<a id="level-5-asset-weight"></a>
### Level 5 — asset weight

Count the chars held by inlined fonts, inline `<svg>`/`<symbol>` blobs and
`data:` images, and flag duplicates of a blob already shipped elsewhere. For each
heavy asset name the cheap substitute — subset or drop a font weight, reuse the
canonical sprite or `development/addons/media` path, replace a decorative SVG
with CSS — and the small design or function cost. Recommend only swaps whose loss
is minor. Inlining is not itself a saving: measure before and after. Report the
list in the level-5 recommendation table (impact × effort), never as a silent
rewrite.

## Survey

Batch Nav-risk / Divergence findings into one inline survey
([standing rules](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01) 3): finding, why,
recommendation, alternatives, default; ask once. Stages return findings; the
orchestrator batches. Apply the chosen rows, record refusals. Headless:
recommendation, labelled pending (rule 4).

## Definition of done

- `npx --no-install html-validate <file>` exits **0**.
- If level 2 ran: `jsony` reports the backbone clean; no silent routing,
  `APP_ROUTING` or envelope drift.
- No inline `style=`; each helper exists once; navigation still resolves.
- The three canonical signals hold (§13.10 · §13.6 · §13.14).
- At level 3+: no applicable row in §13.18 is missing its minimum.
- Probes ran at 1/3; at 4 each flove card/group has `pct` (100 % closes, IDs of
  gaps named).
- Report honestly: what ran, what was skipped, what was surveyed.

## Boundaries

- One file/page. For an app or cluster, run `/optimizyN` on each in-scope page.
  Distro packages are `updaty3`; the library gate is `/skilly`, and the
  file-level backbone work is `/jsony` at level 2 (the standalone, whole-backbone
  gate remains `/jsony`).
- It orchestrates and sequences; depth lives in each stage's own `SKILL.md`.
- It does not redesign, and does not invent stages.

Standing rules: [standing rules](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01).
