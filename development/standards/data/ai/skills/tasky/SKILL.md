---
name: tasky
description: >-
  Decide the next flove task fast by the canonical procedure in
  development/AGENTS.md (PROC-04 window pick, PROC-02 evidence, PROC-09 queue,
  PROC-03 choice weight). Use for /tasky, "what next", "pick a task" or a red
  gate. Clicky intro, asks the user on ambiguity or a heavy list (questy).
  Free work: tasky.py pick.
category: utility
---

# tasky

```text
data/ai/skills/
├─ README.md · CONFIG.md · skills.md
├─ optimizy/SKILL.md                   level orchestrator
├─ jsony/SKILL.md · jsony/export-surface.md
├─ validaty/SKILL.md · updaty/SKILL.md
└─ optimizy/levels-detail.md      ✗    merged into optimizy/SKILL.md
├─ data/ai/skills/tasky/SKILL.md  ★ YOU
See also: ↑ data/content/json.md · → frontend.md#1318 · → ../../../../../../contract.md#the-floor
```

One skill, one file. A **profile** maps an advanced context bundle to paths;
`flove` is default, `/tasky <profile>` overrides. Core: picks → proves →
delivers. Policy: ten `### PROC-nn` blocks across the standards and development
`AGENTS.md` owners (see §2), parsed by `procedures_source.py`;
`milestones.json` owns hitos/tasks. Read source, never copy its rules. URL pointers follow
[`development/AGENTS.md#local-first-url-resolution`](https://flove.org/development/AGENTS.md#local-first-url-resolution).
One task at a time.

## Category

`utility`. Follow [Category guidance → utility](https://flove.org/development/standards/data/ai/skills/utility.md#utility-controlled-execution-and-release)
and planning discipline when asking: ask whole batch before any write, verified
state moves automatic, report outcome/next.

## 1 · Two ways in

- **Free work — no skill load.** Commands:
  `python3 tools/dev/tasks/tasky.py <cmd>`: `pick` (one ready task + rationale),
  `show <id>` (proof), `next` (`--all` ranks, `--ready` hides blocked),
  `context [profile]`, `rewindow --survey` (30 candidates), `questy` (heavy
  list), `audit`, `easy`, `check`, `procedure [PROC-ID]`, `card`.
- **Strict run.** Load for a cold-queue pick, state move, procedure edit or red
  gate; follow §3–§5.

On `/tasky`, open a **clicky intro form** (host tool, else
[AGENTS work-style rule 7](https://flove.org/AGENTS.md#work-style-rules) continuous
1–N with titles): `pick + work` (★ fastest ready task with proof;
con: skips a heavy shortlist) / `show one id` / `I choose the tasks` / `audit` /
`procedure`. The unstarred third reply opens the 30-option survey with default
#1 **preselected, not taken** — show `#1 (current default)`, require accept or
replace; ★ stays on `pick + work`. Other replies skip "When should I ask you?"
and deliver the batch. `questy-tasky-flove` only calls this §1/§3 flow.

**Ask, never infer:** which task, unblocking, heavy-list drops, procedure edits,
destructive steps. A verified state move is automatic — never ask; else execute
without confirming (AGENTS §8.2).

## 2 · PROC chain — ids and owners only

Index: [`development/AGENTS.md#procedures`](https://flove.org/development/AGENTS.md#procedures) — id · bites
when · checker · mode. Canonical blocks: PROC-01–10 in one owner,
[development `AGENTS.md#procedures`](https://flove.org/development/AGENTS.md#procedures);
the [process chain](https://flove.org/development/AGENTS.md#process-chain) sets
their order. `python3 tools/dev/tasks/tasky.py procedure [PROC-ID]` prints any
block in chain order.

Chapter owns the PROC fields. PROC-04 advisory: hito unlock, task effort;
loops warn, C6 exceptions recorded, never block.

## 3 · Pick → prove → deliver → verify

**Ask the whole batch before any write.** Read-only until every answer is in:
full 30-option survey to the host tool, then `weight <id>` → `options <id>`;
record `choice_override` + `choice_reason` and hard dependencies in `depends_on`.
No write, state move or rebuild before step 4.

1. `pick` starts from reviewed `activeWindow.order`, skips unsatisfied
   `depends_on`, generic criteria and `.3*` scaffolds, prints rank rationale;
   `--all` covers the queue. `next` shows `w`, `u`, `READY`/`BLOCKED`/`SPEC`;
   never flip stage or state for eligibility. On a **heavy** shortlist run
   `questy` (read-only) and put options to the form — never take the first.
2. `show <id>` gives `Deliverable:` / `Done when:` / `Decision:`, criterion,
   owner path, three proofs — `owner exists`, `depends satisfied`,
   `pointer kind=value`. `NO`/`BLOCKED`/`missing` means specify or unblock first
   (PROC-02).
3. Specify before doing when the goal is a template/stage-label suffix or the
   criterion is vague: concrete goal, criterion and evidence pointer first.
4. Deliver into that one owner doc — no parallel copy (PROC-01); run its checker.
5. Verify with a followable pointer — checker command + result, `file#anchor` or
   rendered state. Move to `hecha` automatically once it verifies (PROC-02);
   `parcial` names remains. Record `Decision:`.
6. **Close below the delivery with two blocks**, numbered 1–N with titles per
   [AGENTS work-style rule 7](https://flove.org/AGENTS.md#work-style-rules):
   - **Further possible related updates** — remaining ready tasks in the served
     hito, tasks it unblocked, `easy` READY tasks on touched owners; prove each
     with `show <id>`, one ★ with reason **and con**, `Ref:`/`Affects:`, reply
     format.
   - **Continue the survey?** — next three-question questy batch, then fresh
     `rewindow --survey` for 30 more. Never re-ask Q001 or a settled
     batch.

## 4 · State, moves and the queue (PROC-09)

- `pendiente` → `parcial` → `hecha`; evidence first, then move without asking.
  `easy` counts the easiest pool; `next --do` queues direct + easy.
- Work `Done` → archive drawer → `Export moves` → `flove-tasks-moves/1`; only a
  reviewed, committed patch is canonical:
  `python3 tools/dev/tasks/build-work-tracker.py --apply-moves --commit`, then
  `build-work-tracker.py --build` and `build-common.py --build`, then `... check`.
- Thresholds and the 1/3/3 replenishment shape are owned by
  [`AGENTS.md#proc-09`](https://flove.org/development/AGENTS.md#proc-09).
  Below `replenishBelow` add 1 seed + 3 infant + 3 mature (+1 generalist), one specified
  replacement per move; the cap never grows.
  `check-restore.py` drills a reopen; `audit` reports stale criteria, missing
  owners, closed-hito dependencies.

## 5 · Free-work card

```text
Work ONE ready task per the canonical PROC policy.
1. python3 tools/dev/tasks/tasky.py pick
2. python3 tools/dev/tasks/tasky.py show <id>     # criterion, owner, proof
3. Check proof: owner exists, depends satisfied, pointer present (PROC-02).
4. Deliver in the owner doc; run its checker (PROC 01–10 in AGENTS.md#procedures).
5. Verify the pointer, move state automatically; parcial names remains.
6. python3 tools/dev/tasks/tasky.py check         # four register gates
7. Work Done → Export moves → reviewed tasks-moves.json → --apply-moves --commit;
   regenerate common.json + Work block; keep the activeWindow band from
   taskSet.queuePolicy (PROC-09).
8. Report changes, checkers, dirty files, next task. No commit unless asked.
Full policy: python3 tools/dev/tasks/tasky.py procedure
```

## 6 · Suggestions — applied

Applied: evidence, tie-break, review, `common.json` mirror, no `test`, `audit`,
clicky intro, `questy`, profiles, `context`, easiest, PROC-03, five-level
effort, caps, ★ reason + con, manual pick, full-batch-before-write,
related-updates + continue-survey close. Open: `jsony` pointer `kind`.

## 7 · Guardrails and sync

- `milestones.json` owns hitos/tasks; the root, standards and development
  `AGENTS.md` own the PROC blocks; `common.json` + Work block generated — never
  hand-edit.
- Mirror PROC **ids**, never PROC **text**; on change update the owner block, the
  root index and `README.md#procedures`.
- §1/§3 own the pick flow; `questy-tasky-flove` only calls it. Read-only until
  batch + decisions answered; `I choose the tasks` never moves ★ or takes #1
  without consent.
- After editing skilly: `python3 tools/dev/skilly.py`; rebuild Work
  skills table. No commit, push or deploy unless asked.