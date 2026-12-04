---
name: skilly
description: >-
  Sanity-check the flove skill library — frontmatter, secrets, dead repo paths,
  SKILL.md size caps, dead links and paragraphs copied across skills. Use for
  /skilly or after editing skilly itself; never for an app page or another
  skill's edit.
category: sys
checker_of:
  - https://flove.org/development/standards/data/ai/skills/README.md
  - https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01

---

# skilly

```text
data/ai/skills/
├─ README.md · CONFIG.md · skills.md
├─ optimizy/SKILL.md                   level orchestrator
├─ jsony/SKILL.md · jsony/export-surface.md
├─ validaty/SKILL.md · updaty/SKILL.md
└─ optimizy/levels-detail.md      ✗    merged into optimizy/SKILL.md
├─ data/ai/skills/skilly/SKILL.md  ★ YOU
See also: ↑ data/content/json.md · → frontend.md#1318 · → ../../../../../../contract.md#the-floor
```

The skill library's own health check. Skills load on every session, so a broken
frontmatter silently hides one and a bloated `SKILL.md` taxes every conversation.

## Category

`sys` checker. Follow [Category guidance → sys](https://flove.org/development/standards/data/ai/skills/maintenance.md#sys-maintenance-and-checkers)
and the shared [Read-only audit pattern](https://flove.org/development/standards/data/ai/skills/maintenance.md#read-only-audit-pattern).

## When it runs

- after you edit **skilly itself** (`SKILL.md` or `tools/dev/skilly.py`);
- in updaty heavy (level 4), the only scheduled run;
- when asked "are the skills healthy?".

It does **not** run after an edit to another skill, nor for an app or page
polish — a page has no skill library to check. A polish pass calls `/skilly`
only when skilly changed, the way it leaves the JSON backbone to `/jsony`;
neither is a page stage.

## Run it

```bash
python3 tools/dev/skilly.py            # human report
python3 tools/dev/skilly.py --json     # {name, words, lines, desc_chars, errors, warnings}
```

Exit 0 = no errors. Warnings do not fail the script but must be resolved or
explained in the report.

## Read the output

| Finding | Remedy |
|---|---|
| ERROR frontmatter / duplicate `name` | fix the `---` YAML: non-empty `name` + `description` |
| ERROR missing / invalid `category` | use `sys`, `authoring`, `planning` or `utility` |
| ERROR skill missing from either public table | add its name to the matching `skills/README.md` category row and one row to `development/index.html` → Apps → Types → Skills |
| ERROR category differs across `SKILL.md`, README row and Work row | use the frontmatter `category` in both `data-cat` and `data-skillcat` |
| ERROR bad `checker_of` URL or duplicate standard | use an existing flove.org standards URL; one checker per standard |
| ERROR secret-looking string | remove it; name the file that holds the secret instead |
| WARN backticked path does not resolve | fix the repo path, or drop the backticks if illustrative |
| WARN body over 1,000 words / 150 lines | move detail into a flat file in that skill, link it once |
| WARN description over 320 chars | cut to trigger + scope; it is paid every session |
| WARN paragraph repeated across skills | keep one canonical copy; link to it |
| WARN dead local link / machine path in a skill page | fix the route; a skill page must resolve inside the library |
| WARN dead markdown link or `#anchor` | fix the path; the heading it points at must exist |
| ERROR broken `#anchor` into `skills.md` | add the explicit `id` section; category and shared-rule anchors are load-bearing |
| WARN use the full flove.org URL, not a relative repo path | write one full URL; its repo path is derived, not repeated |
| WARN published URL has no repo counterpart | fix the URL; `skilly.py` maps it to the local file before any fetch |
| WARN anchor only resolves online, not locally | add an explicit `id` in the repo file, or fix the anchor; `skills.md` anchors are ERROR |
| ERROR companion in `references/` or a nested folder | keep it flat: `<skill>/topic.md`, linked from `SKILL.md` |
| WARN companion not linked from `SKILL.md` | add one flove.org or relative link to the flat file |
| WARN markdown nothing in the skill links to | link it from `SKILL.md` or delete it |
| WARN archived-away skill or file name | use the current name (the warning says which) |
| WARN skill folder over 512 KB or 60 files | media goes to `central/shared/media`, a dump goes to a flat file |
| WARN unreferenced asset | link it or delete it |
| WARN bare `scripts/…` in a command | use `tools/dev/…`; skill assets stay under `assets/` |
| WARN missing H1, H1 ≠ `name`, no `Use for` | open with `# <name>`; state the trigger in the description |

A `#anchor` on a pointer URL is read as a local jump first: `published_to_repo_candidates()`
derives the repo file(s), then `local_anchor_exists()` looks for an explicit id
or a heading slug; if neither file nor anchor is there, the URL is the fallback.
The order is owned by
[`development/AGENTS.md#local-first-url-resolution`](https://flove.org/development/AGENTS.md#local-first-url-resolution);
it applies to skills and task execution alike.

Never "fix" a warning by deleting content the skill still needs.

## Boundaries

- It validates and reports; it does not rewrite skills. Fix what the finding names.
- Zero errors is the gate. Warnings may be explained (for example a deliberate
  duplicate inside an eval fixture) but not ignored.
- It is not part of the automatic gate block or `check-distro.sh`; updaty heavy
(level 4) is its only scheduled run.

Standing rules: [standing rules](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01).