# Export surface audit — `jsony` reference

```text
data/ai/skills/
├─ README.md · CONFIG.md · skills.md
├─ optimizy/SKILL.md                   level orchestrator
├─ jsony/SKILL.md · jsony/export-surface.md  ★ YOU
├─ validaty/SKILL.md · updaty/SKILL.md
└─ optimizy/levels-detail.md      ✗    merged into optimizy/SKILL.md
See also: ↑ data/content/json.md · → frontend.md#1318 · → ../../../../../../contract.md#the-floor
```

Read this when auditing **one app's export surface** (`/jsony --app <id>`). It holds only the checks that no other skill or tool performs; the envelope, share and exception contract stays owned by §13.12 of `frontend/frontend.md`.

## Scope

- JS app with a portrait bridge: in scope.
- CSS-pure page or a page listed outside the contract: N/A — say so and stop, never flag.
- Save HTML is a default item. An app without it is a documented exception: report the gap, never a silent pass.

## Checks no other stage does

1. **Rendered card.** Open the live renderer, `development/addons/rendery/index.html`, load the downloaded JSON, toggle HTML/XML and confirm every row, title and item survives, hostile text is inert and the source footer is right. Save the view only when asked. `conformance.html` does not render the card.
2. **Full round-trip.** App → `<app>-portrait.json` → Appy upload (`appId` / `category` from `tools/apps/routing.json`) → `flove-profile` export (`flove-routing/3`) → reload → `consult()` fresh slices / `merge()` fill-empty. The envelope must stay intact. A green conformance smoke is not a substitute: it does not prove filled-data parity.
3. **Card parity.** Save HTML is a default item; the card comes from the same rows and carries no data the JSON does not. The rule is in the standard; this is the check that nobody else runs.
4. **Share runtime.** Web Share attaches the JSON, guarded by `canShare({files})`, with a text fallback; no HTML file is attached. `jsony.py --app` only proves the guard token exists; `jsony --summary` only proves the two-button shape.
5. **Empty state.** Export is disabled when there is no data to export. No current checker covers this.
6. **Analytics round-trip.** When `analytics` is present, it rides in the same `flove-portrait/1` file, validates `v`, and import returns the same runs; an unknown future `v` is rejected, not coerced; advice is absent and an app with no history omits the key. `analyty` checks the block and its privacy; this is the export check.

## Repair patterns — reviewed 2026-11-25

One model; fields from `floveFields()`; `floveStore`; debounced saves; fresh `consult()`; `merge()` fill-empty; no DOM reads in exports; no raw events, attachments or secrets in the portrait; valid empty fallbacks.

The old **"one picker sync"** item is dropped: it referred to the archived format picker. A UI text↔picker sync — for example the colour field in `souls.html` — is an app detail, not an export rule.

## PASS / FAIL

**PASS.** JSON download, the HTML card from the same rows, the renderer shows every row, the envelope survives the round-trip; an `analytics` block, when present, returns the same runs.

**FAIL.** A per-app MD/CSV/XML/JPG serializer, a card diverging from the rows, an ad-hoc model, per-format DOM reads, a category guessed from the app name, an envelope stripped on upload, a second analytics download, exported advice, unescaped input, `localStorage.clear()`.

Standing rules: [standing rules](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01).
