# Field taxonomy unification — one vocabulary, one palette

> Status: **phases 1–2 landed 2026-12-08**; phases 3–5 pending. Owner:
> apps/frontend. Goal: delete the confusing bivocabulary from every list, keep
> the old editorial categories only as the small entrance exception of
> `apps/apps-full.html`, and make one file the source of field colours.

## 1 · The problem

Flove currently runs three category vocabularies at once:

| Layer | Example names | Where it appears |
|---|---|---|
| Standard fields | Metaphysics, Science, Biology, Language, Psychosocial | `docs/index.html`, `docs/<field>/`, `pub` field pages |
| Legacy routing categories | `inside`, `mating`, `ling`, `social`, `economy` | `tools/apps/routing.json`, launcher/tree lists |
| Frontend synonyms | Inside / Mating / Words / Social / Economy | `apps/apps-full.html` entrance, chip rows |

Two palettes follow the split:

- the docs field palette: `#ff5a3c`, `#3b82f6`, `#22a06b`, `#8b5cf6`, `#e0499b`;
- the legacy category palette: `#ff9b5e`, `#ffd84d`, `#6ed089`, `#5ea4e6`, `#6b6bd9`.

The same app can therefore change field, colour and name depending on which
page you open. Fity is the clearest example: its folder is `docs/biology/`, but
the routing category is `ling`; it appeared under Linguistics in the tree and
under Biology in the docs.

## 2 · Canonical model

### 2.1 · Standard fields

These five are the only categories allowed in lists, trees, graphs, launchers
and API-shaped output:

| id | name | colour | doc |
|---|---|---|---|
| `metaphysics` | Metaphysics | `#ff5a3c` | `docs/metaphysics/` |
| `science` | Science | `#3b82f6` | `docs/science/` |
| `biology` | Biology | `#22a06b` | `docs/biology/` |
| `language` | Language | `#8b5cf6` | `docs/linguistics/` |
| `psychosocial` | Psychosocial | `#e0499b` | `docs/psychosocial/` |

`Language` is the display name; `linguistics` and `ling` are aliases only.
`Economy` is not a sixth field: it is a child of `Psychosocial` (it lives at
`apps/psychosocial/economy/` and `docs/psychosocial/economy/`).

### 2.2 · Single source

`tools/apps/field-palette.json` (`flove-field-palette/1`) is the new source.
It carries:

- `fields[]` — id, name, aliases, colour, CSS variable and docs path;
- `legacyCategories{}` — the entrance-only categories, their colour, their
  `scope: "entrance-only"` and their `mapsTo` standard field.

Consumers should read this file (directly or through a generator) instead of
copying hex values. The first consumer is `apps/apps-tree.html` through
`tools/apps/v1/build-apps-tree.py`; `docs/index.html`, `apps/apps-full.html`
and Appy follow in phase 3–4.

### 2.3 · Legacy categories are entrance-only

The legacy categories survive **only** in the intro splash of
`apps/apps-full.html`:

- Inside → love/identity entrance;
- Mating → close networks;
- Words → language entrance;
- Social → sharing;
- Economy → resources.

They are a deliberate “flexibility” demo, not a routing model. They must not
appear in `apps-tree.html`, `apps-full.html#all`, the graph, launchers,
portraits, the Tracker, or any new list. Each legacy category maps to exactly
one standard field for every non-entrance surface.

## 3 · Mapping rule

For every app, resolve the field in this order:

1. **URL field prefix** — `apps/<field>/` or `docs/<field>/`. This wins,
   because the folder is where the app actually lives. Example: Fity is
   `docs/biology/` → Biology even though its routing category is `ling`.
2. **Legacy category fallback** — `ling → language`; `inside`, `mating`,
   `social`, `economy → psychosocial`.
3. **Manual override** only in `field-palette.json` (or an app `field` key),
   with a reason.

Current tree result (**53 apps**; demos, skills and addons are catalogue-only):

| Field | Count | Sub-groups |
|---|---:|---|
| Metaphysics | 4 | root |
| Science | 3 | root |
| Biology | 5 | fity · root |
| Language | 19 | liberada · music · puzzy · sys |
| Psychosocial | 22 | blogy · economy · trusty · root |

`apps/language/sys/` now holds Browsy, Nety, Sety and Wizy. The moved
`apps/language/sys/appy/` is the profile shell, not a routed app entry; its links
were repointed but it does not appear as a tree app. Vizy, Vizy2, Minioffer,
Rewardy, Questy and Profily stay in the catalogue and are excluded from the
tree.

## 4 · Work plan

### Phase 1 · Remove the competing selector and fix the tree (done 2026-12-08)

