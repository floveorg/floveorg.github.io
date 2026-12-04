---
status: draft
section: tasks
created: 2026-11-25
also: [development/index.html, development/tasks/milestones.json, tools/dev/tasks/build-work-tracker.py, development/AGENTS.md]
---

# Hecho vs Archivo — active register, visibility, and lightening

Draft captured from planning conversation. Not implemented; no canonical gate/projection changes made.

## Core definitions

- **Hecho / Done / Completed**: same state. Criterion met.
- **Live/Open**: not Hecho. Always visible in active views.
- **Archive**: categorized, consultable holding area for Hecho items removed from active UI flow. Not a big opaque external dump; not part of normal planning UI. Easy to find by section/category when relevant. Git/Gitea/backups remain deep recovery.
- **Invariant**: `Archived => Hecho`. `Hecho != Archived`.

## UI / filter semantics

- **Plans**: `Hechos / Done` checkbox filter. Live/open always visible; checkbox shows/hides Hecho milestones (`state=on`). Default can be decided; filter is visibility only.
- **Tasks**: rename current `Archivadas / Archived` filter/label to `Hechas / Done`. Controls visibility of done tasks (`hecha` / local done), never hides live/open.
- **Archive action/category**: reserve `Archivar / Archive` for moving a **Hecho** item out of active register into Archive category. Archive is a secondary category of Done items, not a completion state.

## Active register rule

- **Active register = live/open + Hecho (recently relevant)**.
- Checkbox implements it: unchecked = focus on live/open; checked = live/open + Hecho. Live/open never filtered out by this control.
- "Recently relevant" initially means Hecho but not archived. Add age/review rule later only if noise grows.

## Relevance and move rules

|  | Tasks (hard) | Milestones (soft) |
|---|---|---|
| Default after Hecho | Briefly visible under Hecho filter | Visible under Hecho filter; technically reopenable |
| Keep in active register | Parent milestone still active, done in current review window, or pinned/referenced by open work | May spawn tasks/submilestones; recent achievement; useful reference; complexity may reopen it |
| Archive candidate | Hecho + parent milestone closed/reviewed + no open dependents/blockers + not pinned | Hecho + no expected follow-up + outcome captured by implemented standard/code/doc + cold by explicit review decision |
| Move rule | **Hard**: review/action moves candidates out of active task UI into Archive category | **Soft**: explicit compaction only; never auto-forced. Reopen/create submilestone moves it back |
| Consultability | In Archive by section/milestone/category, out of task list | In Archive by section/category, easy to surface; can remain as achieved reference |

Simple trigger proposal: at milestone/section review, archive Hecho tasks whose parent is closed and have no open dependents. Milestones archive only by explicit compact/archive decision.

## Scores / achievement

- **Active score** is secondary/lightweight: counts items in active register scope. Archived-done items move out and do not count, so scores stay short/focused.
- **Hecho milestones kept active** count as achieved in section/global %. They are visible full achievements and can propose more tasks.
- **New submilestones** are created open (0% done) and added to active scope, decreasing % until done.
- **Archived milestones** excluded from active score. Optional separate historical achievement count may be computed from Archive later, but should not bloat main plan UI.

## Archive shape (light, consultable)

- **Not**: one big external file outside workflow.
- **Yes**: categorized Archive, same taxonomy (section/subsection/milestone), consultable on demand.
- Possible forms: `development/tasks/archive/<section>.json|md` or one indexed archive register split by category; UI shows only in Archive view, collapsed/searchable, not in active Plans/Tasks.
- Tombstone minimum when useful: `id, title, done date, section/milestone, owner/standard link, reason/commit`. Detailed payload only if not covered elsewhere.
- If implemented standard/code is sufficient authority, compact aggressively; git/gitea/backups cover recovery.

## Implications if implemented later

- Update PROC-09 and `taskSet.queuePolicy` semantics around archive/replenish.
- Update `build-work-tracker.py` archive projection/checks, `common.json`, and Work UI labels/behavior.
- Distinguish Hecho visibility filter from Archive move action in Plans and Tasks.
- Keep `--build/--check` green; sync AGENTS/projections.