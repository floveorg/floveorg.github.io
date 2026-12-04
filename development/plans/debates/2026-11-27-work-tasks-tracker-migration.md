---
status: draft
section: tasks
created: 2026-11-27
also: [development/index.html, development/tasks/milestones.json, development/tasks/common.json, tools/dev/tasks/build-work-tracker.py, development/AGENTS.md, development/standards/tasks/tasks.md, development/standards/vocabulary.md, development/pages.json]
---

# Work / Tasks / Tracker — migration plan (deep conflict check)

Draft. **No code changed.** This plan covers the vocabulary/ID/data migration needed to remove `Work` as a confusing term while preserving meaning, and to clarify `Tasks` vs `Tracker` vs `Docs/Home` surfaces.

## Why this exists

- 1A Hecho/Archive split is already drafted: `Archived => Done`; `Done != Archived`; Done is a task state, Archive is a container for done tasks. See [2026-11-25-hecho-vs-archive.md](./2026-11-25-hecho-vs-archive.md).
- `Work` is currently overloaded: it means task UI, task matrix/register, task moves, task standard, docs/work taxonomy, script names, DOM/CSS/JS ids, storage keys, and sometimes the combined Plans+Tasks planning surface.
- User direction: **work normally means tasks, but sometimes groups plans and tasks so there it means tracker**. `register` should be replaced by `tasks` where possible to avoid confusion. `Plans/Tasks/Community` subsections stay.

## Current meanings (inventory snapshot)

| Current term | Actual meaning | Evidence (precise) |
|---|---|---|
| `Work` home subtab | Task surface inside Home views | `development/index.html:1531` `<button ... data-webpanel="work" id="hometab-work" ...>Work</button>`; `:1540` `#home-work` |
| `Docs · Plan and Work` | Combined Plan+Tasks docs panels | `development/index.html:84366,84399` |
| `#work-tracker`, `.work-*` ids/classes | Task matrix/register/archive UI implementation | `development/index.html` CSS/DOM/JS: `work-tracker`, `work-drawer`, `work-archive`, `work-view`, `work-tabs`, `work-filter-*`, etc. |
| `Work tracker — custom mirror...` | JS comment for task register rendering | `development/index.html:87181-87210` |
| `MOVE_KEY='flove-work-moves-v1'` / `DONE` local moves | Browser-local task moves | `development/index.html:87244-87260`; export `flove-tasks-moves/1` at `:88131` |
| `build-work-tracker.py` | Task register builder/check/apply-moves | `tools/dev/tasks/build-work-tracker.py`; ~1362 refs repo-wide |
| `# Work` | Tasks standard page title | `development/standards/tasks/tasks.md:17` |
| `docs/work`, `#work-work-*`, `html_place: ["#work-tracker"]` | Task/register taxonomy and anchors | `development/pages.json`, `development/standards/tasks/tasks.md`, plans |
| `taskSet.doneAction` / `moves_inbox` | Task move/archive behavior | `development/tasks/milestones.json` taskSet (`moves_inbox: development/tasks/tasks-moves.json`, `archive_reasons.closed_hito`) |
| `Plans / Tasks / Community` | Tracker subsections (keep) | `development/index.html` embedded tasks-data sections; `development/tasks/milestones.json` section `tracker` has subsections `plans`, `tasks`, `community` |
| `Home views` | Container holding Plan/Work tabs | `development/index.html:1529` `aria-label="Home views"` |
| `Docs` | Documentation domain/section, and also “Docs · ...” labels | `development/pages.json` `"title": "Docs"`; many `Docs · Plan/Map/...` labels in index |

## Target glossary (proposed)

| Concept | Preferred term | Avoid | Notes |
|---|---|---|---|
| Task records/items | **tasks** | work items, register rows/items where avoidable | “register” -> “tasks” in UI/prose where possible. |
| Task UI surface (old Home Work tab) | **Tasks** | Work | User-facing tab label. |
| Combined Plans+Tasks planning surface | **Tracker** | Work | Only where it really groups plans+tasks/planning. Do not collide with existing `tracker` top-level slug unless explicitly mapped. |
| Existing `tracker` section slug/tab in data | **tracker** (slug) / `Tracker` label | renaming slug casually | Keep slug stable unless D2/H0 maps it; it already contains Plans/Tasks/Community subsections. |
| Task matrix/table view | **Tasks table** / **task matrix** | Work tracker, register | Prefer “tasks table” or “tasks matrix”; avoid “register”. |
| Done task state | **Done** (`state:"done"`) | Hecha, work-done | 1A model. |
| Container for done tasks | **Archive** | Archived as state | 1A model. |
| Task move/export/import payload | **task moves** | work moves, work-done | LocalStorage/export/schema should say task-moves. |
| Milestone closure reason | **closed_milestone** | closed_hito | Read-compat needed. |
| Documentation domain | **Docs** | Tracker | Keep Docs as docs domain unless D2 explicitly remaps. |
| Landing container | **Home** | Tracker | Keep Home as container unless D2 explicitly remaps. |

