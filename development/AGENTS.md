# flove development — agent execution context

<a id="work-style-rules"></a>

**Scope:** all the `development/` pages. 

The root [`AGENTS.md`](https://flove.org/AGENTS.md) routes and
owns the operating rules and decision profile; this file owns the work-style
detail and the whole ten-step process. Read the owner, not a copy.

```text
AGENTS.md                         root — routing, operating rules, anchors
├─ development/AGENTS.md          ★ YOU — work-style + PROC-01–10
├─ apps/AGENTS.md                 app facts: routing, catalogue, marks, gates
└─ contract.md · README.md        binding floor · what exists
```
See also: ↑ [AGENTS.md](https://flove.org/AGENTS.md) · ↓ [apps/AGENTS.md](https://flove.org/apps/AGENTS.md)

<a id="context-budget"></a>
## Context budget

Read the smallest unit that answers the need; link the owner, don't load a copy.

| Need | Read | Not |
|---|---|---|
| Route a task | the skill `description` + root `#routing` | the whole skill library |
| Run a skill | the one `SKILL.md` section | every skill file |
| Change an app | its routing row + one page section | the whole catalogue or `docs/` |
| Check a gate | the summary: `skilly --json`, `jsony --summary`, `tasky show`, `check-* --check` | the full log or a generated projection |
| Plan a release | `git diff --stat` / `--name-only` / `-U0` | opening every changed file |
| Recent change | `git log -1 --stat` | full history |
| Gitea status | `python3 tools/dev/gitea/context.py` | the full API JSON |
| Find code | `rg -l` then `rg -n -C 2` | reading whole files |
| Find an owner | root `#reference-anchors` | a restated copy |

Generated projections (`development/addons/vocabulary/index.html`, `common.json`, `routing-index.json`)
are for tools: query with `--check`/`grep`/`jq`, don't load them whole. Report
compactly — a table or a one-line verdict, not a pasted log. **Summary first:** a
3-line verdict, then the detail; never lead with a wall of prose.

<a id="multi-task-delivery"></a>
## Multi-task delivery

When one prompt carries several tasks, work simple → complex and surface each
finished simple task immediately, so the owner can start the next prompt while
the rest continues.

| Order | Output | Flag |
|---|---|---|
| 1 | **Explanations** (“Explain me …”) — answer first | `explanation · read while the rest runs` |
| 2 | **Simplest tasks done** — detail + next suggestions in a short block | `done · next prompt: …` |
| 3 | **Tasks still needing a pass** | `needs a final review pass this session` |
| 4 | **Full delivery** — normal process, gates, result | `delivery complete` |

Never bury an explanation at the end; never hold a finished easy task until the
whole batch closes. Every unfinished item carries its flag, then the normal
delivery continues to the final result.


## 1. How to work with me

**Working directory:** Always `/home/kdeneon/Documents/flove` — never other
flove folders (e.g. `flove-apk`).

The root [`AGENTS.md#work-style-rules`](https://flove.org/AGENTS.md#work-style-rules) owns
the operating rules (duplicates, real data, maps, interaction, safety, changes,
numbered batches). This chapter keeps only the standing conventions; the
executable detail lives in the PROC blocks it points to.

2. Ownership — one owner per fact; other docs link, never restate (PROC-01).
   2.1 Find the owner before creating a doc or section; no parallel copy.
3. Standards & skills an plans — the standard owns detail, the skills and plans points to it (PROC-08).
   3.1 Canonical names → [`AGENTS.md#canonical-values`](https://flove.org/development/AGENTS.md#canonical-values); not synonyms unless specifically specified.
4. Levels — `<skill>1-3` = 1 → 3 ; no number = 1 (PROC-06).
   4.1 Keep minimum / function / craft separate.
5. Tables — one source; abstract-generalize in an upper category and export instead of rewriting in two different places (PROC-05).
   5.1 Archived tables → the child plan's Sources section.
6. Scripts — `tools/` generalists, `tools/dev/` specific + `publish-web.sh`;
   `check-distro.sh` lives in `tools/apps/v1/` (PROC-10).
   6.1 A script's home follows the rule it serves.
7  URL pointers - always add a `https://flove.org/...` URL to the document. When
searching, derive the repo path from the URL, open the file, and jump to the
explicit id or heading slug; if the file or anchor is missing, follow the URL.


## 2. Process

<a id="procedures"></a>
<a id="2-procedures"></a>

This file is the single owner of the process chain and of the ten `### PROC-nn`
blocks below. The chain owns the order; each block owns its fields. A block
carries the same fields as its peers; `- Branches:` lists the four sub-processes
that may grow inside it. A branch is a routing name for its owner, not a second
standard: new detail goes into the owner, never into a parallel copy, and a new
parsed field needs an explicit decision. Edit the chain and the blocks here
first, then rebuild the projections (`common.json` and the embedded Tracker block).
An indented line continues the field above it. Never hand-edit a generated
projection, and never add a `procedures` key to
[`tasks/milestones.json`](https://flove.org/development/tasks/milestones.json):
it owns only hitos and tasks.

`tools/dev/tasks/procedures_source.py` reads the chain for order and the blocks
for fields; `tasky`, `common.json`, the embedded Tracker block and every gate
consume that parser. `python3 tools/dev/tasks/tasky.py procedure [PROC-ID]`
prints any block in chain order, so source and helper never disagree. The
process chain below is the routing index, not a second rule set;
[`README.md#procedures`](https://flove.org/README.md#procedures)
is the standards index.

<a id="process-chain"></a>

### Process chain

The order below is authoritative. PROC-05 stays PROC-05 and keeps its
`#proc-05` anchor even though it sits third. `Mode` is parsed from each block.

| ID | Step | Bites when | Checker | Mode |
|---|---|---|---|---|
| PROC-01 | Intake | an edit has no single owner doc | jsony | gate |
| PROC-02 | Spec | writing a task or moving state | jsony | gate |
| PROC-05 | Foundation | envelopes, routing or contract change; a page is new or edited | jsony | gate |
| PROC-03 | Decide | an impact class or question depth is needed | jsony | advisory |
| PROC-04 | Order | picking the next task | jsony | advisory |
| PROC-06 | Build | a level closes or a milestone is accomplished | optimizy | advisory |
| PROC-07 | Verify | exit gates, roundtrip or projection sync | jsony | gate |
| PROC-08 | Record | a skill or canonical name changed | skilly | gate |
| PROC-09 | Close | a task is done or live count < 1,200 | jsony | gate |
| PROC-10 | Release | release, distro snapshot or recovery check | scripty | gate |

#### Branch owners

The four words above are short routing names. Each points to the owner of its
fact; a bucket may have several owners, but one fact has one owner.

- PROC-01: `request`, `owner`, `plan` → https://flove.org/development/INDEX.md; `dedupe` → https://flove.org/development/standards/data/ai/skills/jsony/SKILL.md
- PROC-02: `goal`, `criterion` → https://flove.org/development/INDEX.md; `path`, `evidence` → https://flove.org/development/tasks/milestones.json
- PROC-05: `schema` → https://flove.org/development/standards/data/content/json.md · https://flove.org/development/standards/data/schemas/schemas.md#development-workflow-schemas; `routing` → https://flove.org/tools/apps/routing.json; `contract` → https://flove.org/contract.md#the-floor; `tables` → https://flove.org/development/standards/frontend/apps/apps.md#app-types
- PROC-03: `impact`, `options` → https://flove.org/tools/dev/tasks/tasky.py; `questions` → https://flove.org/development/standards/data/ai/skills/questy-manager/SKILL.md; `profile` → https://flove.org/development/AGENTS.md#decision-rules
- PROC-04: `rank`, `effort`, `dependencies` → https://flove.org/tools/dev/tasks/tasky.py; `exceptions` → https://flove.org/development/tasks/measures.md#conflict-register
- PROC-06: `implement`, `closure` → https://flove.org/development/INDEX.md; `levels` → https://flove.org/development/standards/frontend/frontend.md#1318-stages-3-minimum-4-function-5-craft; `quality` → https://flove.org/development/standards/data/ai/skills/optimizy/SKILL.md
- PROC-07: `roundtrip` → https://flove.org/development/standards/frontend/frontend.md#1312-export-share-contract-summary-model-portrait-json; `snapshot` → https://flove.org/tools/dev/tasks/build-tracker.py; `projections` → https://flove.org/development/tasks/common.json; `gates` → https://flove.org/development/AGENTS.md#sync
- PROC-08: `skills` → https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01; `docs` → https://flove.org/README.md#procedures; `names` → https://flove.org/development/AGENTS.md#canonical-values; `vocabulary` → https://flove.org/development/standards/vocabulary.md#137-canonical-vocabulary
- PROC-09: `state`, `archive` → https://flove.org/development/index.html · https://flove.org/development/tasks/milestones.json · https://flove.org/tools/dev/tasks/build-tracker.py (moves); `reopen` → https://flove.org/tools/dev/tasks/check-restore.py; `review` → https://flove.org/development/tasks/milestones.json
- PROC-10: `script` → https://flove.org/tools/dev/publish/publish-web.sh; `artifacts` → https://flove.org/tools/dev/publish/publish-web.sh · https://flove.org/tools/apps/v1/check-distro.sh · https://flove.org/development/standards/data/ai/skills/updaty-apk/SKILL.md; `backup` → https://flove.org/development/standards/data/ai/skills/backy/SKILL.md; `restore` → https://flove.org/tools/dev/tasks/check-restore.py

<a id="proc-01"></a>

### PROC-01 — Intake
- Checker: jsony
- Mode: gate
- Standard: https://flove.org/development/INDEX.md
- Definition of done: Every request has one owner doc; every plan row has one section and one subsection; jsony reports no parallel copy.
- Advice: Find the owner of the fact before creating a doc or section. Every edit names one owner doc; other docs refer to it instead of restating it. A new hito enters through `request`, not as a second copy. `dedupe` is read-only until the owner change is explicitly confirmed.
- Inputs: an incoming request, an edit without one owner doc, or a plan row without an owner
- Outputs: one owner doc per edit and one owner per plan in INDEX.md
- Branches: request · owner · plan · dedupe
- Gates: jsony: one section and one subsection per row; task and index point to the same owner; no parallel copy

<a id="proc-02"></a>

### PROC-02 — Spec
- Checker: jsony
- Mode: gate
- Standard: https://flove.org/development/INDEX.md
- Definition of done: Each task has a concrete goal, a criterion, an owner path and an evidence pointer with kind and value before any state move; parcial names remaining work.
- Advice: Specify each task from its milestone: a concrete `goal` naming the deliverable (no template or stage-label suffix), a `criterion`, the `path` to its owner doc, and an `evidence` pointer with kind (command|anchor|state) and value. Require evidence before a state move. `remains` is folded into `criterion`: it names what is still missing on a `parcial` task and never moves state by itself. Sweep template debt back through this procedure.
- Inputs: a milestone (hito), its stage, section and dependency context, and pendiente or parcial tasks
- Outputs: spec-driven tasks with a concrete goal, criterion, owner path and machine-readable evidence pointer
- Branches: goal · criterion · path · evidence
- Gates: jsony: no template goal on hecha/parcial; criterion and evidence {kind, value} before a state move; parcial names remaining work; sweep findings fixed through this procedure; no `test` field reintroduced

<a id="proc-03"></a>

### PROC-03 — Decide
- Checker: jsony
- Mode: advisory
- Standard: https://flove.org/development/INDEX.md
- Definition of done: Every live task has an advisory impact class (`direct` · `simple` · `branched` · `complex` · `structuring`) with a score and a question depth; the class is orthogonal to effort, changes no stage or state, and is filterable in Tracker and mirrored in common.json.
- Advice: Classify from the declared graph: `structuring` when the owner is a canonical schema/envelope/route/index; otherwise keyed by the open-hito unlock `u` — `complex` when u ≥ 3, `branched` when u = 2, `simple` when u = 1, `direct` when u = 0. The `impact` branch also holds an `impact_override` + `impact_reason` tune; the gate keeps the override and shows the reason. In the `options` branch, offer A/B/C solutions with ★ on the owner default; the `questions` branch only points to questy-manager and never owns its question design. Ask 0, 1 or 3 questions, the last as a questy-manager batch. Hard-register a new dependency only after the answer, in `depends_on` with `impact_reason`; no new envelope and no flag outside the row. The five classes are task metadata only; tasky reads them here. Advisory `profile`: [`development/AGENTS.md#decision-rules`](https://flove.org/development/AGENTS.md#decision-rules); the broader root profile is a pending.
- Inputs: hito and task `depends_on` graph, the open-hito set, owner paths, the `Decision:` clause and any `impact_override` on the task
- Outputs: a class and score per task in tasky and common.json, the `Dependencias / Dependencies` filter in Tracker (keyed `impact`), and an A/B/C solution batch for the tasks that need a decision
- Branches: impact · options · questions · profile
- Gates: jsony: `impact` is one of the five canonical classes in Tracker and common.json; `tasky.py weight` / `options` read the same projection; no stage or state changed by the classification
  Every ★ recommendation states its reason and its con in the same line (questy ★ rule); `options` prints both, and the survey never offers a bare default.

<a id="proc-04"></a>

### PROC-04 — Order
- Checker: jsony
- Mode: advisory
- Standard: https://flove.org/development/INDEX.md
- Definition of done: A recommended order exists for every stage, every candidate shows its `u` unlock count, changes no stage or state, records loops and C6 exceptions, defers dependientes to easier or lower-stage prerequisites, asks about C6 tasks separately, and never blocks the queue.
- Advice: Advisory only, and only over tasks already specified by PROC-02. Let `u` be the number of **open hitos that depend on this hito** (open-hito unlock); `rank` sorts by `u` descending and rewindows the window, `effort` sorts tasks by their OWN effort easiest (1) → easy (2) → medium (3) → hard (4) → hardest (5), then stable ids, within stages 1–5 (seed · infant · mature · grown · full). A task that depends on an easier or lower-stage prerequisite never outranks it: work the prerequisite first (`PREREQ:` in `tasky.py next`/`show`). `dependencies` folds `prereq` and the task-level `depends_on` graph; `exceptions` folds C6 and loops. A C6 dependiente leaves the normal queue and is reported and asked about separately with `tasky.py contradictions` and `tasky.py questy`; loops warn and continue. `tasky.py next`, `easy`, `rewindow` and `show` print `u=`. Never block.
- Inputs: the specified task queue with stage, effort, hito- and task-level depends_on graph, and the open-hito set
- Outputs: a recommended order for every stage that changes no stage and no state, printing the exact sort key
- Branches: rank · effort · dependencies · exceptions
- Gates: recommendation only: check prerequisites before starting, defer to easier or lower-stage prerequisites, ask about C6 tasks separately, record loops, never block the queue

<a id="proc-05"></a>

### PROC-05 — Foundation
- Checker: jsony
- Mode: gate
- Standard: https://flove.org/development/standards/data/content/json.md
- Definition of done: jsony validates envelopes and routing; no envelope lacks an owner; validaty contract checks pass on the page before any depth work begins.
- Advice: Validate schema, routing, contract and tables against their owners before a checkout is shared or depth work begins; never redefine them here. `schema` covers both envelopes → [`data/content/json.md`](https://flove.org/development/standards/data/content/json.md) and [`schemas.md#development-workflow-schemas`](https://flove.org/development/standards/data/schemas/schemas.md#development-workflow-schemas); `routing` → [`tools/apps/routing.json`](https://flove.org/tools/apps/routing.json); `contract` → [`contract.md#the-floor`](https://flove.org/contract.md#the-floor); `tables` → [`apps.md#app-types`](https://flove.org/development/standards/frontend/apps/apps.md#app-types). jsony owns envelope/routing validation; validaty owns the contract checks (a11y, privacy, structure, mobile, i18n).
- Inputs: routing.json and flove-fields envelopes; a new or edited page before depth work
- Outputs: validated envelopes and a page cleared for depth work
- Branches: schema · routing · contract · tables
- Gates: jsony: envelopes and routing validate; validaty: the contract checks pass before polish

<a id="proc-06"></a>

### PROC-06 — Build
- Checker: optimizy
- Mode: advisory
- Standard: https://flove.org/development/standards/frontend/frontend.md#1318-stages-3-minimum-4-function-5-craft
- Definition of done: optimizy advice is recorded for the deliverable that closes a level in any development stage (seed · infant · mature · grown · full) or accomplishes a milestone; no new standard detail was added.
- Advice: Implement the deliverable in its one owner doc, then run optimizy per deliverable and its section, including stage and milestone closures; it advises execution, not new standard detail. `levels` folds the cumulative minimum, function and craft tiers; `quality` is the optimizy advice applied to the deliverable; `closure` records that advice at a stage or milestone boundary, never a state change. A skill or canonical-name edit runs PROC-08 at that point. The 1–5 ladder is owned by §13.18, `stage` and hito accomplishment by INDEX.md.
- Inputs: a deliverable, page or section closing a level in any development stage or accomplishing a milestone
- Outputs: per-deliverable optimizy advice applied
- Branches: implement · levels · quality · closure
- Gates: optimizy: advice recorded without new standard detail

<a id="proc-07"></a>

### PROC-07 — Verify
- Checker: jsony
- Mode: gate
- Standard: https://flove.org/development/standards/frontend/frontend.md#1312-export-share-contract-summary-model-portrait-json
- Definition of done: jsony roundtrip returns identical rows from JSON to HTML card to import; the projection rebuild is green and the gate list in §3 passes.
- Advice: Save, share and import must return the same portrait. Edit the chain and the PROC blocks first, then rebuild `common.json` and the embedded Tracker block; never hand-edit a projection. `roundtrip` and `snapshot` (which folds `moves`) are equality checks; `projections` rebuilds from the parser and `gates` runs the gate list in §3. A skill or canonical-name edit runs PROC-08 at that point.
- Inputs: flove-portrait/1 JSON, the HTML card, and a rebuilt projection set
- Outputs: the same portrait after save, share and import, plus synced projections
- Branches: roundtrip · snapshot · projections · gates
- Gates: jsony: roundtrip returns identical rows; projection rebuild green; §3 gate list passes

<a id="proc-08"></a>

### PROC-08 — Record
- Checker: skilly
- Mode: gate
- Standard: https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01
- Definition of done: skilly.py exits 0, warnings are resolved or explained, and the skills map is synced in README.md.
- Advice: After editing a skill, run skilly once and sync the map in README.md. Canonical names go to `AGENTS.md#canonical-values`, never synonyms; `docs` names what exists. Names recorded during PROC-06 or PROC-07 are synced there at that point, not deferred to the end of the run.
- Inputs: an edited skill, a canonical name and its SKILL.md
- Outputs: skilly result, the synced skills map and canonical names
- Branches: skills · docs · names · vocabulary
- Gates: skilly: 0 errors; warnings resolved or explained in the report; map synced in README.md

<a id="proc-09"></a>

### PROC-09 — Close
- Checker: jsony
- Mode: gate
- Standard: https://flove.org/development/INDEX.md
- Definition of done: common.json matches milestones.json, Tracker --check is green, the live count sits inside the `taskSet.queuePolicy` band, and the window review has a date and reviewer.
- Advice: All numbers come from `taskSet.queuePolicy`, never from prose here; the ceiling is not the target. Below `replenishBelow`, specify new tasks in the 1 seed + 3 infant + 3 mature (+1 generalist) shape until the queue approaches `recommendedMax`; never exceed `hardCap`, keeping `headroom` free. Keep about `activeWindow` tasks fully specified with owner and evidence; `review` records the weekly date in activeWindow.reviewed and the reviewer in activeWindow.reviewedBy. The `archive` branch holds the cap and the drawer: a `state` move is only a verified done transition into the Tracker archive section, and the cap never grows by accumulation — a new hito needs an achieved hito archived or merged first. `reopen` is task-level closed-hito reopen, drilled read-only by `check-restore.py`; release-level restore belongs to PROC-10.
  History: the 2026-11-21 owner decision raised the ceiling twice (1,455 → 1,492 → 1,559) in `archive/old/plans/2026-11-21-app-database-stages.md` §4.8.3; the 2026-11-26 decision set the 2,000 ceiling and kept the 1,400 target, with `tracker-25.3c` owning the trim back to it.
- Inputs: the live and archived counts in Tracker / common.json, taskSet.queuePolicy and the Tracker archive section
- Outputs: new specified tasks up to recommendedMax, a reviewed window with date and reviewer, and updated live/archive counts
- Branches: state · archive · reopen · review
- Gates: jsony: common.json matches milestones.json; build-tracker.py --check green; live count between replenishBelow and hardCap after closure; window review recorded

<a id="proc-10"></a>

### PROC-10 — Release
- Checker: scripty
- Mode: gate
- Standard: https://flove.org/development/standards/backend/scripts/scripts.md#script-quality-gate
- Definition of done: the release script (`publish-web.sh`) passes scripty, released paths are exactly the changed paths, and the `backup` / `restore` branches are drillable.
- Advice: `tools/dev/` owns the release procedure; `script` follows `publish-web.sh`, and `check-distro.sh` lives in `tools/apps/v1/`. Release only after PROC-07. `artifacts` folds the web, zip and APK outputs — they are artifacts, not new procedures; keep `backup` and `restore` as the final branches (`backy`, `check-restore.py`), since a restore is meaningful only after a release exists. `restore` is release-level recovery; the task-level reopen drill stays in PROC-09. No commit or push unless asked.
- Inputs: a verified deliverable, the changed paths and the release script
- Outputs: released web/zip/APK artifacts and a restorable local snapshot
- Branches: script · artifacts · backup · restore
- Gates: scripty: script quality gate passes; check-distro.sh green; no commit/push without an explicit ask

## 3. Process detail

### Growth rules

1. A new function goes into the nearest existing branch; it never becomes a new primary, never changes a `#proc-nn` anchor, and never adds a fifth branch without an explicit decision that rewrites the chain and the blocks together.
2. Tracker-style rule 2 → PROC-01, rule 5 → PROC-05, rule 4 → PROC-06, rule 3 → PROC-08, rule 10 → PROC-10. Each fact has one executable home in §2 and one short principle in §1; the two link to each other instead of repeating each other.
3. A branch may grow sub-branches; if one becomes big enough to need its own owner, split it only by an explicit decision to add a primary — never by silently renumbering.
4. Projections (`common.json`, the embedded Tracker block, the Resume snapshot) are rebuilt from §2, never hand-edited. A `procedures` key in `milestones.json` is a gate error.

<a id="sync"></a>

### Gate list (PROC-07 gates)

```sh
python3 tools/dev/tasks/build-tracker.py --build
python3 tools/dev/tasks/build-tracker.py --check
python3 tools/dev/tasks/build-common.py --check   # register + narrative counts
python3 tools/dev/checks/jsony.py --no-write
python3 tools/dev/tasks/check-restore.py
python3 tools/dev/checks/check-routing.py
python3 tools/dev/checks/check-app-metadata.py --check
python3 tools/dev/checks/page-resolve.py --check
python3 tools/dev/checks/check-docs-manifest.py --check
python3 tools/dev/checks/check-archive.py --check
python3 tools/dev/checks/check-plan-tray.py --check
python3 tools/dev/checks/check-content.py --check
python3 tools/dev/checks/check-archived-paths.py --check
python3 tools/dev/checks/check-links.py --check
python3 tools/dev/checks/check-launcher-parity.py
python3 tools/dev/checks/check-page-status.py --check
```

**Skill gates** are run by their owning step, not by the script list above:
PROC-05 `validaty` for the contract check, PROC-06 `optimizy` for quality and
closure, PROC-08 `skilly` for skills and names, PROC-10 `scripty` for the release
script. Each is recorded in that step's `Gates:` field.

Safety rules, including no commit/push, live in
[`AGENTS.md#work-style-rules`](https://flove.org/AGENTS.md#work-style-rules).


<a id="canonical-values"></a>

## 4. Canonical values (parsed feeds)

Only the four feeds the vocabulary snapshot parses live here; every other rule
lives in its PROC block or owner.

| Topic | Rule | Gate / tool |
|---|---|---|
| Effort ladder | `easiest` · `easy` · `medium` · `hard` · `hardest` (1–5); Spanish names are display-only, never data. Colour is effort, not state — chip colours and `✓` are owned in [frontend.md#effort-chips](https://flove.org/development/standards/frontend/frontend.md#effort-chips). | `tasky.py easy`; `next --do` |
| Axes | `effort` (difficulty) and `stage` (hito maturity) are the two axes. `level`, `degree`, `nivel`, `grado` are display synonyms for `effort`; `phase` / `fase` for `stage`. Frontend 1–5 is a view of stages (§13.18). | — |
| Impact | `direct` · `simple` · `branched` · `complex` · `structuring` set question depth only, never effort (PROC-03). | `tasky.py weight` |
| Evidence | `kind`: `command` · `anchor` · `state`; `value` is command + result, `file#anchor` or rendered state (PROC-02). | `jsony.py` |

## 5. Free work without a loaded skill

Routine task work needs no skill in context:

```bash
python3 tools/dev/tasks/tasky.py next          # PROC-04 order
python3 tools/dev/tasks/tasky.py easy          # easiest count + batches
python3 tools/dev/tasks/tasky.py show <id>     # hito, criterion, owner
python3 tools/dev/tasks/tasky.py procedure     # §2 from the parser
python3 tools/dev/tasks/tasky.py check         # four register gates
```

Load `tasky` only for a cold-queue pick, a state move, a procedure edit or a red
gate. `tasky.py card` prints the same loop as a short prompt.

<a id="decision-rules"></a>

## 6. Decision preferences (advisory)

Advisory: it changes what is recommended, not whether a question is asked. Only
a domain named in `delegated` removes a question; rules are applied per case,
not uniformly (Q015). The root
[`AGENTS.md#decision-preferences`](https://flove.org/AGENTS.md#decision-preferences)
routes here for the current development-oriented profile; the broader root
profile is `AGENTS01` in
[`tasks/pendings.md`](https://flove.org/development/tasks/pendings.md). No script
parses this table.

**Source:** questy focus=preferences · Q004–Q030 · 2026-11-21
**Former home:** `development/decision-rules.json` (`flove-decision-rules/1`); this is the single home of the current profile.

### Rules

| ID | Domain | Hat / lens | Choice | Reason | Con |
|---|---|---|---|---|---|
| Q004 | privacy_vs_convenience | red / why | Privacy holds; accept the extra steps | you keep control of what leaves your machine | more friction; some features feel slower |
| Q005 | risk | black / fatal | Silent data loss is the feared failure | silent loss corrupts trust without warning | favours slower, redundant designs |
| Q006 | priority | yellow / what-for | Durability over capability | it should still work without you maintaining it | less appetite for frequent rewrites |
| Q007 | scope | green / experimental | Small and finished over bigger and open | you get something you can use and judge | features you wanted may be cut |
| Q008 | architecture_order | blue / how | Hold the no-db order firmly; no db until the core is solid | your stated focus: consolidate no-db first, add a minimal db as overlayer | a handy db shortcut gets refused |
| Q009 | autonomy | red / who | Do it and report after, for ready tasks with no open decision | matches judgment-calls-only | you see it once it is done |
| Q010 | speed_vs_audit | white / what-for | Auditability over speed | slower, but you can check what happened | things take longer |
| Q011 | tie_break | yellow / experimental | The reversible option; keep the most options open | consistent with small-and-finished and no-db-first | can look indecisive |
| Q012 | always_ask | blue / who | Anything that changes what data is kept or where it lives | follows the privacy answer | you stop on every storage/db step |
| Q013 | offline_bias | blue / when | Partial answer now from what is on the device | matches small-and-finished and full-offline | you may decide on incomplete information |
| Q014 | data_recovery | black / fatal | Keep an automatic local recovery copy | silent loss is your feared failure and the copy stays on your machine | more data and state to manage |
| Q015 | consistency | yellow / fine | Judge each case on its own | nuance | unpredictable, more questions |
| Q016 | sharing | red / who | Private by default; share only when you say so | follows your privacy answer | fewer people benefit |
| Q017 | explanation | yellow / why | Explain the human consequence briefly, so you can judge next time | builds your own ability to decide | a few extra lines |
| Q019 | tidiness | green / how | Leave the imperfect owner; note it | stability of existing links | untidy mapping persists |
| Q020 | proactive_maintenance | blue / when | Only run backups and maintenance when asked | follows P7 and your control preference | no safety net if you forget |
| Q021 | authority | white / what | Follow your preference; flag the doc drift | personal fit | docs diverge |
| Q022 | adjacent_work | green / how | Do the safe part, list the rest | matches AGENTS 11.2 and small-and-finished | adjacent items wait |
| Q023 | ambiguity | black / fatal | Ask when the choice changes what you get; assume for reversible details | control where it matters | some questions remain |
| Q024 | safety_edges | blue / who | Credentials, sw.js and commit/push — the full AGENTS 9 list | already standing rules | more stops |
| Q025 | review_cadence | yellow / how many | One batch of about 10 tasks, then review | tighter feedback | more interruptions |
| Q026 | rank_vs_focus | white / what | Your stated focus wins; report the deviation | the rank does not know your priorities; follows Q008 | advisory order gets ignored |
| Q027 | reopen | green / when | Reopen only if it changes data, safety or architecture order; otherwise hold and flag | follows Q012, Q024 and Q008 | wrong decisions persist in small matters |
| Q028 | community | red / who | Owner-controlled; open it only when you ask | matches private-by-default and the Marc-only option | less community growth |
| Q029 | deferral | yellow / when | Defer it and record why; do not guess | matches the defer pattern and Q023 | open items accumulate |
| Q030 | dependencies | blue / what | Self-contained, even if heavier | matches privacy, offline and no-db answers | more local weight |

### Open item

- **Q018** · `error_bias` — skipped — intermediate options offered (55-58), no choice made (ref: `development/tasks/pendings.md Hot`)

### Delegated — no question

- ready tasks with no open decision — do it and report after (Q009)

### Always ask

- changes to what data is kept or where it lives (Q012)
- credentials, sw.js and commit/push (Q024)
