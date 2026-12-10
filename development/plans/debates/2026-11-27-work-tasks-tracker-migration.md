---
status: done
section: tasks
created: 2026-11-27
updated: 2026-12-06
also: [development/index.html, development/tasks/milestones.json, development/tasks/common.json, development/pages.json, development/standards/tasks/tasks.md, tools/dev/tasks/build-work-tracker.py, tools/dev/checks/jsony.py, development/AGENTS.md, README.md]
---

# Work → Tasks / Tracker — spec-driven migration plan

**State:** spec locked 2026-12-06 · execution **complete** 2026-12-06 — S0–S10 done; compat kept only as the two data-safety fallbacks in §10.
**Owner:** you. **Executor:** the agent. **Fact owners:** the files in §4.5.
**Direction:** full clean (labels, ids, anchors, catalog, script, move key) —
when two full-clean routes exist, take the **safer one**, i.e. the one that keeps
old references working until the compat window closes.

<a id="method"></a>
## 0 · Method

Spec-driven (SDD): the spec is locked first, then each step moves one layer.
The renaming is **expand → verify → contract** — new names land beside the old
ones, and the old ones are removed in a later, separately checked step. Nothing
is ever half-renamed between checkpoints.

| Rule | Meaning |
|---|---|
| R1 | One step = one goal, one change set, one verification, one checkpoint. |
| R2 | No step starts before the previous checkpoint is signed in §11. |
| R3 | Expand first (aliases, new names), contract later (remove old), never both in one step. |
| R4 | A red gate, a count drift or an unexpected file in the diff stops the run; revert the step, do not patch forward. |
| R5 | Generated files (`common.json`, the index `tasks-data` block, the vocab addon) are rebuilt, never hand-edited. |
| R6 | No commit, push or release without an explicit ask. |
| R7 | Full clean, safest route: prefer the option that keeps old references resolvable (alias → rename → remove). |
| R8 | Baseline reds are recorded in S0; from S1 on a gate may not grow past its baseline (absolute green for the gates that were green). |

**Evidence pack sent at every checkpoint:** `git diff --stat` · a `-U0` excerpt
(≤30 lines) · the step's verify commands and their output · two screenshots
(desktop 1280, mobile 420) for UI steps · counts before/after · one explicit
question: *“S<n> OK?”*. On your `OK` I write the date and evidence into §11 and
continue; on `stop` I revert the step and report.

## 1 · Objective

Retire `Work` as the ambiguous term for the task surface, without changing
behaviour, data or history: the surface becomes **Tasks** (the task UI) inside
the **Tracker** (what groups Plans and Tasks), `Docs` stays the documentation
site, and every old link, id and move keeps working through the compat window.

Measured outcome: zero `Work` labels **and** ids, one Tracker hierarchy, the same
counts, the same local moves, green gates — no second patch round afterwards.

## 2 · Success criteria

| ID | Criterion | Verified by |
|---|---|---|
| AC1 | No user-visible `Work` label or `work-*` id on the app surface, except the documented compat aliases. | §8 grep report |
| AC2 | `/docs/` menu link label and `docs/` paths unchanged. | screenshot + `grep pages.json` |
| AC3 | `tasks.md` is titled **Tasks**, `topic: tracker`; the catalog has `tracker/plans`, `tracker/tasks`, `tracker/community` with the same counts. | `check-docs-manifest`, catalog table |
| AC4 | Old references resolve through the alias window: `#work-tracker`, `#work-work-*`, `work.md#…`, old task ids. | hash + id matrix |
| AC5 | Local moves survive: `flove-work-moves-v1` is read, `flove:task-moves/v2` is written; old and new patches import. | browser smoke |
| AC6 | Projections match their sources (`common.json`, index data, vocab addon). | `--check` green |
| AC7 | The full gate list (§8) is green. | CI-shaped run |
| AC8 | Counts unchanged: **1566 live**, **872 archived** (690 `pendiente`, 182 `hecha`). | count command |
| AC9 | `register` files and prose untouched; only the task row label reads `Tasks`. | diff review |
| AC10 | The only remaining `work` hits are the documented compat list. | sweep output |
| AC11 | Zero dangling id references: every `milestone_id`, `depends_on`, anchor and move id resolves. | id resolver |