## Open decisions (must lock before execution)

| ID | Decision | Options | Recommendation | Why blocking |
|---|---|---|---|---|
| D1 | Meaning split for `Work` | A: Work-as-tasks->Tasks, Work-as-plans+tasks->Tracker. B: all Work->Tasks, Tracker only for explicit combined view. C: all Work->Tracker. | **B** | A blind rename breaks meaning. |
| D2 | **Docs/Home -> Tracker mapping** | A: rename visible Docs/Home labels to Tracker. B: keep Docs=docs domain, Home=container; only fix Work naming. C: exact per-surface mapping supplied by owner. | **C required** | Current Docs is a real domain; Home is a container; top-level `tracker` already exists. This is the main conflict. |
| D3 | Scope | A: labels only. B: labels+ids/css/js. C: full migration with compat. | **C staged** | A/B leaves semantic debt in code/data. |
| D4 | Compat policy | A: hard break. B: one-cycle compat (old keys/schemas/anchors/shims). C: long compat. | **B** | Browser-local moves, old hashes, old exports, old commands. |
| D5 | `build-work-tracker.py` rename | A: hard rename. B: new canonical script + shim. | **B** | ~1362 refs; shim is safer. Shim is compat, not canonical. |
| D6 | Archive invariant vs existing data | A: migrate archived `pendiente`->`done` with audit. B: grandfather legacy archived `pendiente`, enforce for new moves. C: split archive/legacy backlog. | **Product decision** | Current `tasks_archive`: 690 `pendiente`, 182 `hecha`. Blocks 1A enforcement. |
| D7 | Move key/schema/file | A: `flove:task-moves/v2` + `flove:task-moves/2`, keep `tasks-moves.json`. B: also rename file. C: tracker-named. | **A** | Payload is task moves; avoid `work` and `done`; keep file stable unless needed. |
| D8 | Old Work tab label | **Tasks** tab; “task matrix/table” in prose; avoid “register”. | **Tasks** | User clarified: keep Plans/Tasks/Community; replace “register” by “tasks” where possible. |

## Precise substitution candidates (review before any edit)

> These are **candidates**, not approved replacements. Each needs D2/D6 classification.

### 1) Home subtab / panel (user-facing + ids)

```html
<!-- NOW -->
<nav class="subtabs home-tabs" role="tablist" aria-label="Home views">
  <button ... data-webpanel="plan" id="hometab-plan" aria-controls="home-plan" ...>Plan</button>
  <button ... data-webpanel="work" id="hometab-work" aria-controls="home-work" ...>Work</button>
</nav>
...
<div data-webpanel-content="work" id="home-work" hidden>
```

```html
<!-- CANDIDATE -->
<nav class="subtabs home-tabs" role="tablist" aria-label="Home views">
  <button ... data-webpanel="plan" id="hometab-plan" aria-controls="home-plan" ...>Plan</button>
  <button ... data-webpanel="tasks" id="hometab-tasks" aria-controls="home-tasks" ...>Tasks</button>
</nav>
...
<div data-webpanel-content="tasks" id="home-tasks" hidden>
```

- **Conflict:** changing ids breaks JS/CSS/hash/links. Needs alias/compat mapping and full DOM/CSS/JS update.
- **D2 check:** “Home views” label stays `Home views` unless owner says Home means Tracker.

### 2) Combined Plan+Work copy

```html
<!-- NOW: development/index.html:84366 -->
Docs · Plan and Work are the canonical surface...
Los paneles Plan y Work de Docs son la superficie canónica...
```

```text
CANDIDATE A: Docs · Plan and Tasks are the canonical surface...
CANDIDATE B: Docs · Tracker is the canonical surface...   (ONLY if D2 says combined Plans+Tasks = Tracker)
```

- **Conflict:** D2. “Docs” is also a domain name. Don’t rename Docs unless explicitly mapped.

### 3) Task matrix/archive UI labels (register -> tasks)

```html
<!-- NOW: development/index.html:84321 -->
<span class="work-summary-label">Register rows / Filas del registro</span>

<!-- NOW: development/index.html:84325 -->
Archive · archived + closed-hito tasks / Archivo · archivadas e hitos cerrados
```

```html
<!-- CANDIDATE -->
<span class="tasks-summary-label">Tasks / Tareas</span>  <!-- or "Task rows" only if needed -->
Archive · archived + closed-milestone tasks / Archivo · tareas archivadas e hitos cerrados
```

- **Conflict:** current archive label mixes “archived” as state and Archive as container; 1A requires Done vs Archive split. Also `closed-hito` -> `closed_milestone`.
- **Register removal:** prefer plain “Tasks”/“Tareas”, not “Task register”.

