---
name: newappy
description: >-
  Check one app's placement across routing, catalogue, tree, Types, launcher,
  nav tab, logos and apps/ pages — the app module of optimizy2, not a library
  audit. Use for /newappy <app> or --audit.
category: sys
checker_of:
  - https://flove.org/development/standards/data/ai/skills/brandy/placement.md#placement-the-four-surfaces
  - https://flove.org/development/standards/frontend/apps/apps.md#app-types
  - https://flove.org/development/standards/frontend/frontend.md#1310-nav-tab-title-app-flove-app-favicon-app-name-brand
---

# newappy — the new-app placement sweep

```text
data/ai/skills/
├─ README.md · CONFIG.md · skills.md
├─ newappy/SKILL.md · newappy/surfaces.md   ★ YOU
├─ jsony/SKILL.md · jsony/export-surface.md
├─ brandy/SKILL.md · brandy/placement.md
See also: ↑ apps/AGENTS.md#canonical-sources · → apps.md#app-types · → frontend.md#1310
```

An app is not placed until its id, name, mark and links appear in every surface
that lists apps of its type. **newappy is the app-placement module that
`optimizy2` runs on one `apps/` target**: it owns the order, the inventory and
the report for that app, never a library-wide compliance scan. It copies no
markup, no type table and no logo rule: every row in [surfaces.md](surfaces.md)
names its owner, and the rule stays there.

## What it is not

- Not a second registry. `tools/apps/routing.json` is canonical; the catalogue
  and the launcher are consumers.
- Not the logo pipeline. `brandy` owns sketch → study → placement; newappy
  places a **finished** mark and checks that no surface still carries a generic
  icon.
- Not the export audit. `jsony --app <id>` owns the portrait envelope.
- Not a copy of `jsony`'s backbone table. Routing, `flove-fields` and the Appy
  snapshot are `jsony`'s; newappy calls it instead of re-checking it.

## Inputs and modes

Ask for the app **id or file path**; resolve the id and category from
`tools/apps/routing.json` and the page's `flove-fields/1` manifest. If the app
has no routing row yet, propose the id from the manifest token or the filename
and **confirm it before writing**; the category stays pending. Never guess a
category — a new category is an owner decision, and the row waits with
`category: "TODO"`.

| Invocation | Runs |
|---|---|
| `/newappy <id\|file>` | audit one app, then apply the missing placements on confirmation |
| `/newappy --audit <id\|file>` | read-only report |
| `/newappy <a> <b> …` | explicit batch the user named; never automatic |

**When it runs.** `optimizy2` calls newappy only when the target is an app page
(`apps/**` with a `flove-fields` manifest). A page, tool, demo, `development/`
file or script gets its owner check instead — `validaty`, the content/doc gates
or `scripty` — and newappy reports `N/A`.

Read-only first. Canonical files change only after the report is accepted; the
one exception is a surface the owner explicitly asked to place in the same pass.

## Required surfaces

The full inventory and each "present when" test is [surfaces.md](surfaces.md).
The five groups:

1. **Backbone** — `routing.json`, `flove-fields` id, Appy `APP_ROUTING`; `jsony`.
2. **Catalogue, tree, launcher, logo study** — mark, tile, `tnode file`, custom
   launcher link, `<id>-logos.html`; [`brandy/placement.md`](https://flove.org/development/standards/data/ai/skills/brandy/placement.md#placement-the-four-surfaces).
3. **Types** — row and chip counts in `development/index.html`;
   [`apps.md#app-types`](https://flove.org/development/standards/frontend/apps/apps.md#app-types).
4. **Nav tab** — `<App> · FLOVE` and the app's own favicon;
   [`frontend.md#1310`](https://flove.org/development/standards/frontend/frontend.md#1310-nav-tab-title-app-flove-app-favicon-app-name-brand).
5. **Other `apps/` consumers** — graph, grid, Wizy, field page and docs, only
   where that surface lists apps of this type. Discover by `grep`; never invent a
   row to make the sweep look complete.

**Launcher links are designed, not dumped.** The parent launcher is a composed
page (orb, tile or row); the new link follows that page's own geometry and
carries the app's mark. A generic bullet or a copy-pasted sibling link is a
fail even when the href resolves.

## Routine

1. **Inventory.** `grep -rIl` the id and display name across `apps/`, `docs/`,
   `whole/` and `development/index.html`; classify each hit as a listed surface
   or an incidental mention ([surfaces.md](surfaces.md#discovery)).
2. **Type.** Read the type from the owner table in
   [`brandy/placement.md`](https://flove.org/development/standards/data/ai/skills/brandy/placement.md#placement-the-four-surfaces);
   it decides the tree treatment, the Types row, whether the app counts in
   `N apps` and whether it needs a launcher link. Never infer the type from the
   folder.
3. **Place in owner order.** Registry → fields/Appy → catalogue → tree → Types →
   launcher → nav tab → discovered consumers. Fix the `N apps` counts from the
   `tnode file` rows, launchers excluded.
4. **Verify.** Run the gates below; a green `jsony` does not prove the catalogue
   or the launcher.
5. **Report.** Table: surface · expected · found · owner · action. Read-only
   mode stops after the table.

## Batch, only when named

A batch is a user-named list, never a standing sweep. Run the same sweep per
app, but keep one matrix: rows = the named apps, columns = the surfaces above.
Apply registry first (one `routing.json` read), then catalogue/tree/Types, then
launchers and nav tabs, then discovered consumers. Re-run the gates once at the
end; re-count once, not per app. One `optimizy2` run never fans out to the rest
of the library.

## Gates

```sh
python3 tools/dev/checks/jsony.py --app <id>      # envelope + export surface
python3 tools/dev/checks/jsony.py --strict        # batch: backbone after the last app
python3 tools/dev/checks/check-routing.py         # routing + catalogue metadata
python3 tools/apps/v1/extract-fields.py --check
python3 tools/apps/v1/build-routing-index.py --check
python3 tools/dev/checks/check-links.py --check
python3 tools/dev/checks/validaty-static.py
```

Also assert the literal strings: `#mark-<id>` in the catalogue, `<id>` in
`APP_ROUTING`, `<App> · FLOVE` in the title, and the `<id>` in every launcher
the inventory named.

## PASS / FAIL

**PASS.** Id and category agree across routing, fields, Appy and Types; the mark
is in the catalogue, the tree and the launcher; the nav tab carries the app's
own favicon and `<App> · FLOVE`; every discovered consumer is either updated or
reported as intentionally not listing this app.

**FAIL.** A surface still shows a generic icon, a sibling's mark, a guessed
category, a stale `N apps`, a hand-added second registry, or a launcher link that
does not match the launcher's design.

## Boundaries

- **One target.** One `optimizy2` run checks the app in hand; no library-wide
  compliance report.
- **No silent canonical edits.** Report first; apply after confirmation.
- **One owner per fact.** Link the standard; never copy its table or markup.
- **No new registry or second app list.** If a consumer needs the app, add the
  link where that consumer already keeps its list.
- **Type is an owner decision.** `demo`, `page`, `launcher`, `skill` and
  `project` change which surfaces apply; do not force a standard row.
- **Secrets and URLs** — no secrets in routing URLs; no schema invention.

Standing rules: [standing rules](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01).
