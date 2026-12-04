---
status: draft
section: ai/skills
created: 2026-11-29
also: [development/standards/data/ai/skills/questy-manager/SKILL.md, development/AGENTS.md]
---

<a id="questy-manager-level5"></a>

# Level 5 — full tracker plan

> **Child plan.** The level's operating rules live in
> [`questy-manager/SKILL.md`](https://flove.org/development/standards/data/ai/skills/questy-manager/SKILL.md#questy-manager).
> This page plans level 5 **well before** it is run: it is the only owner for
> the level-5 sequencing and for the four reference families below.

Levels 1–4 are cheap and reversible; level 5 is not. It adds the full tracker
on top of level 4 (register → projections → Work surface → tasky), and it
needs much editing once a register is recovered. Decide its shape here first,
then let the manager form offer it as the accumulative top level.

## Sequence — planned before the run

| Phase | Deliverable | Gate |
|---|---|---|
| 0 · Rules | Read AGENTS.md owners; freeze the level-5 definition | No new rule invented here |
| 1 · Register | Recover `milestones.json`; verify `check-restore.py` | 7 restore tasks clean |
| 2 · Projections | Rebuild `common.json` + embedded Work block | `build-work-tracker.py --check`, `build-common.py --check` |
| 3 · Work + tasky | Work surface, `tasky.py`, `pendings.md` / `tasks-moves.json` | `tasky.py check` green |
| 4 · Gates | PROC-01–10 gate list, queue policy | Full gate list green, 0 errors |
| 5 · Release | Web/zip/APK artifacts and a restorable snapshot | `scripty` + `check-distro.sh` green |

Never start a later phase with an earlier gate red. A level-5 run is announced
as *applied on recommendation — pending user confirmation* until phase 4 is
green.

<a id="level5-agents-md"></a>

## AGENTS.md

- Root [`AGENTS.md`](https://flove.org/AGENTS.md) owns routing, the operating
  rules and the decision profile — including rule 2 (duplicates) and the
  "no commit/push unless asked" safety line.
- [`development/AGENTS.md`](https://flove.org/development/AGENTS.md) owns the
  ten PROC blocks, the queue policy and the gate list. Level 5 follows that
  chain; it never adds a fifth branch or a `procedures` key to the register.
- Canonical names come from
  [`vocabulary.html#agents`](https://flove.org/development/standards/vocabulary.html#agents),
  never from a synonym invented in this plan.

<a id="level5-mds"></a>

## mds

- Register and evidence: `development/tasks/milestones.json` (owner of hitos /
  tasks), `development/tasks/pendings.md`, `development/tasks/measures.md`.
- Working documents created by the Context tree: `questy-agents.md`
  (preferences), `questy-pending.md` (skips), `conflicts.md` (danger zone),
  `decisions.md` (decision log — the name that replaced `proposals.md`),
  `archive.md` (past-resolved).
- Standards and plans stay single-owner: a fact is stated once in
  `development/standards/`, and this page links to it rather than copying it.

<a id="level5-distros"></a>

## distros

- Web: [`publish-web.sh`](https://flove.org/tools/dev/publish/publish-web.sh)
  publishes the changed paths; PROC-10 is the release owner.
- Zip and APK: [`updaty`](https://flove.org/development/standards/data/ai/skills/updaty/SKILL.md)
  and [`updaty-apk`](https://flove.org/development/standards/data/ai/skills/updaty-apk/SKILL.md)
  own the distro packages. Rebuild only when manifest, icons, colours or
  version change.
- Check: [`check-distro.sh`](https://flove.org/tools/apps/v1/check-distro.sh)
  must pass before a level-5 run is called done. Artifacts are not new
  procedures.

<a id="level5-refs"></a>

## refs

- Every pointer is a full `https://flove.org/...` URL; resolve it locally
  first by deriving the repo path and jumping to the explicit id or heading
  slug ([local-first URL resolution](https://flove.org/development/AGENTS.md#local-first-url-resolution)).
- [`routing.json`](https://flove.org/tools/apps/routing.json) maps app routes;
  [`contract.md#the-floor`](https://flove.org/contract.md#the-floor) is the
  binding floor; [`README.md`](https://flove.org/README.md) says what exists.
- Skill entry points: [`questy`](https://flove.org/development/standards/data/ai/skills/questy/SKILL.md),
  [`questy-manager`](https://flove.org/development/standards/data/ai/skills/questy-manager/SKILL.md#questy-manager),
  [`questy-html`](https://flove.org/development/standards/data/ai/skills/questy-html/SKILL.md).
