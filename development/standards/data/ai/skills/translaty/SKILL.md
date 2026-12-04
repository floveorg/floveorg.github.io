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

`/translatyN` runs levels 1 → N and stops. Default `/translaty` = 2. The **shared
ladder** is the canonical [Data Depth ladder in `frontend.md#1320-data-depth-levels`](https://flove.org/development/standards/frontend/frontend.md#1320-data-depth-levels);
translaty uses it as reference, but its own active levels are the three below.

- **Level 1 · Surface copy** (table level 1: [Surface](https://flove.org/development/standards/frontend/frontend.md#1320-data-depth-levels)) — Visible user-facing text: headings, prose, buttons, hints, empty/error states, option text, UI strings in HTML and JS templates. Metadata/code descriptions/labels beyond visible copy stay as-is.
- **Level 2 · Metadata, code descriptions, labels** (table level 2: [Labels and names](https://flove.org/development/standards/frontend/frontend.md#1320-data-depth-levels), label side) — `<title>`, `meta` descriptions, `aria-label`, `title`, `placeholder`, field labels, `data-aria-*`, `data-ph-*`, `data-title-*`, option/data labels, and code-facing descriptions that are displayed or exported as text. Machine keys/ids/names stay.
- **Level 3 · All translatable** (table levels 2+3: [Labels and names](https://flove.org/development/standards/frontend/frontend.md#1320-data-depth-levels) + [Data and contracts](https://flove.org/development/standards/frontend/frontend.md#1320-data-depth-levels), display-value side) — Translate every translatable value: i18n tables, manifest/display values, routing descriptions/tags, `flove-portrait` display values, and remaining user-facing strings. Canonical contracts/keys/enum names/schema structure stay unchanged; report contract drift, do not translate contracts.

**Stop rule.** `translatyN` translates only levels 1–N. At 1, metadata/labels/data
values stay. At 2, data values and contracts stay. At 3, contracts/keys/enum names
remain unchanged.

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

1. **Settle the language set.** Parse the invocation: `en` is the base, the list
   is the targets, `es` the default. Normalise each to code + autonym.

2. **Install the engine** (once per app).
   - Inline `assets/engine.css` into the app's `<style>`; for each language beyond
     `es` append its 3-line toggle block (`.fr{display:none}` + the two
     `body:has(#lang-fr:checked) …` rules).
   - Add `assets/worldball.html` near the top — inside the header if there is one,
     else right after `<body>` — with one `<input>+<label>` per language (ids
     `lang-<code>`, first `checked`, input immediately followed by its label).
   - Inline `assets/engine.js` (new `<script>` before `</body>`, or merge into the
     existing IIFE). Prefer it as the *only* `curLang`/`applyLang` in the app.
   - **Already has a switcher or `.en/.es` engine?** Don't stack a second: keep the
     worldball and upgrade the engine to the generic multi-language form (see the
     standards note below).

3. **Translate the page** — wrap every user-facing string:
   - Visible text → `<span class="en" lang="en">…</span><span class="es" lang="es">…</span>`
     plus a span per extra language. Short, natural UI wording; you produce the
     translation, there is no external translator.
   - Attributes can't hold spans. For `placeholder`, `aria-label`, `title` and
     `<option>` text keep the element and add what the engine reads:
     `<option data-en="Friends" data-es="Amigos">Friends</option>`,
     `placeholder="search" data-ph-en="search" data-ph-es="buscar"`,
     `aria-label="Close" data-aria-en="Close" data-aria-es="Cerrar"`. Prefer
     `aria-label` over `title` — the engine toggles aria, not title.
   - `lang` on every span, so screen readers pronounce each language correctly.
   - **Escape to keep the markup valid**: in span text escape `&` `<` `>`; in
     attribute values also `"`. Accented UTF-8 needs no entity; `&`, quotes and
     `«» —` do.

4. **What to skip** — `<script>`/`<style>` contents, code/`<pre>`/`<kbd>` samples,
   URLs, numbers, brand/proper names, the language option labels themselves,
   `<title>` and `<meta>` (they can't hold spans; for a localized tab title add
   `data-title-en/es` to a sentinel and let `applyLang` set `document.title`).
   **Nav/menu labels that double as product names** are proper names: leave them
   unless the owner says otherwise, and flag the call so it's explicit.
   Already-wrapped strings stay alone — only **fill missing languages**. That
   idempotency is what makes re-running safe.

5. **Verify — valid HTML, CSS and JS is non-negotiable.** A translation that breaks
   the page is worse than none.
   - `node tools/dev/checks/check.js <file>`: span balance and legal
     placement, `lang` attrs, unique ids, escaped `data-*`, CSS brace/comment
     balance, every inline `<script>` compiles. Fix and re-run until it prints OK.
   - If `html-validate`/`stylelint` are installed, run them too — they catch more.
   - Sanity-check behaviour: toggling the worldball flips every visible string (no
     language showing through), and options/placeholders/aria-labels change.
   - Let the owner view it in their browser; don't screenshot it yourself.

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