## 3 · Scope

**In scope:** the task surface label, the Home container, the Docs surface copy
and cards, the page title/topic, the catalog rows, the DOM/CSS/JS ids, the anchor
scheme, the 195 task ids, the builder script name, the local-move key,
projections and prose.

**Out of scope (locked):**
- `register` files and prose (`register_projection.py`, `register-path-inventory.json`, “the live register”) — C6.
- The `/docs/` menu link label and `docs/` paths — C1.
- App-chrome Home (`.flove-home`, apps' Home buttons) — C2.
- `development/archive/**` history and the `port-ledger.json` historical slugs.
- Task states, the archive invariant and `closed_hito` → `closed_milestone` (1A track, blocked by D6).

<a id="spec"></a>
## 4 · Locked spec

### 4.1 Terms

| Concept | Term | Avoid |
|---|---|---|
| Task items and their UI | **Tasks** | Work |
| Surface grouping Plans + Tasks (+ Community) | **Tracker** | Work |
| Documentation site | **Docs** | Tracker |
| Done task state | **Done** (`state:"done"`) | Hecha |
| Container for done tasks | **Archive** | Archived as state |

### 4.2 Decisions

| ID | Choice | Status |
|---|---|---|
| D1 | `Work`-as-tasks → Tasks; `Work`-as-plans+tasks → Tracker. | locked |
| D2 | Docs surface + Home container → Tracker; `/docs/` link and `docs/` paths stay Docs. | locked |
| D3 | Scope: full clean (labels + ids + ids-in-data), staged. | closed by C9 |
| D4 | Compat: one window (aliases, shim, legacy key read, old ids), removed in S10. | recommended, open |
| D5 | `build-work-tracker.py` → `build-tracker.py` + compat shim. | recommended, open |
| D6 | 1A archive invariant (690 archived `pendiente`). | **blocker, open** — 1A track only |
| D7 | Move key `flove:task-moves/v2`, schema `flove:task-moves/2`, keep `tasks-moves.json`. | recommended, open |
| D8 | Tab label `Tasks`; never “register” as a row label. | locked |
| D9 | **Full clean ids:** `work-01…work-25` → `tracker-01…tracker-25` — **195 unique ids** (93 live task ids + 79 archived + 23 live hito ids), anchors `#tracker-NN`, old ids resolvable until S10. | **locked 2026-12-06** |
| D12 | Catalog rows follow C5; page copy follows C1. | locked |
| D13 | ~~register = Tracker~~ withdrawn — out of scope (C6). | withdrawn |

### 4.3 Conflict resolutions

| ID | Conflict | Resolution |
|---|---|---|
| C1 | Docs panels vs the `/docs/` site | Surface strings move to `Tracker · …`; `/docs/` link and `docs/` paths keep **Docs**. |
| C2 | Home container vs app-chrome Home | Container → `Tracker views` with `Plans`/`Tasks`; app chrome untouched. |
| C3 | Three surfaces naming Tracker | One hierarchy: Tracker → Plans / Tasks / Community; panels take the prefix, inner subsections stay bare. |
| C4 | Self-contradicting Guide copy | Delete “Docs & wiki: the detail that does not fit in the tracker.” |
| C5 | Catalog mix (`docs/map` is void 0/0, same file as `docs/plan`) | Collapse to `tracker/plans`, `tracker/tasks`, plus `tracker/community` parent (0/0); `community/*` rows stay the detail. |
| C6 | `register` two senses | Out of scope: files and prose keep `register`; only the row label follows D8. |
| C7 | Old ids/anchors/hashes | Update or remove with aliases; old `#work?` stays removed and gate-guarded. |
| C8 | Bilingual labels | `Tracker`/`Tracker`; `Plans`/`Planes`, `Map`/`Mapa`, `Tasks`/`Tareas`. |
| C9 | Labels-only vs full rename | Full clean in one staged window (D9 confirms ids too). |
| C10 | Generated projections | Sources only; rebuild. |

### 4.4 Surface map (execution reference)

**Strings (`development/index.html`)**

| Now | Target |
|---|---|
| `Work` tab (line 1568) | `Tasks` |
| `Plan` tab (line 1567) | `Plans` |
| `aria-label="Home views"` (1566) | `Tracker views` |
| `Docs · Plan and Work are the canonical surface…` (84474) | `Tracker · Plans and Tasks are the canonical surface…` |
| cards `Docs · maps` / `Docs · plan` | `Tracker · Plans` (map folded in) — tickets `NEW-DOCS-MAP` / `NEW-DOCS-PLAN` in `milestones.json` `new_tickets` |
| card `Docs · work register` | `Tracker · Tasks` — ticket `NEW-DOCS-WORK` |
| SVG model nodes `Plan` / `Work` | `Plans` / `Tracker` (the `Tasks` sub-label stays) |
| Guide phrase “Docs & wiki: the detail that does not fit in the tracker.” (1633-1634) | deleted |

**Catalog (`development/pages.json`, `flove-pages-manifest/1`)**

| Now | Counts | Target |
|---|---|---|
| `docs/plan::docs/plan` | 20 / 60 | `tracker/plans::tracker/plans` |
| `docs/plan::docs/map` | 0 / 0 — void | folded into `tracker/plans` |
| `docs/work::docs/work` | 23 / 130 | `tracker/tasks::tracker/tasks` |
| — | — | `tracker/community` (parent, 0/0) |

`field_map`: `tracker/plans` → `development/standards/plans/plans.md`;
`tracker/tasks` → `development/standards/tasks/tasks.md`; remove the `docs/map`
and `docs/plan` keys. `redirects` and `aliases` are empty today.

**Page (`development/standards/tasks/tasks.md`)**

`# Work` → `# Tasks`; `topic: work` → `topic: tracker`;
`html_place: ["#work-tracker"]` → `["#tracker-tasks"]` (only after S4);
anchors `#work-work-NN` → `#tracker-NN` (old kept as alias lines until S10).

**Ids, classes, anchors (`development/index.html`)**

| Now | Target |
|---|---|
| `nav.home-tabs`, `#home-plan`, `#home-work`, `hometab-*` | `nav.tracker-tabs`, `#tracker-plans`, `#tracker-tasks`, `trackertab-*` |
| `data-webpanel="plan"` / `"work"` | `"plans"` / `"tasks"` |
| 61 `.work-*` classes, 31 `id="work-…"` (130 unique tokens) | `tracker-*` / `tasks-*` (surface vs row) |
| `id="work-tracker"` (451 refs) | `id="tracker-tasks"` |
| `#work-work-NN` (17 `read_next` + 226 data refs + 32 stale `work.md#…`) | `#tracker-NN` |

**Task ids (data)**

| Now | Target | Scope |
|---|---|---|
| `work-01 … work-25.3c` | `tracker-01 … tracker-25.3c` | 93 live task ids + 23 live hito ids; suffix preserved |
| archived ids | same map | 79 archived ids |
| `milestone_id`, `depends_on[]` | updated in the same pass | 79 + 6 references |
| moves patches | old ids accepted via `LEGACY_TASK_IDS` | until S10 |
| prose refs | `AGENTS.md` 1 · `tasks.md` 36 · `measures.md` 1 · `channels.md` 2 · `plans/tasks/tasks.md` 1 | same step |

**Script and moves**

`tools/dev/tasks/build-work-tracker.py` → `build-tracker.py` + shim
(2031 refs: 444 `index.html`, 310 `milestones.json` `source`, 236 `common.json`).
`MOVE_KEY='flove-work-moves-v1'` → `flove:task-moves/v2` with a legacy read;
`flove-tasks-moves/1` → `flove:task-moves/2` accepted on import.

### 4.5 Inventory (measured 2026-12-06)

| Place | Meaning | Volume |
|---|---|---|
| `milestones.json` | live 1566 rows; archived 872 (690 `pendiente`, 182 `hecha`); 195 unique `work-*` ids (93 live tasks + 79 archived + 23 hitos); 46 rows sourced from `build-work-tracker.py` | authority |
| `common.json` | generated projection | 236 script refs · 870 id refs |
| `index.html` | task surface, Home tab, copy, cards, anchors | 451 `#work-tracker`, 61 classes, 31 ids, 690 id refs |
| `tasks.md` | page title, topic, `html_place`, 17 anchors | 48 lines · 36 id refs |
| `pages.json` | 3 docs rows + `field_map` | 31 rows |
| `build-work-tracker.py` | builder/checker/apply-moves | 2031 refs |
| `register-path-inventory.json` | generated snapshot (baseline 170cfee) | 611 id refs — regenerate or treat as historical |
| skills / README / AGENTS / community | prose | 5 skills · 10 README · 6 AGENTS · 2 community |
| `register*` | out of scope | — |

<a id="invariants"></a>
## 5 · Invariants

| ID | Invariant |
|---|---|
| INV1 | Counts do not drift: 1566 live, 872 archived, unless D6 says otherwise. |
| INV2 | No task id is reused or reassigned; the map is 1:1. |
| INV3 | Old links and old ids resolve until S10 (alias window). |
| INV4 | Generated files only change through their builders. |
| INV5 | `development/archive/**` and `port-ledger.json` historical slugs are never rewritten. |
| INV6 | `register` files and prose are untouched (C6). |
| INV7 | No data loss: local moves are read from the old key and old ids are mapped before writing v2. |
| INV8 | One step = one change set; no mixed steps. |
| INV9 | No commit/push/release without an explicit ask. |

<a id="steps"></a>
## 6 · Migration steps

> Each step lists: **Goal · Files · Do · Verify · Pass · Checkpoint · Rollback.**
> Do not start a step until its predecessor's checkpoint is signed in §11.

### S0 · Baseline freeze (read-only)

- **Goal:** freeze the numbers and the file set before anything moves.
- **Files:** none (read-only).
- **Do:** record `git rev-parse --short HEAD`, `git status --porcelain`, the four
  register gates (`python3 tools/dev/tasks/tasky.py check`) with their exact
  status, the counts (1566 / 872 / 690–182), the id totals (195 unique) and the
  reference counts in §4.5. Any gate already red is recorded as a **baseline red**
  with its message; it is not fixed inside this plan (R8).
- **Verify:** every number matches §4.5; each dirty file is listed and classified
  (target of a step / unrelated owner work).
- **Pass:** baseline table stored in §11 with gate statuses, reds named, and a
  decision for every dirty target file (commit, stash or leave until its step).
- **Checkpoint H0:** you confirm the baseline, the pre-existing reds and the
  plan for the dirty files (today: `apps/language/puzzy/onty/index.html` owned by
  the owner, `development/addons/vocabulary/index.html` rebuilt in S8).
- **Rollback:** none needed.

### S0a · Baseline repair (mechanical, builders only)

- **Goal:** remove the pre-existing procedures drift so S1 starts from a clean mirror.
- **Files:** `development/index.html` (embedded procedures block),
  `development/tasks/common.json`.
- **Do:** `python3 tools/dev/tasks/build-work-tracker.py --build` ·
  `python3 tools/dev/tasks/build-common.py --build`; no hand edits.
- **Verify:** both `--check` green · `git diff -U0` limited to the procedures
  block and the common mirror · counts unchanged.
- **Pass:** the two mirror gates are green; the remaining baseline reds (jsony,
  docs-manifest) stay recorded and do not grow.
- **Checkpoint H0a:** the diff excerpt + gate table; then S1.
- **Rollback:** `git checkout` the two files (the build is reproducible).

### S1 · Fix the stale evidence pointers (data only)

- **Goal:** the 32 live criteria that say `work.md#work-work-NN` point at
  `tasks.md#work-work-NN` (the page exists; the old file never did).
- **Files:** `development/tasks/milestones.json` (+ rebuild projections).
- **Do:** scripted replace of the bare `work.md#` prefix; keep the
  `#work-work-NN` anchors for now.
- **Verify:** `python3 tools/dev/tasks/build-work-tracker.py --build` ·
  `python3 tools/dev/tasks/build-common.py --check` ·
  `python3 tools/dev/checks/jsony.py --no-write` ·
  `grep -c "work\.md#" development/tasks/milestones.json` → `0`.
- **Pass:** gates green; counts unchanged; 32 strings changed, nothing else.
- **Checkpoint H1:** three-row diff sample + count table.
- **Rollback:** `git checkout -- development/tasks/milestones.json`, rebuild.

### S2 · Catalog collapse + page identity (docs/data)

- **Goal:** the catalog and the page say what the surface is.
- **Files:** `development/pages.json`, `development/standards/tasks/tasks.md`.
- **Do:** three rows (`tracker/plans`, `tracker/tasks`, `tracker/community`);
  `field_map` updated, `docs/map`/`docs/plan` removed; page `# Tasks`,
  `topic: tracker`. Keep `html_place: ["#work-tracker"]` until S4.
- **Verify:** `check-docs-manifest.py --check` · `page-resolve.py --check` ·
  `jsony.py --no-write` · a read of the three rows + counts.
- **Pass:** counts 20/60, 23/130, 0/0; no `docs/work` row; `/docs/` untouched.
- **Checkpoint H2:** old→new catalog table + page header diff.
- **Rollback:** `git checkout -- development/pages.json development/standards/tasks/tasks.md`.

### S3 · UI expand: surface strings + anchor aliases (old still works)

- **Goal:** the visible surface reads Tracker/Tasks while the old ids and
  anchors still resolve.
- **Files:** `development/index.html`, `development/standards/tasks/tasks.md`
  (alias anchor lines).
- **Do:** tabs `Plans`/`Tasks`; `Tracker views`; copy `Tracker · Plans and
  Tasks…`; card titles; **delete the C4 phrase**; add `#tracker-plans`,
  `#tracker-tasks` and `#tracker-NN` anchors beside the old ones.
- **Verify:** screenshots 1280/420, EN and ES; hash test: `#work-tracker`,
  `#work-work-02` and `#tracker-02` all land; no console errors.
- **Pass:** labels correct, old anchors still work, no removed id.
- **Checkpoint H3:** before/after screenshots + hash matrix.
- **Rollback:** `git checkout -- development/index.html`.

### S4 · UI contract: DOM ids and classes

- **Goal:** remove the old UI ids with a hash alias, so they cannot drift later.
- **Files:** `development/index.html`, `development/standards/tasks/tasks.md`.
- **Do:** `home-*`→`tracker-*`, `work-*`→`tracker-*`/`tasks-*`, `hometab-*`→
  `trackertab-*`, `data-webpanel` `plan`→`plans`; update CSS/JS; `#work-tracker`
  redirects to `#tracker-tasks`; set `html_place: ["#tracker-tasks"]`.
- **Verify:** `check-legacy-routes.py` · `check-links.py --check` · grep for old
  ids outside the alias map · screenshots + hash matrix again.
- **Pass:** zero old ids outside the alias block; every old link lands.
- **Checkpoint H4:** residual grep report + screenshots + hash matrix.
- **Rollback:** `git checkout` the two files.

### S5 · Data ids → `tracker-*` (the risky one, isolated)

- **Goal:** remove `work-*` from the data keys, full clean, with no dangling
  reference and no lost move.
- **Files:** `development/tasks/milestones.json` (195 ids + 79 `milestone_id` +
  6 `depends_on[]`), `tasks.md` (anchors + `read_next`), `AGENTS.md` (1 ref),
  `measures.md` (1), `channels.md` (2), `plans/tasks/tasks.md` (1),
  `jsony.py` + `tasky.py` (shared `LEGACY_TASK_IDS` map).
- **Do:** scripted map `work-NN` → `tracker-NN` (suffix preserved, `work-25.3d`
  → `tracker-25.3d`); apply to ids and every reference in the same pass; add the
  alias map so old ids still resolve in `tasky show` and in imported moves;
  switch data anchors to `tasks.md#tracker-NN` (old anchor lines stay).
- **Verify:** `jsony.py --no-write` · the id resolver (every `milestone_id`,
  `depends_on`, anchor and move id resolves) · `tasky.py show tracker-25.3d` ·
  `tasky.py show work-25.3d` via the alias · duplicate/orphan count = 0.
- **Pass:** 195 ids renamed 1:1; 0 dangling; 0 duplicates; counts unchanged.
- **Checkpoint H5:** old→new map (first/last 5), resolver output, `tasky` on old
  and new ids.
- **Rollback:** `git checkout` the data/docs files; the alias map is additive.

### S6 · Script rename + shim

- **Goal:** `build-tracker.py` is canonical; the old command still runs.
- **Files:** `tools/dev/tasks/` (rename + shim), `tasky.py`,
  `check-taxonomy.py`, `check-legacy-routes.py`, `AGENTS.md`, `README.md`,
  `tools/README.md`, 5 skills, `community.md` ×2, `milestones.json` sources.
- **Do:** copy → new name; shim delegates; sweep the 2031 refs in one pass.
- **Verify:** both commands give byte-identical `--check` output; grep matrix
  (old name only in the shim + compat docs).
- **Pass:** old command works, new command works, no ref lost.
- **Checkpoint H6:** `--check` diff, ref-count table.
- **Rollback:** restore the old name (the shim is the revert point).

### S7 · Moves + prose pass (D7)

- **Goal:** task-move naming and the remaining prose match, with no lost moves.
- **Files:** `index.html` (MOVE_KEY/export), `milestones.json` prose,
  `jsony.py`, `build-tracker.py`.
- **Do:** read `flove-work-moves-v1`, write `flove:task-moves/v2`; accept
  `flove-tasks-moves/1` and old ids on import; update prose that names “Work”.
- **Verify:** browser smoke — seed the old key with old ids, reload, moves
  appear; export and re-import both patch versions; `jsony.py --no-write`.
- **Pass:** no move lost; roundtrip identical rows.
- **Checkpoint H7:** smoke screenshots + both roundtrips.
- **Rollback:** v1 stays readable; revert the JS; the key is never deleted.

### S8 · Projection rebuild + full gates

- **Goal:** every generated artifact matches its source.
- **Files:** `common.json`, index `tasks-data`, vocab addon (via builders),
  `register-path-inventory.json` if it has a builder (else leave as historical).
- **Do:** `build-tracker.py --build` · `build-common.py --build` ·
  `check-vocab-snapshot.py --build` · the full gate list (§8).
- **Verify:** every gate prints OK; counts unchanged.
- **Pass:** AC6, AC7, AC8, AC11.
- **Checkpoint H8:** the gate table.
- **Rollback:** `git checkout` the generated files and rebuild.

### S9 · Stale sweep + residual list

- **Goal:** prove nothing was left behind.
- **Files:** the repo (word-boundary sweep, archive excluded).
- **Do:** sweep `Work`, `work-`, `work.md`, `docs/work`, `flove-work-moves-v1`,
  `build-work-tracker`, `work-NN`; classify each hit: compat / historical / bug.
- **Verify:** `check-links.py --check` · the id resolver · the sweep output.
- **Pass:** AC1 + AC10: only the documented compat list remains.
- **Checkpoint H9:** the residual list with one-line reasons.
- **Rollback:** none (fix-forward within the step).

### S10 · Compat removal (after the window)

- **Goal:** remove the aliases, the shim, the legacy key read and the id map.
- **Files:** `index.html` (hash aliases, `LEGACY_MOVE_KEYS`), `tools/dev/tasks/`
  (shim, `LEGACY_TASK_IDS`), `tasks.md` (old anchor lines),
  `check-legacy-routes.py` (guard update).
- **Do:** delete only after the agreed window; update the guards.
- **Verify:** full gate list; old links/ids are documented as gone.
- **Pass:** AC1–AC11 with no compat refs left.
- **Checkpoint H10:** final acceptance table signed.
- **Rollback:** the removal is a single commit-sized change set.

<a id="checkpoints"></a>
## 7 · Checkpoints

| H | After | You check | You answer |
|---|---|---|---|
| H0 | S0 | baseline counts, file set, gate table | OK / stop |
| H0a | S0a | procedures diff + gate table | OK / stop |
| H1 | S1 | 3-row diff, counts | OK / stop |
| H2 | S2 | catalog old→new, page header | OK / stop |
| H3 | S3 | screenshots, hash matrix, phrase deleted | OK / stop |
| H4 | S4 | residual grep, screenshots, hash matrix | OK / stop |
| H5 | S5 | id map, resolver, old/new `tasky show` | OK / stop |
| H6 | S6 | `--check` diff, ref counts | OK / stop |
| H7 | S7 | move smoke + both roundtrips | OK / stop |
| H8 | S8 | full gate table | OK / stop |
| H9 | S9 | residual list | OK / stop |
| H10 | S10 | acceptance table | close |

<a id="verify"></a>
## 8 · Verification matrix

| Step | Commands | Pass |
|---|---|---|
| S0 | `tasky.py check`; count script; `git status` | baseline matches §4.5 |
| S1 | `build-work-tracker --build`; `build-common --check`; `jsony --no-write`; grep | 0 stale `work.md#`; counts equal |
| S2 | `check-docs-manifest --check`; `page-resolve --check`; `jsony --no-write` | 3 rows; counts equal |
| S3 | browser screenshots; hash matrix | labels right; old + new hashes land |
| S4 | `check-legacy-routes`; `check-links --check`; grep | no old ids outside aliases |
| S5 | `jsony --no-write`; id resolver; `tasky show` old + new | 0 dangling, 0 duplicates |
| S6 | both `--check`; grep matrix | identical output |
| S7 | browser smoke; both roundtrips; `jsony --no-write` | no move lost |
| S8 | `build-tracker --build`; `build-common --build`; `check-vocab-snapshot --build` | projections match |
| S9 | word-boundary sweep; id resolver; `check-links --check` | only compat hits |
| S10 | full gate list | AC1–AC11 |

**Full gate list:** `build-tracker.py --build` / `--check` ·
`build-common.py --check` · `jsony.py --no-write` · `check-restore.py` ·
`check-routing.py` · `page-resolve.py --check` · `check-docs-manifest.py --check`
· `check-archive.py --check` · `check-plan-tray.py --check` ·
`check-content.py --check` · `check-archived-paths.py --check` ·
`check-links.py --check` · `check-page-status.py --check`.

<a id="rollback"></a>
## 9 · Rollback

| Layer | Revert |
|---|---|
| Data strings | `git checkout -- development/tasks/milestones.json` → rebuild |
| Catalog / page | `git checkout -- development/pages.json development/standards/tasks/tasks.md` |
| UI | `git checkout -- development/index.html` (alias block keeps old links alive) |
| Data ids | `git checkout` the data/docs files; the alias map is additive |
| Script | restore the old filename; the shim is the swap point |
| Moves | the legacy key is never deleted in S7; revert the JS |
| Projections | checkout + rebuild from sources |

<a id="compat"></a>
## 10 · Compat window and removal

**Closed 2026-12-06 (S10, safe split).** Removed: the `#work-tracker` alias
element, the 17 `work-tracker-NN` anchor lines and the `build-work-tracker.py`
shim. Kept on purpose, as data-safety fallbacks: the `flove-work-moves-v1`
read (no local move is ever lost) and `resolve_task_id` (old ids and old
exported patches still resolve). `flove-tasks-moves/1` stays accepted on import.
The legacy `#work?` hash route remains removed and gate-guarded.

### Stable restore point (2026-12-06)

| Piece | Where |
|---|---|
| Commit | `0191db49` |
| Tag | `stable-premigration-work-vocab-2026-12-06` (annotated, pushed to Gitea) |
| Local snapshot | `~/Documents/flove-stable/2026-12-06-premigration-work-vocab/` — `flove-source-0191db49.tar.gz` + `.sha256` + `MANIFEST.md` + `RESTORE.md` |
| Revert | `git reset --hard stable-premigration-work-vocab-2026-12-06`, then the two mirror checks |

Every step below is measured against this point; a rejected checkpoint reverts
to it.

<a id="ledger"></a>
## 11 · Status ledger

| Step | Status | Date | Evidence |
|---|---|---|---|
| S0 Baseline | done 2026-12-06 — HEAD a560cb4a · live 1566 · archived 872 (690/182) · 9 gates green, 4 red recorded | 2026-12-06 | see text |
| S0a Baseline repair | done 2026-12-06 — procedures mirror rebuilt · commit 0191db49 | 2026-12-06 | see text |
| S1 Pointers | done 2026-12-06 — 32 work.md# → tasks.md# · commit 9511da4a | 2026-12-06 | see text |
| S2 Catalog | done 2026-12-06 — tracker/plans + tracker/tasks + tracker/community · commit 51cf9c1e | 2026-12-06 | see text |
| S3 UI expand | done 2026-12-06 — Plans/Tasks, Tracker views, copy, C4 removed, anchors · commit 31f6bff8 | 2026-12-06 | see text |
| S4 UI contract | done 2026-12-06 — work-*/home-* → tracker-* · html_place · commit e874b834 | 2026-12-06 | see text |
| S5 Data ids | done 2026-12-06 — 195 ids → tracker-* + legacy map · commit 29dd5327 | 2026-12-06 | see text |
| S6 Script | done 2026-12-06 — build-tracker.py + shim · 1032 refs · commit 587c622e | 2026-12-06 | see text |
| S7 Moves | done 2026-12-06 — flove:task-moves/v2 + legacy read + prose · commit d721bfd7 | 2026-12-06 | see text |
| S8 Rebuild | done 2026-12-06 — projections + vocab snapshot · full gates · commit 75e3048a | 2026-12-06 | see text |
| S9 Sweep | done 2026-12-06 — 59 docs/skills/comments, check-ui-shell fix, ticket ids · this commit | 2026-12-06 | see text |
| S10 Compat removal | done 2026-12-06 — alias anchors + shim removed; legacy move read + id map kept | 2026-12-06 | this commit |

<a id="open"></a>
## 12 · Open items

**Baseline reds (S0, 2026-12-06, HEAD `a560cb4a`)** — pre-existing, not caused by
this plan; R8 applies (no growth).

| Gate | Message | Class |
|---|---|---|
| `build-work-tracker.py --check` | embedded procedures differ from AGENTS.md | fixable in S0a |
| `build-common.py --check` | procedures differs from the register | fixable in S0a |
| `jsony.py --no-write` | critical=11 (portrait surface 9, common.json drift 2) | app exports — owner/onty |
| `check-docs-manifest.py --check` | sidebar missing standing book: `contract.md` | docs nav |

Everything else is green: `check-vocab-snapshot`, `check-restore`,
`check-routing` (5 warnings), `page-resolve`, `check-archive`, `check-plan-tray`,
`check-content`, `check-archived-paths`, `check-links`, `check-page-status`.

| ID | Item | Blocks |
|---|---|---|
| D4 | compat window length | S10 |
| D5 | final script name (`build-tracker.py`) | S6 |
| D6 | archive invariant (690 `pendiente`) | 1A track, not this rename |
| D7 | `flove:task-moves/v2` | S7 |

<a id="risks"></a>
## 13 · Risks

| Risk | Trigger | Mitigation | Step |
|---|---|---|---|
| Old links break mid-flight | ids changed before aliases | expand first (S3), contract later (S4/S5) | S3–S5 |
| Id map breaks a reference | one-pass rename misses a field | resolver + duplicate/orphan check + old-id aliases | S5 |
| Local moves lost | key/id renamed without a read | read v1 before writing v2; old ids mapped; smoke test | S7 |
| Count drift | data touched in a sweep | diff limited to strings/ids; count check each step | all |
| Projection drift | edit generated file | builders only (R5) | S8 |
| Ref loss in the script rename | 2031 refs | shim + scripted sweep + grep matrix | S6 |
| Archive churn | global `work` sweep | exclude `development/archive/**` and `port-ledger.json` | S9 |
| Overbroad grep | `workflow`, `network`, `worker` false positives | word-boundary + identifier patterns | S9 |
| Half-renamed catalog | only the tasks row moved | three-row collapse in one step | S2 |