### 4) Task action buttons / move copy

```html
<!-- NOW -->
Export moves / Exportar movimientos  (title Export tasks-moves.json)
Undo local moves / Deshacer movimientos locales
Archive button in task row: Archivar / Archive
```

```text
CANDIDATE
Export task moves / Exportar movimientos de tareas
Undo local task moves / Deshacer movimientos locales de tareas
Mark done / Marcar hecha   (state)  OR  Done / Hecha
Move to archive / Mover al archivo  (container action, only for Done tasks)
```

- **Conflict:** 1A says Archive action only for Done items. Current button says “Archive” on live tasks and stores local DONE. Need explicit two-step or renamed single-step semantics; schema v2 must represent move kind.

### 5) JS/storage/move schema

```js
// NOW: development/index.html
var MOVE_KEY='flove-work-moves-v1';
...
var patch={schema:'flove-tasks-moves/1',generated_at:new Date().toISOString(), ...};
a.download='tasks-moves.json';
```

```js
// CANDIDATE
var MOVE_KEY='flove:task-moves/v2';
var LEGACY_MOVE_KEYS=['flove-work-moves-v1']; // read-compat during B window
...
var patch={schema:'flove:task-moves/2', ...}; // accept legacy flove-tasks-moves/1 on import/apply
a.download='tasks-moves.json'; // keep file name stable unless D7 says rename
```

- **Conflict:** any key/schema bump breaks existing browser-local moves and exported patches unless compat is implemented. D4/D7 lock required.

### 6) Standards/procedure/taxonomy

```md
<!-- NOW: development/standards/tasks/tasks.md -->
# Work
...
html_place: ["#work-tracker"]
read_next: ["#work-work-02", ...]
```

```md
<!-- CANDIDATE -->
# Tasks
...
html_place: ["#tasks-table"]  (or keep alias to #work-tracker during compat)
read_next: ["#tasks-02", ...]  (needs anchor migration map)
```

- **Conflict:** many inbound anchors/links; `pages.json` field ids like `docs/work::docs/work`; generated/read-next tooling may depend on old anchors. Needs alias map and scripted update.

### 7) Builder/check script names

```text
NOW: tools/dev/tasks/build-work-tracker.py
CANDIDATE: tools/dev/tasks/build-task-register.py  (or build-tasks.py) + compat shim build-work-tracker.py
```

- **Conflict:** 1362 refs; AGENTS/skills/checks/CI/docs all call it. Do not hard-rename without shim and full sweep.
- **Note:** user asked to avoid “register” where possible; script/file name can be `build-tasks.py` / `tasks-builder.py` if you want stronger cleanup, but weigh churn.

### 8) Docs/Home “mean tracker now” (D2 - do not guess)

```text
NOW examples:
- "Home views" (aria-label)
- "Docs · Plan and Work..."
- pages.json: "title": "Docs"
- main nav / docs sections / home container

CANDIDATE: NEEDS OWNER MAP
```

- **Conflict:** `Docs` is currently a documentation domain; `Home` is a landing container; `tracker` already exists as a top-level slug. Renaming them all to “Tracker” would collapse different concepts.

## Deep conflict check (plan + stages)

| Conflict | Affects | Severity | Resolution |
|---|---|---:|---|
| **Docs/Home/Tracker meaning collision** | D2, Stage 1/4 | High | Require explicit owner surface map before any Docs/Home/Tracker rename. |
| **`tracker` slug already exists** | data/nav/anchors | High | Keep top-level `tracker` slug stable unless intentionally redesigned with aliases. |
| **“Everywhere” vs compat aliases/shims** | D4/D5, Stage 3/6 | High | Rule: canonical names replaced everywhere; legacy kept only in compat/migration/deprecation/test fixtures; remove in Stage 6. |
| **1A invariant vs archived `pendiente` rows** | D6, Stage 2/4 | High | Lock D6 first. `tasks_archive` currently 690 pendiente + 182 hecha. No silent enforcement. |
| **Data rename before code compat** | Stage 2 | High | Land compat-read in code/generators/UI/checks, then migrate data, then rebuild, then tighten. Same gate window. |
| **`Archive` button means move, but 1A needs Done state** | UI, schema v2 | High | Define move kinds: `mark_done`, `move_to_archive`, or explicit combined action with new name. Archive action only for Done items. |
| **LocalStorage/export schema bump** | D4/D7 | Med | Version bump + read old key/schema + write new; test old exports. |
| **`docs/work` ids/anchors everywhere** | pages.json, read_next, plans, checks | Med | Scripted migration + alias/redirect/check; update generators. |
| **Generated files hand-edited** | common.json, embedded index block, vocab HTML | Med | Edit sources/generators only; rebuild. |
| **Archive/historical docs churn** | `development/archive/**` | Med | Exclude immutable archives from global rename; scope grep. |
| **Overbroad `work` grep** | all stages | Med | Use word-boundary/semantic patterns; manual classification for ambiguous hits. |
| **`register` removal overreach** | prose/UI | Med | Replace `register` by `tasks` only where it means task list/rows; keep “register” if it means canonical data authority in technical docs, unless owner wants that renamed too. |

