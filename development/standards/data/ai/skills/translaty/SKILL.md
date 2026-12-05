---
name: translaty
description: >-
  Make a single-file HTML app multilingual: per-language spans plus the 🌐
  worldball switcher. English is the base, Spanish the default target. Use for
  "translate this page", "add Spanish", or `/translatyN` for depth levels 1–N.
category: sys
checker_of:
  - https://flove.org/development/standards/frontend/frontend.md

---

# translaty

```text
data/ai/skills/
├─ README.md · CONFIG.md · skills.md
├─ optimizy/SKILL.md                   level orchestrator
├─ jsony/SKILL.md · jsony/export-surface.md
├─ validaty/SKILL.md · updaty/SKILL.md
└─ optimizy/levels-detail.md      ✗    merged into optimizy/SKILL.md
├─ data/ai/skills/translaty/SKILL.md  ★ YOU
See also: ↑ data/content/json.md · → frontend.md#1318 · → ../../../../../../contract.md#the-floor
```

Turn a single-file HTML app multilingual with a pure-CSS language switch. Two
parts: an **engine** (bundled in `assets/`, you inline it) and a **translation pass** (you
do it, string by string).

## Category

`sys` authoring/check hybrid. Follow [Category guidance → sys](https://flove.org/development/standards/data/ai/skills/maintenance.md#sys-maintenance-and-checkers) for audit mode; translation edits stay within requested depth/languages and never alter contracts/keys.

## Invoking it

`/translaty <lang>, <lang>, …` on a file — the comma-separated list is the target
set. Codes (`fr`, `pt-BR`) or names (`French`) are both accepted; normalise to a
BCP-47 code for `lang` and a span class. **English is the base** (exceptions:
three Spanish projects); no languages → **Spanish (`es`)**.

So `/translaty fr, pt` → `en` + `fr` + `pt`; `/translaty` alone → `en` + `es`.
If a language is genuinely ambiguous ("Chinese"), ask; otherwise proceed.

Translate **correctly**: idiomatic, locale-appropriate UI wording, right
plurals/diacritics/punctuation for each language — never word-for-word.

Label each option in the language's **own name**; the code is the
class/id/`lang`/`data-*` suffix. `en` English · `es` Español · `fr` Français ·
`de` Deutsch · `it` Italiano · `pt` Português · `nl` Nederlands · `ca` Català ·
`gl` Galego · `eu` Euskara. An unlisted code: ISO 639-1 + its autonym; a region uses
`pt-br` for the class and `lang="pt-BR"`.

## Depth

`/translatyN` runs 1 → N and stops; default 2. The shared ladder is the canonical
[Data Depth ladder](https://flove.org/development/standards/frontend/frontend.md#1320-data-depth-levels);
translaty's active levels are:

1. **Surface** — visible text: headings, prose, buttons, hints, errors, options,
   UI strings. Metadata and code labels stay.
2. **Metadata/labels** — title/meta, aria-label/title/placeholder, field and
   `data-*` labels; machine keys stay.
3. **All translatable** — i18n tables, manifests, routing/portrait display values;
   contracts, keys and enum names stay.

**Stop rule.** Level N only: 1 leaves metadata, 2 leaves data/contracts, 3 leaves
contracts/keys/enums.

## Audit

Read-only audit follows the shared [Read-only audit pattern](https://flove.org/development/standards/data/ai/skills/maintenance.md#read-only-audit-pattern).
It checks translaty-marked strings (language spans and `data-*`
attributes), not arbitrary prose, and skips `<script>`, `<style>`, `<pre>`, `<code>`
and `<kbd>`.

```bash
# structural gate + every marked group has the base language
node tools/dev/checks/check.js app.html

# audit: missing base, coverage, orphan spans (read-only)
node tools/dev/checks/check.js --audit app.html
node tools/dev/checks/check.js --audit app.html --json

# portfolio ledger for check-distro
node tools/dev/checks/check.js --all --json --out tools/dev/assets/i18n-ledger.json
node tools/dev/checks/check.js --all --md
node tools/dev/checks/check.js --all --strict
```

`--base` defaults to `en`. A single-language page with no spans passes. For the
Spanish-first projects (`liberada`, `futbolia`, `dinámicas electrónicas`), set
`<html data-base="es">`, keep `lang-es` checked, key attributes from `es`, and run
`check.js --base es`.

Strip/remove a language only with the builder:

```bash
node tools/dev/build/strip.js app.html --lang es          # dry-run
node tools/dev/build/strip.js app.html --lang es --write
```

`strip.js` refuses to strip the base language and stops before writing if a leftover
would remain. Run `check.js` afterwards.

Ledger format is `flove-i18n/1` (summary/files/coverage/missingBase/excluded). Limits:
coverage is per marked group, not per character/visible sentence; Spanish pages with
no translaty spans are invisible to this audit and need a language pass.

## Procedure

1. **Settle the set.** `en` base, `es` default, the rest targets; normalise to
   code + autonym.
2. **Install once.** Inline `assets/engine.css`; add `assets/worldball.html` with
   one `lang-<code>` input+label per language; inline `assets/engine.js`; upgrade
   an existing switcher, never stack a second.
3. **Wrap the page.** Visible text → `.en`/`.es` spans plus one per extra language
   (`<span class="en" lang="en">…</span>`); attributes use `data-*`:
   `<option data-en="Friends" data-es="Amigos">Friends</option>`,
   `data-ph-*`, `data-aria-*` (prefer `aria-label` over `title`); `lang` on every
   span; escape `& < >` and quotes.
4. **Skip** script/style, code, URLs, numbers, proper names, language labels,
   `<title>`/`<meta>`; only fill missing languages.
5. **Verify.** `node tools/dev/checks/check.js <file>` (spans, ids, escapes,
   script compile); `html-validate`/`stylelint` when present; toggle every
   language; the owner views it.

## Orchestration mode

Running as the **translaty stage of `/optimizy`**
([SKILL.md](https://flove.org/development/standards/skills/optimizy/SKILL.md)) — you are **last**, five stages
already landed. Trust the file; don't reopen their work.

- Assume it is simplified, renamed, validated and export-audited. Report anything
  out of scope instead of fixing it in passing.
- You still own the validity of your **own** changes: run the gate and check
  `grep -c 'Ã\|Â'` is 0 before finishing — nothing runs after you.
- The nav/menu proper-noun call goes to the orchestrator's batched survey.
- Return a compact ledger of what you wrapped and what's left.

## Notes

- **Big pages**: wrapping every string is the bulk of the work and is judgement.
  Go section by section; don't miss buttons, headings, small print, empty states,
  or strings inside JS template literals.
- **JS-built UI**: wrap generated text the same way and add `data-*` for generated
  options/placeholders/aria.
- **Coverage honesty**: a partial pass says what it did and what's left.

## Standards & extending

The family contract is
[`frontend.md` §13.2](https://flove.org/development/standards/frontend/frontend.md)
— the `flove:lang` key, `?lang=` precedence (URL > stored > `en`), and the pure-CSS
switch. Inline the three files in `assets/`; `engine.js` handles `applyLang`,
persistence and `<html lang>`.

An app already bilingual? Don't stack a second engine. Normalise its CSS to the
additive form (`.es,.fr{display:none}`, then per language
`body:has(#lang-X:checked)…`), switch the highlight to
`.lang input:checked + label`, and replace a hard-wired EN/ES `applyLang` with
the dataset form (`dataset[li]`, `'ph'+cap`, `'aria'+cap`).

Standing rules: [standing rules](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01).