- [x] Delete `apps/launcher-types.js` and remove its `<script>` from
      `apps/index.html`, `apps/psychosocial/trusty/index.html`,
      `apps/language/puzzy/index.html` and `apps/apps-graph.html`.
- [x] Update `tools/dev/checks/check-launcher-parity.py` to check links and
      coverage only, not the retired selector.
- [x] Create `tools/apps/field-palette.json`.
- [x] Create `tools/apps/v1/build-apps-tree.py`; regenerate
      `apps/apps-tree.html` by standard field, with the docs palette.
- [x] Record the reversal in `development/plans/frontend/analytics-rollout.md`.

### Phase 2 · `apps-full.html#all` uses fields; entrance keeps the old names (done 2026-12-08)

The same page has two surfaces: the intro splash and the grid/chips. The
splash is the exception; `#all` is a list.

- [x] **Data.** Added `field-<id>` classes to every `.tile` (including
      `details.tile-big`) using the mapping rule. The old `cat-*` classes stay
      untouched so the entrance filters still work.
- [x] **Field chips.** Added `.field-cats` with All fields + Metaphysics ·
      Science · Biology · Language · Psychosocial.
- [x] **State switch.** In `body:has(#all:target)` and
      `body:has(#cat-all:checked)`, the old chips, Inside subbuttons, Social
      subcategory row and topbar ALL are hidden; `.field-cats` is revealed.
- [x] **Filtering.** Each field radio hides tiles without its `field-*` class.
- [x] **Colour.** Tiles and `.child-btn` accents mix from the field colour in
      the #all state.
- [x] **Links.** Fixed `biology/fity.html` → `../docs/biology/fity/index.html`.
- [x] **Entrance.** The intro bands, names, colours and `#inside` / `#mating` /
      `#words` / `#social` / `#economy` links are unchanged.

**Acceptance met:** `#all` shows only the five field chips and field-coloured
tiles; base `apps-full.html` still shows Custom · Inside · Mating · Words ·
Social · Economy · Keys; `#inside` still filters the old grid.

### Phase 3 · One palette consumed everywhere

1. Make `docs/index.html` read the field list/colours from
   `field-palette.json` at build time (or generate its `:root` block from it).
2. Make `apps/apps-full.html` read the five field values from the palette for
   the `#all` view; keep the legacy entrance colours as a local, explicitly
   scoped map in the same file.
3. Update Appy, Wizy, Browsy, Nety and the remaining colour consumers to use
   the field tokens where they mean a field, and category tokens where they
   mean the entrance.
4. Add `field` to `routing.json` apps as a derived/optional key only after the
   consumers agree; the router stays colour-free and `category` becomes a
   legacy alias during the transition.

### Phase 4 · Vocabulary cleanup

- Update `development/standards/vocabulary.md#hats-colours`: the old table
  becomes the **entrance exception**, linked to the field palette; remove
  duplicate hex tables.
- Update `development/standards/frontend/frontend.md#routing-colours-optimisation-and-future-databases`
  and `apps.md#frontend-synonyms` to point at `field-palette.json`.
- Update `tools/apps/routing.json` `note` so it no longer implies that
  `mating/inside/ling/social/economy` are the public category names.
- Retire “frontend synonyms” as a separate vocabulary; keep aliases only in
  the palette.
- Add a checker: fail if `mating|inside|ling|social|economy` appears as a
  visible label outside `apps/apps-full.html`'s intro block.

### Phase 5 · Gates

- `python3 tools/apps/v1/build-apps-tree.py --check`
- `python3 tools/dev/checks/check-launcher-parity.py`
- `python3 tools/dev/checks/check-routing.py`
- `python3 tools/dev/checks/check-links.py --check`
- `html-validate apps/apps-tree.html apps/apps-full.html`
- Headless probes: 5 field chips in `#all`; no legacy chip visible there; the
  entrance still shows the legacy bands; tree shows 5 fields and 59 links.

## 5 · Decisions to confirm

1. **Economy** stays a Psychosocial child (current plan) or becomes a sixth
   field with its own colour?
2. ~~**Sys / dev tools** (Browsy, Nety, Wizy, Sety, Questy, demos) stay mapped
   to Psychosocial/Language by category fallback, or get a small `Systems`
   field?~~ **Resolved:** sys moved under `apps/language/sys/`; demos, Questy
   and Profily are catalogue-only and excluded from the tree.
3. **`#all` field chips** replace the legacy chips (current plan), or should
   the #all view keep the old chips and only recolour the tiles?
4. **Old entrance categories** keep exactly their current names/colours, or do
   they get a lighter “flexibility demo” treatment?

Until 1–4 are confirmed, do not run a bulk rewrite of `apps-full.html` or the
shared standards tables.
