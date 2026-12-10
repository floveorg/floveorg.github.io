---
status: draft
section: tasks
created: 2026-12-05
also: [development/plans/debates/2026-12-05-sdd-export-reference.md, development/AGENTS.md, development/tasks/milestones.json, development/plans/conflicts.md, development/standards/frontend/frontend.md]
---

# SDD export vs flove workflow — analysis and the 10% to keep

> **Draft, not an owner.** This note analyses the external SDD kit stored in [2026-12-05-sdd-export-reference.md](./2026-12-05-sdd-export-reference.md). No canonical rule, gate or projection was changed. Promote only if the owner accepts a concrete change.

## 1. Verdict

`export.md` is an SDD and evidence kit for a performance-sensitive inference
engine. Its value is not its folder tree; it is the discipline:

> A result without declared conditions, a gate and a reproducible command is an
> anecdote, not a result.

Flove already has the operating skeleton: [`AGENTS.md`](https://flove.org/AGENTS.md),
[`contract.md`](https://flove.org/contract.md),
[`development/INDEX.md`](https://flove.org/development/INDEX.md), PROC-01–10,
`tasky`, `jsony`, `validaty`, and the task register. The lesson is to harden the
existing owners, not to import a second system.

The concrete flove case: a tree link written as `../../apps/...` resolved to
`file:///home/kdeneon/Documents/apps/psychosocial/economy/dealy/index.html`. The link
“existed” and the browser “opened” something, but the effective target was
wrong. In `export.md` terms that is a silent fallback and an invalid run.

## 2. Head-to-head comparison

Each row is a 100-point split for flove's actual workflow. It is a judgment, not
a measured benchmark.

| # | Field | export.md | flove | Winner | Why |
|---:|---|---:|---:|---|---|
| 1 | Constitution / single source of truth | 45% | 55% | Flove | Export has a clean L0–L6 chain, but it is heavier; flove already has `AGENTS.md`, `contract.md`, `INDEX.md` and PROC as live owners |
| 2 | Spec before build | 60% | 40% | Export | Export's L1/L2 templates force goal, non-goals, gate and evidence; flove's PROC-02 is lighter and often compressed |
| 3 | Task model and queue | 35% | 65% | Flove | `tasky`, `milestones.json`, `common.json` and the active window are more actionable than experiment IDs |
| 4 | Evidence model | 70% | 30% | Export | Manifest, hashes, raw runs, validity and provenance are much stronger; flove uses lightweight evidence pointers |
| 5 | Quality gates | 60% | 40% | Export | Export defines blocking quality/performance gates; flove has many structural gates but less measurement |
| 6 | Reproducibility | 75% | 25% | Export | Frozen config, environment, hashes and exact argv beat flove's page checks |
| 7 | Performance measurement rigor | 90% | 10% | Export | Paired AB/BA, CI95, sustained windows and thermal control are central; flove does not need or do this |
| 8 | Static-web relevance | 10% | 90% | Flove | Export is an inference-engine kit; flove is static HTML, routing and app pages |
| 9 | Offline / privacy fit | 35% | 65% | Flove | Export's raw/public split helps, but flove is offline and privacy-first by design |
| 10 | Context economy | 25% | 75% | Flove | Flove has an explicit context budget and “read the smallest unit” rule; export is a long document with many templates |
| 11 | Automation / tooling integration | 45% | 55% | Flove | Export has schemas and CI, but flove's `tasky`, `jsony`, `validaty` and checks are wired to the real repo |
| 12 | Naming and IDs | 65% | 35% | Export | Export is stricter on dates, units, decisions and campaign IDs; flove has vocabulary but less unit discipline |
| 13 | Documentation maintenance | 55% | 45% | Export | Export has a clear hierarchy and update table; flove's docs are large and can drift |
| 14 | Decision history | 70% | 30% | Export | Append-only `DECISIONS.md` is explicit; flove has `conflicts.md` and plans but no single decision register |
| 15 | Failure preservation | 70% | 30% | Export | Export explicitly archives rejected runs; flove archives but less consistently |
| 16 | Release / reversibility | 55% | 45% | Export | Export's same-binary control is stronger; flove has `backy`, restore and additive routing |
| 17 | Onboarding / readability | 40% | 60% | Flove | Flove has routing and context budget; export is long and domain-specific |
| 18 | Flexibility / adaptability | 30% | 70% | Flove | Export is a kit to adapt; flove is already the living workflow |
| 19 | Maintenance cost | 25% | 75% | Flove | Export adds many files and a second system; flove already runs |
| 20 | Bureaucracy risk | 20% | 80% | Flove | Export is document-heavy; flove is leaner for small tasks |
| 21 | Multi-app / catalogue fit | 10% | 90% | Flove | Export has no app catalogue; flove owns `routing.json`, app types and launchers |
| 22 | Accessibility / mobile / i18n | 20% | 80% | Flove | Export does not address them; flove has `validaty` and frontend standards |
| 23 | Test breadth | 75% | 25% | Export | Export covers unit, fixture, operator, model, integration, performance and regression; flove covers page, contract, link and projection |
| 24 | Real-data discipline | 45% | 55% | Flove | Both forbid invented data; flove's `N/A` / `missing` rule is more direct for its JSON |
| 25 | Speed of daily use | 30% | 70% | Flove | `tasky`, `questy` and PROC are faster for small tasks; export's ceremony is heavy |
| 26 | Security / secret handling | 55% | 45% | Export | Export explicitly says sanitize paths, hostnames and secrets; flove also forbids credentials but less formally |

**Summary.** export.md wins 12 of 26 fields (46.2%); flove wins 14 of 26
(53.8%). Average split: export 46.7%, flove 53.3%. In its own domain each is
near 90–95%; the split above is for flove's actual workflow.

## 3. The 10% worth taking

| # | Take | Static-app translation | Where it belongs | Con |
|---:|---|---|---|---|
| 1 | Evidence before state | No `hecha` or `parcial` without a real evidence pointer | [PROC-02](https://flove.org/development/AGENTS.md#proc-02), [PROC-09](https://flove.org/development/AGENTS.md#proc-09), [milestones.json](https://flove.org/development/tasks/milestones.json) | Slows closure; links rot; easy to paste a command without its result |
| 2 | “What does not count as success” | Declare the shortcuts: only `file://`, one browser, one viewport, one language, one smoke load, one app row | Task `criterion`; standing rule in [frontend.md](https://flove.org/development/standards/frontend/frontend.md) | Long checklists; duplicates gates; can block a one-line copy fix |
| 3 | Preflight that blocks | Serve over HTTP when needed; routing row; `page-resolve`; `check-links`; projections; `sw.js` if releasing | Existing [PROC-07 gate list](https://flove.org/development/AGENTS.md#sync), `validaty`, `jsony` | Gate list is already long; some checks need a server |
| 4 | Silent fallback = invalid run | A page that only “works” through the wrong local path, cached data, `file://` or a missing locale is a failed test | Task evidence and [PROC-07](https://flove.org/development/AGENTS.md#proc-07) | Forces declared conditions; can turn small fixes into debugging |
| 5 | Paired before/after | Same page, viewport, theme, language and data; screenshot or Lighthouse under identical conditions | Task evidence; [experience.md](https://flove.org/development/standards/frontend/experience/experience.md) if it becomes a standard | Time; small pages are noisy; not every change is measurable |
| 6 | Raw vs committed evidence | Raw output in `/tmp` or locally; commit only the reproducible command and a pointer/hash | Task `evidence`; optional report in `development/archive/` | Raw evidence is not retained; future audits depend on the summary |
| 7 | Preserve failures and rejections | Record rejected ideas and failed attempts with date, reason and link | Owning plan; [conflicts.md](https://flove.org/development/plans/conflicts.md); `development/archive/` | Archive bloat; stale rejected ideas resurface |
| 8 | One variable per task or batch | Keep copy, refactor, routing and visual redesign separate where possible; explain if coupled | Task rows and [PROC-06](https://flove.org/development/AGENTS.md#proc-06) | More tasks/commits; slower when changes are genuinely coupled |
| 9 | Two independent oracles | Check both the source of truth (routing/vocabulary/task register) and the rendered page; two viewports for layout | [PROC-05](https://flove.org/development/AGENTS.md#proc-05), [PROC-07](https://flove.org/development/AGENTS.md#proc-07), `validaty` | Double work; browser matrix is costly |
| 10 | Reversible promotion | Additive routing; keep a redirect or old entry; back up before release; know the return path | [routing.json](https://flove.org/tools/apps/routing.json), `404.html` MAP, [PROC-10](https://flove.org/development/AGENTS.md#proc-10), `backy` | Dead files and redirects to maintain; not every change can be reverted |

If only three are adopted: **1 → 2 → 4**. They catch the most common flove
failure: a change that looks done, opens locally, and still points to the wrong
thing.

## 4. What not to import, and where it must not go

| # | Do not include | Why / con | Where it must not go |
|---:|---|---|---|
| 1 | `docs/SDD.md`, `docs/sdd/`, `docs/evidence/`, `docs/archive/` as a parallel system | Creates a second constitution and a second documentation tree | Flove root; use `AGENTS.md`, `contract.md`, `development/INDEX.md`, plans and `development/archive/` |
| 2 | `docs/ESTADO_ACTUAL.md`, `docs/INDICE_DOCUMENTACION.md`, `docs/DECISIONS.md` | Duplicates `README.md`, `INDEX.md`, plan pages and `conflicts.md`; the copies drift | New root `docs/`; state in the existing index/README, decisions in the owning plan + `conflicts.md` |
| 3 | `configs/`, `experiments/`, `schemas/campaign.schema.json`, `run.schema.json`, `workspace/` | Fits a compiled benchmark engine, not a static app repo; adds empty structure | Flove root; if benchmarking, keep raw data outside the repo |
| 4 | tok/s, PPL, KL, logits, GPU preflight, thermals, paired benchmark protocol | Irrelevant to flove's pages and app catalogue; makes normal tasks look invalid | Frontend/development standards; do not add to `frontend.md`, `apps.md` or PROC blocks |
| 5 | A second task system, state JSON or gate runner | Two task stores or gate lists will disagree | `development/tasks/`, `tools/dev/checks/`, `tools/dev/tasks/`; extend the existing owners |
| 6 | Raw logs, weights, secrets, personal paths | Bloats the repo and leaks private data | The repo; keep raw files local, commit only the sanitized pointer |
| 7 | Export IDs and units (`D##`, `M#`, `cmp-<hash>`, `pp/tg`, `tok/s`) | Flove already has task/hito IDs, stage names and vocabulary; mixing systems creates ambiguity | `vocabulary.md`, `vocabulary.html#agents`, task data |
| 8 | Copying `export.md` into `standards/` or linking it as a canonical process | It is an external performance-SDD kit, not a flove standard | Not in `standards/`; keep it in `plans/debates/` or `development/archive/` as a historical reference |

If text is copied from the reference, keep its **Apache-2.0** attribution; do
not paste it into a canonical flove standard as original work.

## 5. Where the useful parts belong

| If the lesson is… | Safe owner |
|---|---|
| A rule for every task | [`AGENTS.md#work-style-rules`](https://flove.org/AGENTS.md#work-style-rules) — only if genuinely global |
| Process detail, gate or state rule | [`development/AGENTS.md`](https://flove.org/development/AGENTS.md) PROC-01–10 |
| Task goal, criterion or evidence | [`milestones.json`](https://flove.org/development/tasks/milestones.json); `common.json` is generated |
| Standing page/UX rule | [`frontend.md`](https://flove.org/development/standards/frontend/frontend.md), [`apps.md`](https://flove.org/development/standards/frontend/apps/apps.md) |
| Canonical name | [`vocabulary.md`](https://flove.org/development/standards/vocabulary.md), `vocabulary.html#agents` |
| Decision or conflict | Owning plan + [`conflicts.md`](https://flove.org/development/plans/conflicts.md) |
| Rejected/historical result | `development/archive/` — marked historical, linked to the current owner |
| Skill-specific rule | The relevant `SKILL.md`; skills standard at [`skills.md#skill-skills-01`](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01) |

## 6. Status

Draft only. No canonical rule, gate, task state or projection changed. The next
step, if accepted, is a single pilot task: apply items 1–2 to one page or app
task and record the evidence in `milestones.json`; do not create a new folder
tree.
