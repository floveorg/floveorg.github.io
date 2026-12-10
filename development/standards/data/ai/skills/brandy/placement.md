# Placement · the four surfaces

```text
data/ai/skills/
├─ README.md · CONFIG.md · skills.md
├─ optimizy/SKILL.md                   level orchestrator
├─ jsony/SKILL.md · jsony/export-surface.md
├─ validaty/SKILL.md · updaty/SKILL.md
└─ optimizy/levels-detail.md      ✗    merged into optimizy/SKILL.md
├─ data/ai/skills/brandy/placement.md  ★ YOU
See also: ↑ data/content/json.md · → frontend.md#1318 · → ../../../../../../contract.md#the-floor
```

Stage 3 of [brandy](SKILL.md). Pick the type first (it sets the tree row, the
Types row, whether the app counts in `N apps` and whether it needs a launcher
tile), then write each surface.

## Card

Minimal in `apps/apps-full.html`: mark, name, slogan in `cube-tag`, category
pill, one line, `▶ Open`. Long copy is stage 4.

## Tree

One `<li>` in `development/index.html` under its category:
`<li><a class="tnode file" href="../../../../AI/<path>"><svg class="ic appic"><use href="#i-file"/></svg><code class="tname">App</code><em class="tpath"><folder>/</em></a></li>`
Launchers get `tnode file launcher`. Recount `N apps` from the `tnode file` rows
(launchers excluded) — a lazy count is the commonest defect.

## Types

A row in [Web → Types](https://flove.org/development/index.html#frontend)
with the matching `data-type`; bump `Launcher · N` and `All · N`.

## Launcher

A tile in the category launcher (`apps/language`, `psychosocial`, `economy`,
`metas`/`bio`). Inline the mark in the symbol's own viewBox; gradients don't
travel (use a solid accent); never anchor the insert on the first `</defs>` — it
belongs to the favicon data-URI.

## App tab

Replace `<link rel="icon">` with the mark's data-URI. Appy pages (`apps/language/sys/appy/`)
and `apps/bubbles.html` keep their own `#mark-<app>`; swap that body too, same
`id`.

The caption PNG (`development/addons/media/apps/captions/<app>.png`) is
regenerated on request, not here.
