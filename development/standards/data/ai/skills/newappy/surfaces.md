# newappy surfaces — the inventory

```text
data/ai/skills/
├─ newappy/SKILL.md · newappy/surfaces.md   ★ YOU
├─ jsony/SKILL.md · jsony/export-surface.md
├─ brandy/SKILL.md · brandy/placement.md
See also: ↑ apps/AGENTS.md#canonical-sources · → apps.md#app-types · → frontend.md#1310
```

One row per surface. The **owner** column is where the rule lives; this file
only names the surface and the test for "present". When a new consumer of
`routing.json` appears, add a row here — not a new list in `SKILL.md`.

## Inventory

| # | Surface | Exact place | Present when | Owner |
|---|---|---|---|---|
| 1 | Registry | `tools/apps/routing.json` | row with `id`, `name`, `url`, `category`, `description`, fields | `jsony` |
| 2 | Fields | the app page's `flove-fields` | manifest `app` equals the routing id | `jsony` |
| 3 | Appy snapshot | `apps/language/sys/appy/index.html` `APP_ROUTING` | same id and category as routing | `jsony` |
| 4 | Catalogue mark | `apps/apps-full.html` | `<symbol id="mark-<id>">` exists and is used | [`brandy`](../brandy/placement.md#card) |
| 5 | Catalogue tile | `apps/apps-full.html` | tile link and `#app-<id>` ficha both resolve | [`brandy`](../brandy/placement.md#card) |
| 6 | Tree | `development/index.html` tree | one `tnode file` under its category, count recounted | [`brandy`](../brandy/placement.md#tree) |
| 7 | Types | `development/index.html` Apps → Types | row with matching `data-type` / `data-cat`; chips recounted | [`apps.md#app-types`](https://flove.org/development/standards/frontend/apps/apps.md#app-types) |
| 8 | Launcher | the parent category launcher (`apps/metaphysics/index.html`, `apps/language/index.html`, …) | custom link carrying the app's own mark | [`brandy`](../brandy/placement.md#launcher) |
| 9 | Nav tab | the app page `<head>` | `<title><App> · FLOVE</title>` and the app's own `<link rel="icon">` | [`frontend.md#1310`](https://flove.org/development/standards/frontend/frontend.md#1310-nav-tab-title-app-flove-app-favicon-app-name-brand) |
| 10 | Logo study | `development/addons/media/apps/logos/<id>/<id>-logos.html` | the mark study and favicon exist | `brandy` |
| 11 | Graph | `apps/apps-graph.html` | the app appears in its category group, if the graph lists it | [`apps/AGENTS.md`](https://flove.org/apps/AGENTS.md#canonical-sources) |
| 12 | Grid | `apps/index.html` | only when the grid lists individual apps rather than categories | [`apps/AGENTS.md`](https://flove.org/apps/AGENTS.md#canonical-sources) |
| 13 | Wizy | `apps/sys/wizy/index.html` | an `app-link` entry, if Wizy already lists that field | [`apps/AGENTS.md`](https://flove.org/apps/AGENTS.md#canonical-sources) |
| 14 | Field page | `docs/<field>/index.html` | the app is named in its field page, if that field has one | [`apps/AGENTS.md`](https://flove.org/apps/AGENTS.md#canonical-sources) |
| 15 | Docs | `docs/index.html` | only if the public docs map already lists apps of this type | [`apps/AGENTS.md`](https://flove.org/apps/AGENTS.md#canonical-sources) |
| 16 | Export surface | the app's portrait bridge | `jsony --app <id>` clean | `jsony` |

Rows 11–15 are **conditional consumers**: they are discovered, not assumed. A
catalogue, tree or Types row is never conditional for a standard app.

**Scope.** An app page with a `flove-fields` manifest is in scope. A page, demo,
tool or launcher without one is not: `optimizy2` sends it to `validaty` or its
own gate, and newappy reports `N/A`.

## Discovery

```sh
grep -rIl --include='*.html' --include='*.json' -e '<id>' -e '<Display Name>' \
  apps/ docs/ development/index.html
```

Classify each hit:

- **listed** — the file keeps an app list of this type → place it;
- **incidental** — prose, a demo, an archive or a data block → leave it;
- **suspicious** — the name appears without the link or the link without the
  name → report it as drift.

Never copy an id or name into a page just because the grep found it nearby.
Match exact tokens: a short id such as `2` also matches `vizy2`, a JSON key and
unrelated prose — confirm the hit is the app, not a substring.

**Naming.** The URL and file name are lowercase; display case lives in `name`.
`check-routing.py` rejects uppercase in an app URL, so a rename updates routing,
catalogue, tree, Types and launcher together.

## Batch, when named

A batch is a user-named list, never a standing sweep. Keep one matrix.

| App | 1 Registry | 2 Fields | 3 Appy | 4–5 Catalogue | 6 Tree | 7 Types | 8 Launcher | 9 Nav tab | 10 Logo | 11–15 Extras |
|---|---|---|---|---|---|---|---|---|---|---|
| app a | | | | | | | | | | |
| app b | | | | | | | | | | |
| app c | | | | | | | | | | |
| app d | | | | | | | | | | |
| app e | | | | | | | | | | |

Order: registry rows together → fields/Appy → catalogue marks and fichas → tree
rows and one recount → Types rows and one recount → launchers → nav tabs →
discovered consumers. Fill each cell with `ok`, `fixed` or `report`; a batch is
not done while any cell is blank.

## Evidence

The report is accepted when each cell names what proves it: a line number, the
literal token (`#mark-<id>`, `<App> · FLOVE`), or the gate command and its
result. No cell is accepted on "looks right".

Standing rules: [standing rules](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01).
