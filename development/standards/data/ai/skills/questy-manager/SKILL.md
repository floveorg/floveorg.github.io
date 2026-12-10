---
name: questy-manager
description: >-
  Questy context management addon manager: on call, displays one batched form
  of accumulative context management addon levels 1–5 (level 5 pre-planned in
  its own page) and runs the chosen level. Use for /questy-manager or to pick
  a context management addon level.
category: planning
---

<a id="questy-manager"></a>

# questy-manager — the context management addon levels form

*Questy manager — accumulative context management addon levels, planned from level 5 backwards*

```text
data/ai/skills/
├─ README.md · CONFIG.md · skills.md
├─ optimizy/SKILL.md                   level orchestrator
├─ jsony/SKILL.md · jsony/export-surface.md
├─ validaty/SKILL.md · updaty/SKILL.md
└─ optimizy/levels-detail.md      ✗    merged into optimizy/SKILL.md
├─ data/ai/skills/questy-manager/SKILL.md  ★ YOU
See also: ↑ data/content/json.md · → frontend.md#1318 · → ../../../../../../contract.md#the-floor
```

Question design lives in `questy/SKILL.md`; this skill owns only the context
management addons around a run. On call it shows one form, then runs the
chosen level.

See also: [`questy/SKILL.md`](https://flove.org/development/standards/skills/questy/SKILL.md) · [`questy-html/SKILL.md`](https://flove.org/development/standards/data/ai/skills/questy-html/SKILL.md) · [level-5 plan](https://flove.org/development/plans/data/questy-manager-level5.md).

## Category

`planning`. Follow [Category guidance → planning](https://flove.org/development/standards/data/ai/skills/planning.md#planning-decide-before-writing): use questy core, collect batch before writes, recommendations include downside.

## Trigger form — shown when the skill is called

Display **one** batched question with the runtime's structured question tool.
The five options are **accumulative**: choosing n includes 1…n−1. Each level
has one ★ recommended pack and named alternatives that operate separately from
it — pick one per level. ★ states reason **and** con on one line. `0` takes
every ★, `-` skips the run; notes are kept.

| Level | ★ Recommended pack | Named alternatives (separate operating modes) | ★ / con |
|---|---|---|---|
| 1 · Scaffold | `index` or `tree` (`standards/ · plans/ · questy-docs/ · questy-pending.md · conflicts.md · decisions.md · questy-agents.md`) | **B · Index only** — README/INDEX mapping, no Context tree; **C · Tree only** — Context tree, no index file | ★ cheapest scaffold; con: no governance files. |
| 2 · Governance ★ | level 1 + all eight index addon buttons (`index · tree · git · html · audio · archive · wiki · blog`) + `scripts(build/test/lint/format) · synced` + `decision-preferences` (`decision-preferences.md`; `project` default, `personal` optional) | **B · Git sync** — detect the local repo, stage and commit every created file, no `.gitignore`; **C · ADR templates** — `archive`→`pro`/ADR | ★ governance, a published site and sharper question/reply/recommendation choices; con: no tracker, stale profile can over-steer. |
| 3 · Tracker surface | level 2 + Tracker block + `tasky` + `pendings.md` / `tasks-moves.json`; no register rebuild | **B · Full script set** — all 12 scripts (`build · test · deploy · lint · format · typecheck · docker · audit · benchmark · docs · release · deps`) driving the Tracker surface; **C · Repo management** — `github` addon: `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE/`, `.github/workflows/`, plus `pro` ADR templates | ★ visual queue without register churn; con: projections drift until level 4. |
| 4 · Register | level 3 + `milestones.json` + `common.json` + jsony/check-links gates; no full Tracker rebuild | **B · Script gates** — wire the same 12 scripts into the gate list, plus `check-distro.sh`; **C · Multi-repo management** — `routing.json` + envelopes across repos, `check-restore` drill and `github` workflows | ★ state and evidence in sync; con: no archive ledger. |
| 5 · Full tracker | level 4 + Tracker block rebuild + `tasky.py` + build scripts + PROC-01–10 gates + queue policy + `routing.json` + envelopes + archive ledger | **B · Script-driven tracker** — all 12 scripts + `check-distro.sh` as the operating surface; **C · Multi-repo tracker** — `github` workflows + `routing.json`/envelopes across repos | ★ complete tracker; con: much editing once recovered. Planned **well before** in the level-5 plan with AGENTS.md, mds, distros and refs. |

After the batch: fold context-management picks into `questy-agents.md`; the
advisory profile stays at [AGENTS.md#decision-preferences](https://flove.org/AGENTS.md#decision-preferences)
and [development/AGENTS.md#decision-rules](https://flove.org/development/AGENTS.md#decision-rules).
A skipped level goes to `questy-pending.md`. Level 4+ assumes the register and
projections are recovered and gated; if not, write the plan as *applied on
recommendation — pending user confirmation*. The form is inline; a browser form
is a separate `questy-html` call. The
[questy index form](https://flove.org/development/standards/data/ai/skills/questy/index.html)
hosts the 1–5 cards; simplified distros are checks under card 4, and card 5
explains the planned workflow without running it.

## What the context management addons add

- **Level 1:** an `INDEX`/`README` plus the Context tree: `standards/`,
  `plans/`, `questy-docs/`, `questy-pending.md`, `conflicts.md`, `decisions.md`
  and `questy-agents.md` (chapters: shortcuts, constraints, batch-overrides,
  export-prefs, territory, aliases).
- **Level 2:** all eight index addon buttons: `index`, `tree`, git sync (every
  created file committed; no `.gitignore`), `html` (`questy-html` browser form),
  `audio` (narraty MP3), an `archive.md`, `wiki` (docsify — editable in the
  frontend, with anchor URLs to sections of pages), `blog` (`blog/` posts, a
  landing index and publish notes — Hugo · Gitea · Pages when present,
  otherwise a static posts page), the four-script skeleton and a synced
  workflow, plus `decision-preferences` → `decision-preferences.md`. Its
  `project` mode (default) records general uncertainties about the project;
  `personal` analyses your own bias/leanings. While following `questy/SKILL.md`,
  use it to choose which questions, replies and recommendations to offer more
  accurately — it never overrides safety rules and does not duplicate
  `questy-agents.md` or `decisions.md`.
- **Level 3–5:** Tracker surface → register → full tracker, as tabled above.

## Rules (all levels)

- Never delete a decision — append, or mark it resolved.
- Resolved → `archive.md` when archive mode is on; mark in place when it is off.
- Skipped → `questy-pending.md`. More than one session pending → escalate.
- Never re-ask what the docs already answer.
- `questy-agents.md` holds preferences; `decision-preferences.md` the
  question/reply/recommendation lens; `questy-pending.md` the pendings;
  `conflicts.md` the danger zone; `decisions.md` the decision log. Don't
  duplicate them.

## Run

1. **Personal overrides** — load `~/.config/questy-manager/config.md` if present, else defaults.
2. **Create the Context tree** for the chosen level.
3. **Run the main process** — follow `questy/SKILL.md`; manager owns no hats.
   If `decision-preferences.md` exists, read it before choosing questions,
   replies and recommendations; it guides selection, never safety rules.
4. **Fold answers back** — decisions → `decisions.md`, conflicts →
   `conflicts.md`, skips → `questy-pending.md`.
5. **Update delta** — re-scan, re-evaluate pendings, keep the global numbering.
6. **Git sync** (level 2+) — `questy-manager: {purpose} — {N} questions answered`.
7. **Continue** — `(c)ontinue / (l)evel {n} / (u)pdate / (s)top`; default `c`
   after three idle rounds.

Standing rules: [standing rules](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01).
