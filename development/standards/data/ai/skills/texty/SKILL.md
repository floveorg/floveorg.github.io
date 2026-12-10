---
name: texty
description: >-
  Polish a flove app's copy and align its internal names with what the UI shows,
  at three data-depth levels. Use for /texty, /texty1–/texty3, "fix the copy",
  "smooth the prose", "make the names match the labels".
category: sys
checker_of:
  - https://flove.org/development/standards/vocabulary.md#137-canonical-vocabulary
  - https://flove.org/development/standards/frontend/experience/experience.md#onboarding-copy

---

# texty — copy, contracts, and names at three depths

```text
data/ai/skills/
├─ README.md · CONFIG.md · skills.md
├─ optimizy/SKILL.md                   level orchestrator
├─ jsony/SKILL.md · jsony/export-surface.md
├─ validaty/SKILL.md · updaty/SKILL.md
└─ optimizy/levels-detail.md      ✗    merged into optimizy/SKILL.md
├─ data/ai/skills/texty/SKILL.md  ★ YOU
See also: ↑ data/content/json.md · → frontend.md#1318 · → ../../../../../../contract.md#the-floor
```

One skill for the text layer, from the words the reader sees to the names the code
keys on. Depth is a stop point: `/textyN` runs levels 1 → N and stops. Default
`/texty` = 1.

Canonical depth table: [`frontend.md#1320-data-depth-levels`](https://flove.org/development/standards/frontend/frontend.md#1320-data-depth-levels).
Each texty level references that table and defines texty scope.

**Stop rule.** `textyN` edits only levels 1–N. At level 1, names, keys and contracts
are read-only. At level 2, report drift only; do not edit canonical contracts. At
level 3, keys, enum values, schema names and contract structure are read-only unless
explicitly approved; hand structural contract changes to `/jsony`.

## Category

`sys` copy/names maintenance. Follow [Category guidance → sys](https://flove.org/development/standards/data/ai/skills/maintenance.md#sys-maintenance-and-checkers); L2 uses the shared [Read-only audit pattern](https://flove.org/development/standards/data/ai/skills/maintenance.md#read-only-audit-pattern).

## Level 1 · copy (table level 1: Surface)

Ref: [`frontend.md#1320-data-depth-levels`](https://flove.org/development/standards/frontend/frontend.md#1320-data-depth-levels) level 1.

Polish the presentational layer — everything the reader sees as *copy*, including
labels and metadata display values. The line: a label is load-bearing, a paragraph
is not. Rewording "Press here to continue" is free; renaming the `id` a `for=`
anchors to is level 3.

- Titles, prose, hints, tooltips, empty states, quotes, slogans, footer blurbs.
- Button/link labels only when nothing looks them up by string.
- `<title>`, `description`, `aria-label`, `title`, `placeholder`, field labels and
  the values of `data-aria-*` / `data-ph-*`.

Machine names stay: classes, ids, `name=`, `data-*` keys, i18n keys, `tKey(`. Their
display values are level 1; their keys/names are level 3.

## Level 2 · contract audit (table level 3: Data and contracts)

Ref: [`frontend.md#1320-data-depth-levels`](https://flove.org/development/standards/frontend/frontend.md#1320-data-depth-levels) level 3, audit/read-only side.

Audit labels/display values against canonical contracts: `routing.json`, `flove-fields`,
and export schema; report drift. This is a preflight for L3, not a contract editor.

- **Scope.** Check UI labels, metadata/aria labels, manifest display values, routing
  descriptions/tags, portrait/export field labels and names as displayed. Skip keys,
  enum values, schema structure, and parity/backbone checks owned by `/jsony`.
- **Report.** For each finding: file/path, field/selector, expected canonical value,
  actual value, severity/confidence, and owner (`/jsony` for structural contract,
  `/texty` L1/L3 for copy/name/value).
- **Boundary.** Read-only audit follows the shared [Read-only audit pattern](https://flove.org/development/standards/data/ai/skills/maintenance.md#read-only-audit-pattern):
  no canonical rewrites, no schema changes, no atomic renames. If the contract is
  ambiguous, report it; do not guess.

## Level 3 · names and data values (table levels 2+3)

Ref: [`frontend.md#1320-data-depth-levels`](https://flove.org/development/standards/frontend/frontend.md#1320-data-depth-levels) levels 2 and 3, edit/display-value side.

Align internal names with on-screen words, then sync data display values.

1. **Profile the walls.** CSS-only navigation (`label … for=`, `:checked`,
   `:has(`, `:target`), `tKey(` / i18n tables, `querySelector` by string, a
   "VOCABULARY — locked terms" contract. Anything a selector keys on is a wall.
2. **Extract with the scanner.**
   `python tools/dev/build/texty-scan.py <file> --out inv.json`
   (`--labeled`, `--deep-json`, `--no-display`). It returns the machine layer
   (classes/ids/names/data/i18n keys + `load_bearing` sites) and the display layer
   (visible text and `data-aria-*`/`placeholder`/`title`). A term can sit at
   machine, semantic-key and display depth; line them up. The scanner cannot judge
   `maybe_legacy` or nesting deeper than deck→items.
3. **Review by number.** Build `<app>-texty-review.html` with one numbered row per
   term: current name, proposed label, an Apply/Keep toggle. Never edit before the
   payload returns.
4. **Rename atomically and sync.** Apply the approved set everywhere, keep
   load-bearing selectors working, and mirror the result into
   `development/standards/vocabulary.md`; refresh the manual review addon
   `vocabulary.html` only when asked.
5. **Rewrite display values.** Inside `flove-fields`, routing descriptions and tags,
   `flove-portrait` and i18n tables, rewrite display values only. Keys, enum values
   and schema names are not copy. No manifest change without approval.

## Tasksflow

1. **Profile the file.** Grep the coupling tells: `label … for=`, `type="radio"`,
   `:checked`, `:has(`, `:target`, `tKey(`, `data-*`, `querySelector` by string.
   Anything on that map is a wall — reword around it, or take it to level 3.
2. **Extract the strings** for the chosen depth; note what reads off (stiff,
   inconsistent, wrong voice, untranslated leftovers, legacy terms).
3. **Build the review form — then stop.** `<app>-texty-review.html`: one numbered
   row per item — current value, why it is off, an editable proposal, Apply/Keep
   and Copy. The payload starts `texty-review\t<app>\t<timestamp>`, then
   `<id>\tapply|keep\t<proposed>`. **Never edit before the payload returns**;
   apply only the `apply` rows, keep numbers stable, and surface coupled names to
   level 3.
4. **Apply and re-verify.** Apply marked rows only, in place; preserve markup,
   `lang=`, spans and untouched `data-*`. Check that nothing keys on a rewritten
   value.
5. **Report** what changed, what was surveyed, what stayed untouched and why.

## Fog around the line

- **Safe** — display-only copy, no coupling. Apply on approval.
- **Coupled** — looks like copy but something keys on it (i18n table, JS match,
  `for=`/`:checked` chain). Surface it; at level 3 rename the coupling too.
- **Voice call** — wording is fine, tone isn't. Apply once approved.

When unsure, treat it as Coupled. The survey protocol is shared:
[standing rules](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01) rule 3.

## Non-goals

Does not translate (`/translaty`), fix validity (`/validaty`), or commit. The only
file written before approval is the review form; the edited file and the report
complete the output.

Standing rules: [standing rules](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01).