## Staged migration (with human checks)

### Stage 0 - Inventory and classification (no edits)
- Build a table of all `Work`, `Home`, `Docs`, `Tracker`, `register` occurrences by meaning: `task-state`, `task-record`, `task-matrix-ui`, `task-moves`, `combined-plans+tasks-tracker`, `docs-domain`, `home-container`, `tracker-slug`, `generated`, `historical`.
- Include ids/anchors/classes/storage keys/schema ids/script names/file names.
- Output: migration matrix CSV/MD; no code change.

**H0 - mandatory human check:** approve D1-D8 and the exact Docs/Home/Tracker surface map. No renames before this.

### Stage 1 - Glossary and policy lock (draft docs only)
- Draft vocabulary/AGENTS/standards updates for Tasks/Done/Archive/task moves/Tracker.
- Define compat rule: “canonical replaced everywhere; legacy only in compat/migration/deprecation/tests; remove Stage 6”.
- Define D6 archive-invariant handling and D7 move schema/key names.
- Define grep scope/exclusions (exclude `development/archive/**` unless required).

**H1 - human check:** lock glossary, D6, compat window, and scope.

### Stage 2 - Data/schema compat + migration
- Add compat readers in builder/UI/checks for old+new task states (`hecha/done`), reasons (`closed_hito/closed_milestone`), move schema/key.
- Migrate canonical register data per D6; update `taskSet` fields (`doneAction`, move inbox naming/text as decided).
- Bump move schema/key to v2; accept legacy import/apply.
- Rebuild generated projections (`common.json`, embedded tasks block); run task/register gates.

**H2 - human check:** verify counts, archived-row handling, old move import, localStorage migration, no broken UI.

### Stage 3 - IDs/scripts/anchors with compat
- Rename DOM/CSS/JS ids/classes from `work-*` to `tasks-*`/`task-*` as mapped; add alias/redirects for old hashes where needed.
- Introduce canonical builder script name; keep `build-work-tracker.py` shim. Update AGENTS/skills/checks/docs refs.
- Migrate `docs/work`/`#work-work-*`/`#work-tracker` with alias map.
- Keep `tracker` top-level slug unless D2 explicitly changes it.

**H3 - human check:** grep gates for stale primary refs; old hash/command compat smoke.

### Stage 4 - UI/nav copy pass
- Apply D2-approved labels: Home tab Work->Tasks; combined Plans+Tasks copy->Tracker or Plan and Tasks as approved.
- Replace “register” by “tasks” in UI/prose where possible.
- Implement Done/Archive split UI: Done visibility filter, Archive container/action only for Done items, EN-first labels.
- Keep Plans/Tasks/Community subsections unchanged.

**H4 - human check:** browser smoke/screenshots, bilingual labels, Done/Archive behavior, no confusion between Plans section and Tasks section.

### Stage 5 - Regenerate, scoped stale-ref sweep, full gates
- Rebuild all generated artifacts.
- Run scoped stale-ref checks (word-boundary + specific keys/ids/schemas/paths). Exclude immutable archives.
- Full gate set: build/check, common check, jsony, page-resolve, links, plan-tray, docs-manifest, archive, content, archived-paths, page-status as applicable.

**H5 - human check:** gates green; only intentional compat refs remain.

### Stage 6 - Compat removal (later)
- After compat window: remove old localStorage/schema/anchor/shim compatibility.
- Only with explicit H6 approval.

## Validation commands (when implementation starts)

```sh
python3 tools/dev/tasks/build-work-tracker.py --build   # or new canonical name + shim
python3 tools/dev/tasks/build-work-tracker.py --check
python3 tools/dev/tasks/build-common.py --check
python3 tools/dev/checks/jsony.py --no-write
python3 tools/dev/tasks/check-restore.py
python3 tools/dev/checks/page-resolve.py --check
python3 tools/dev/checks/check-docs-manifest.py --check
python3 tools/dev/checks/check-plan-tray.py --check
python3 tools/dev/checks/check-links.py --check
python3 tools/dev/checks/check-archive.py --check
python3 tools/dev/checks/check-archived-paths.py --check
```

## Planning notes

- Do not commit/push.
- Do not hand-edit generated projections/embedded blocks.
- Do not rewrite immutable `development/archive/**` history unless required by a tool contract.
- The D2 Docs/Home/Tracker map is the main unresolved conflict; resolve it before Stage 4.
