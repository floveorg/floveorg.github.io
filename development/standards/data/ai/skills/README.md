<!-- CONTEXT:BEGIN
schema: flove-page/1
id: standing/skills
path: development/standards/data/ai/skills/README.md
trunk: standing
topic: skills
kind: standing
format: md
status: stable
html_place: ["#ai"]
owns: ["Skill library"]
updated: 2026-11-26
CONTEXT:END -->

# flove-skills

```text
data/ai/skills/
├─ README.md · CONFIG.md · skills.md  ★ YOU
├─ optimizy/SKILL.md                   level orchestrator
├─ jsony/SKILL.md · jsony/export-surface.md
├─ validaty/SKILL.md · updaty/SKILL.md
└─ optimizy/levels-detail.md      ✗    merged into optimizy/SKILL.md
See also: ↑ data/content/json.md · → frontend.md#1318 · → ../../../../../contract.md#the-floor
```

Personal skill library for Claude Code and compatible agents. One real copy on
disk: `~/.agents/skills` symlinks here
(`development/standards/data/ai/skills/`).

**Index:** the verified table is
`https://flove.org/development/index.html` (Apps → Types → Skill filter). Do not
copy it into markdown.

## Categories

`category` is required in every `SKILL.md`; `checker_of` is present only when a
skill actually judges conformance to a named standard. The canonical registry
is Tracker · AI → Skills in `development/index.html`; this table is its mirror.
Register a new skill in both tables with the same `category` as its frontmatter;
`skilly.py` checks the two rows agree.

Core category patterns live in dedicated pages: [maintenance](maintenance.md#sys-maintenance-and-checkers), [authoring](authoring.md#authoring-draft-evidence-confirm), [planning](planning.md#planning-decide-before-writing), [utility](utility.md#utility-controlled-execution-and-release); index at [skills.md#category-guidance](skills.md#category-guidance).

| Category | Core | Skills |
|----------|------|--------|
| `sys` | [maintenance/checkers](skills.md#skill-skills-27) | analyty · backy · jsony · newappy · optimizy · scripty · skilly · texty · translaty · validaty |
| `authoring` | [draft evidence confirm](skills.md#skill-skills-28) | blogy · brandy · diagramy · narraty |
| `planning` | [decide before writing](skills.md#skill-skills-29) | flovy · questy · questy-manager · questy-html · questy-tasky-flove |
| `utility` | [controlled execution](skills.md#skill-skills-30) | tasky · updaty · updaty-apk |

## Standard → owning checker

Canonical map: [README.md → Checker map](https://flove.org/README.md#checker-map).
This file does not copy it. A skill without `checker_of` (for example `narraty`
or `blogy`) is an authoring, planning or utility skill, not a checker.

## Skills

- https://flove.org/development/standards/data/ai/skills/analyty/SKILL.md
- https://flove.org/development/standards/data/ai/skills/backy/SKILL.md
- https://flove.org/development/standards/data/ai/skills/blogy/SKILL.md
- https://flove.org/development/standards/data/ai/skills/brandy/SKILL.md
- https://flove.org/development/standards/data/ai/skills/diagramy/SKILL.md
- https://flove.org/development/standards/data/ai/skills/flovy/SKILL.md
- https://flove.org/development/standards/data/ai/skills/jsony/SKILL.md
- https://flove.org/development/standards/data/ai/skills/narraty/SKILL.md
- https://flove.org/development/standards/data/ai/skills/newappy/SKILL.md
- https://flove.org/development/standards/data/ai/skills/optimizy/SKILL.md
- https://flove.org/development/standards/data/ai/skills/questy/SKILL.md
- https://flove.org/development/standards/data/ai/skills/questy-manager/SKILL.md
- https://flove.org/development/standards/data/ai/skills/questy-html/SKILL.md
- https://flove.org/development/standards/data/ai/skills/questy-tasky-flove/SKILL.md
- https://flove.org/development/standards/data/ai/skills/scripty/SKILL.md
- https://flove.org/development/standards/data/ai/skills/skilly/SKILL.md
- https://flove.org/development/standards/data/ai/skills/tasky/SKILL.md
- https://flove.org/development/standards/data/ai/skills/texty/SKILL.md
- https://flove.org/development/standards/data/ai/skills/translaty/SKILL.md
- https://flove.org/development/standards/data/ai/skills/updaty/SKILL.md
- https://flove.org/development/standards/data/ai/skills/updaty-apk/SKILL.md
- https://flove.org/development/standards/data/ai/skills/validaty/SKILL.md

## Shared rules

- https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01
- https://flove.org/development/standards/data/ai/skills/CONFIG.md
- https://flove.org/development/standards/data/ai/skills/maintenance.md#read-only-audit-pattern (read-only audit/check/report pattern)

## Layout

One folder per skill: `<skill>/SKILL.md` plus the flat files it needs; no
`references/` subfolder. This page states the idea only — `SKILL.md` is what
every agent loads, and occasional detail lives in a flat companion linked by
its flove.org URL. The operating contract (body budget, companion rule and the
trigger/flow/contract/gates split) lives in
[skills.md#skill-skills-08](skills.md#skill-skills-08).

## Repo

- Tracked directly in the flove repo (no embedded repo, no gitlink).
- Published by `publish-web.sh` under `development/standards/data/ai/skills/`.
- Editing through `~/.agents/skills` or the repo path touches the same files.
