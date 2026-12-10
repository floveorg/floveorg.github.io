# apps — agent entrypoint

Scope: the `apps/` trunk. The root [`AGENTS.md`](https://flove.org/AGENTS.md) and
[`development/AGENTS.md`](https://flove.org/development/AGENTS.md) own the operating
rules and the process; this file only indexes where app facts live. Read the
owner, not a copy.

**Context card.** What: app facts and gates. When: before changing an app.
Read next: the routing row + one page section; see
[context budget](https://flove.org/development/AGENTS.md#context-budget).

## Canonical sources

| Need | Owner |
|---|---|
| App ids, categories, field trees, about | [`tools/apps/routing.json`](https://flove.org/tools/apps/routing.json) |
| Flat field index | [`tools/apps/routing-index.json`](https://flove.org/tools/apps/routing-index.json) |
| Catalogue: fichas, slogan (`cube-tag`), mark, category pill, tile colour, stills | [`apps/apps-full.html`](https://flove.org/apps/apps-full.html) |
| Grid / graph views | [`apps/index.html`](https://flove.org/apps/index.html) · [`apps/apps-graph.html`](https://flove.org/apps/apps-graph.html) |
| Per-app fields manifest | each app's `flove-fields/1`; refresh with `python3 tools/apps/v1/extract-fields.py --apply` |
| App tree, shell, tiers, self-contained assets | [`frontend/apps/apps.md`](https://flove.org/development/standards/frontend/apps/apps.md) |
| App types | [`apps.md#app-types`](https://flove.org/development/standards/frontend/apps/apps.md#app-types) |
| Slogan, about, tour | [`frontend.md#app-metadata`](https://flove.org/development/standards/frontend/frontend.md#app-metadata) · [`§13.6`](https://flove.org/development/standards/frontend/frontend.md#136-onboarding-paso-a-paso-at-first-use) |
| Category vs tile colour | [`frontend.md#appy-launcher-colours`](https://flove.org/development/standards/frontend/frontend.md#appy-launcher-colours) |
| Hat / category palette | [`vocabulary.md#hats-colours`](https://flove.org/development/standards/vocabulary.md#hats-colours) |
| Export / publish | [`§13.12`](https://flove.org/development/standards/frontend/frontend.md#1312-export-share-contract-summary-model-portrait-json) · [`§13.15`](https://flove.org/development/standards/frontend/frontend.md#flove-publish-to-appy-1315) |
| Marks, captions, logos, audio | `development/addons/media/` |
| Retired working notes (2026-12-03) | `development/archive/2026-12-03/apps/` |

## Before changing an app

1. Read its `routing.json` row and `flove-fields/1` manifest; never guess an id,
   category or field. Missing value → `N/A` / `missing`. If a catalogue ficha
   has no router row, report the drift instead of inventing a row. Read the one
   page section you are changing; don't load `apps-full.html` or `docs/` whole
   ([context budget](https://flove.org/development/AGENTS.md#context-budget)).
2. Keep one id: `app-<id>` in the catalogue, the same `id` in routing, one row
   per app. Fichas and tiles are separate surfaces; keep their ids in sync. The
   file name and URL are lowercase; new apps use `<id>.html` (or
   `<id>/index.html`). Display case lives in `name`, never in the path.
3. Metadata floor: non-empty `description` (about), a bilingual `.cube-tag`
   slogan, and the ten-slide tour in the app (§13.10.1, §13.6).
4. Self-contained: inline CSS/JS; no `apps/shared/`; media from
   `development/addons/media/`.
5. Bilingual `.en` / `.es` spans plus `lang`; run the a11y pass before
   publishing.

## Gates

```sh
python3 tools/dev/checks/check-routing.py       # routing + catalogue metadata
python3 tools/dev/checks/check-app-metadata.py --check  # app metadata headers
python3 tools/apps/v1/extract-fields.py --check
python3 tools/apps/v1/build-routing-index.py --check
python3 tools/dev/checks/check-links.py --check
python3 tools/dev/checks/check-launcher-parity.py
python3 tools/dev/checks/validaty-static.py
```

## Skills

`newappy` new-app placement · `brandy` marks/tour · `texty` copy · `translaty` i18n · `validaty` contract ·
`optimizy` polish · `updaty` release · `jsony` routing audit.

## Traps

- Do not add a second catalogue or metadata registry; the values live in
  `apps-full.html` and `routing.json`.
- Do not add colour to `routing.json`; the launcher palette is a consumer map.
- Do not edit `development/archive/`; it is evidence, never an owner.
- Do not create `apps/shared/`; the trunk ships single-file apps.
