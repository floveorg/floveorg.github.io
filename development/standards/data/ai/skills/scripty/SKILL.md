---
name: scripty
description: >-
  Check shell, Python and Node scripts for syntax, robustness, security and
  portability; read-only report with severity and fixes. /scriptyN runs levels
  1 → N and stops; default /scripty = 1. Use for /scripty, /scripty2,
  "check this script".
category: sys
checker_of:
  - https://flove.org/development/standards/backend/scripts/scripts.md#script-quality-gate

---

# scripty

```text
data/ai/skills/
├─ README.md · CONFIG.md · skills.md
├─ optimizy/SKILL.md                   level orchestrator
├─ jsony/SKILL.md · jsony/export-surface.md
├─ validaty/SKILL.md · updaty/SKILL.md
└─ optimizy/levels-detail.md      ✗    merged into optimizy/SKILL.md
├─ data/ai/skills/scripty/SKILL.md  ★ YOU
See also: ↑ data/content/json.md · → frontend.md#1318 · → ../../../../../../contract.md#the-floor
```

Read-only quality pass over one script or a `scripts/` tree. It reports defects;
it never edits, sources or runs the target. An unasked fix is an unreviewed
change.

## Category

`sys` checker. Follow [Category guidance → sys](https://flove.org/development/standards/data/ai/skills/maintenance.md#sys-maintenance-and-checkers) and the shared [Read-only audit pattern](https://flove.org/development/standards/data/ai/skills/maintenance.md#read-only-audit-pattern): report with severity/fix, no edits.

## Levels and stop rule

The `/scriptyN` form runs levels 1 → N and stops. Default `/scripty` = 1;
N=2 adds level 2. The level table, severity scale, axes and waiver rule have one
home: [`scripts.md#script-quality-gate`](https://flove.org/development/standards/backend/scripts/scripts.md#script-quality-gate).
Do not restate them here.

- **Level 1** — profile, parse-only checks, full-file rubric, severity report.
- **Level 2** — diff scope, language notes, waivers and project conventions;
  the same report.

## Tasksflow

1. **Resolve the target.** Paths from the request; otherwise changed/untracked
   script files from `git status --porcelain`. No target → ask which files.
2. **Profile.** Shebang, extension, interpreter, shell dialect, line count.
   Skip generated and vendored files; say what was skipped.
3. **Parse, never execute.** Run the available syntax commands in
   [`languages.md`](languages.md). Record `skipped: tool missing` when absent.
   Secrets are named by location, never printed.
4. **Review the axes.** At level 1, read the whole file. At level 2, review
   `git diff -U3` plus the enclosing functions and the matching language note.
5. **Add level-2 context.** Read the script rules in the nearest `AGENTS.md`,
   then apply only recorded waivers: the first matching config from
   [`CONFIG.md`](https://flove.org/development/standards/skills/CONFIG.md#how-the-override-works), with a reason and a live
   expiry. Report expired or unknown waivers instead of applying them.
6. **Report.** Use [`report.md`](report.md): one row per finding with
   `file:line`, issue, consequence and fix, then the top three actions and a
   verdict. A tool that did not run is named as skipped, not as clean.
7. **Stop.** No edits, no commit. After the owner fixes a finding, re-run the
   same pass and report what changed.

## Guardrails

- No `source`, no execution of the target, no install of missing tools.
- Facts first: a tool result outranks a hunch; a skipped tool is not a pass.
- No browser, no commit, no push, no deploy — standing rule.
- Coverage honesty: a partial pass is stated, never implied away.

Standing rules: [standing rules](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01).