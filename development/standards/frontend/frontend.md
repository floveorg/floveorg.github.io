<!-- CONTEXT:BEGIN
schema: flove-page/1
id: data/mds
path: development/standards/frontend/frontend.md
trunk: data
topic: data-depth
kind: topic
status: stable
html_place: ["#data"]
owns: ["MD sources", "library insights", "§13.8 counters", "§13.15 publish", "§13.24 routing colours"]
updated: 2026-11-25
read_next: ["#1312-model", "#1320-data-depth-levels", "#1318-stages-3-minimum-4-function-5-craft", "#138-counters", "#flove-publish-to-appy-1315", "#routing-colours-optimisation-and-future-databases"]
CONTEXT:END -->

# flove · Frontend standards — catalogue (§13)

```text
frontend/
├─ frontend.md                         §13 catalogue · §13.12 export owner  ★ YOU
├─ accessibility/accessibility.md      a11y pass owner
├─ experience/experience.md            §14 gates
├─ apps/apps.md                        app tree / shell / tiers
├─ summary.md                         §13.9 summary panel owner
├─ counters.md                   ✗     → frontend.md#138-counters
├─ publish.md                    ✗     → frontend.md#flove-publish-to-appy-1315
├─ routing-colours-db.md         ✗     → frontend.md#routing-colours-optimisation-and-future-databases
├─ export.md                     ✗     → frontend.md#1312-model
└─ optimizy-pass.md              ✗     removed, no home
See also: ↑ ../../../README.md · ↓ data/content/json.md · → data/ai/skills/optimizy/SKILL.md
```

The **single source of truth** for the *opt-in* patterns that flove frontends
adopt — the full harvested catalogue (§13), plus regions, elements and
implementation conventions.

- **Mandatory contract:** `../../../contract.md` (the values and the floor) — the
  non-negotiable core; tokens §13.19, the data-depth ladder §13.20, and the file skeleton §13.21 live here.
- **At-a-glance index / matrix:** `../../../README.md`. **Adoption per app:** `../experience.md`.
- **Index:** `../../../README.md`. **Philosophy:** `../../../contract.md#worldview`.
  **Architecture / backend:** `../systems.md`.

The `§13.x` labels are canonical and unchanged; references elsewhere resolve
here. **Trunk apps** (`apps/`) are the canonical spec — new patterns
mature there first, then other apps adopt them (each standard is opt-in per app
except Onboarding §13.6, which is mandatory family-wide). The **Solo** distro
(`apps/`) is the local-first fallback reference — see the Apps standard. If a standard outgrows this file, split it to
`Frontend/<topic>.md` and leave a pointer here + in `../../../README.md`.

## Section numbering procedure

When inserting, removing, or moving a numbered `§13.x` section in this file:

1. **Reserve before edit.** Grep the target number/label across active docs, Tracker data, and generated registries (`rg "§13\.20|13\.20 ·"`), and list every reference that will move.
2. **Renumber as a block.** Update the inserted section, every displaced heading, the intro pointer near the top of this file, and any in-file cross-references in the same change.
3. **Repoint active references.** Update active standards, skills, plans, and Tracker/task text that cite the old number. Do not silently leave stale `§13.x` labels.
4. **Treat generated/history separately.** Regenerated inventories/indexes get rebuilt by their normal flow; archives and historical snapshots keep old numbers unless there is a deliberate migration reason.
5. **Record the collision.** If a number changes meaning, add a short note in the commit/plan context so later audits know the old label moved, not vanished.

## Three axes of a frontend

| Axis | Question | Values |
|------|----------|--------|
| **tier** | how many features? | nano · mini · basic · normal · advanced · super · mega (nano/mega reserved) |
| **distro** | which runtime / qualities? | CSS-pure → JS (`flove.js`) → backend |
| **surface** | into which medium? | hardware · 2D · 3D · AR · VR |

They map onto the Tools tree of the coordinate system (Hardware·HTML·CSS·JS·Backend).
→ §13.1, §13.11.

---

## 13 · Frontend standards (harvested from the reference apps)

The **Central** apps are the canonical spec and the primary reference
implementation for reusable patterns. This section catalogues those patterns so
they can be adopted by other apps without re-deriving them. Where a pattern
matured first in the **Solo** distro, the Solo app remains the fallback
reference (see the Apps standard).

The list grows as new patterns mature and get extracted.

### 13.1 · Tier model

> The `§13.1` label is unchanged; the design sketch is not part of this trunk.

> **Trunk status (2026-11-15): not implemented here.** The tier model is a design
> sketch only. No app in this trunk carries a tier attribute, a tier switcher, a
> tier gate or a tier field; the mini → super variants survive as demos under
> `development/addons/demos/`, `apps/psychosocial/economy/dealy/`, `apps/language/puzzy/keys/` and `apps/language/sys/appy/`.
> Source history is owned by `development/plans/`.

### 13.2 · i18n — `.t-en` / `.t-es` + `#ui-lang-es`

Pure-CSS language switch. Two radios on the page:
```html
<input type="radio" name="ui-lang" id="ui-lang-en" class="ctl" checked>
<input type="radio" name="ui-lang" id="ui-lang-es" class="ctl">
```
Every translatable string is split into two siblings:
```html
<span class="t-en">All</span><span class="t-es">Todo</span>
```
The rule:
```css
.t-es{ display: none; }
body:has(#ui-lang-es:checked) .t-en{ display: none; }
body:has(#ui-lang-es:checked) .t-es{ display: inline; }
```
For CSS-pure tier files this is the canonical pattern. For `advanced`/
`super` (JS distro), the same markup is read by the `blogy-newlanguage`
form to produce translation seeds — `addnewlang` operates on `STRINGS`
extracted from the `.t-en` / `.t-es` pairs.

**When extending content:** every new visible string MUST be wrapped in
`.t-en` / `.t-es`. The corresponding `STRINGS` entry in the language
form must be added in the same change (see §13.3 sync rule).

Reference impl: `development/addons/demos/blogy-advanced-one.html` lines ~2955 (CSS)
and ~8754 (radios), `development/addons/demos/blogy-advanced-one.html` for the form.
(The line numbers cited are from the self-contained variant; the
canonical modular `index.html` uses the same pattern but its
line numbers will drift as the shared `flove.js` evolves.)

**Default language — pick once, applies family-wide.** The chosen
language is persisted under **one shared, app-agnostic key**: **`flove:lang`**
(`'en'`/`'es'`/…), a sibling of the `flove:<app>:…` F0 store keys (§10.3a)
but **deliberately not app-scoped** — every app reads and writes the *same*
key, so a single choice is the default across the whole family.

```js
// on change (worldball / radio):  localStorage.setItem('flove:lang', lang)
// on load (init):  const l = localStorage.getItem('flove:lang');
//                  if (l) { check #ui-lang-<l>; applyLang(); }
```

- **Entrance picker (first run).** On the launcher (`index.html`), if
  `flove:lang` is unset, show a §13.6 onboarding step — "Choose your
  language · Elige tu idioma 🌐" — and store the pick. Loud the first
  time, silent after; thereafter only the worldball changes it.
  - **Per-distribution landing override.** A standalone-distributed app may
    host the entrance itself instead of `index.html`. The **appy download**
    lands first on **`appy-mini`** (not the launcher) — so appy-mini carries
    the first-run language picker + global changers; on upgrade the landing
    moves to **`appy-basic`** (Go-home button + features intro). Same §13.2
    `flove:lang` + `?lang=` contract, different host. Spec:
- **Cross-app reach — origin vs `file://`.** localStorage is per-origin.
  Served from **one origin** (`flove.org`, §10.5) the key is shared →
  pick-once-applies-everywhere. As **separate `file://` files** the
  browser isolates storage, so add a **`?lang=<code>` URL handoff**:
  launcher/app links carry the code, the target reads the param first,
  applies it, and stores it locally — works fully offline.
- **Precedence:** `?lang=` URL param **>** stored `flove:lang` **>**
  **English** — the base language and the **default selection** (§13.2
  shows `.t-en` by default; the worldball starts on English).
- **Migration:** apps that today persist `translaty-lang` (e.g.
  `appy-mini.html`) standardize to `flove:lang`; `/translaty` reads both
  during the transition and writes only `flove:lang`.

The **`/translaty`** skill enforces this: the shared `flove:lang` key,
the load-time read + `applyLang()`, and the `?lang=` handoff, so every app
it touches shares one default.

**Entrance · the rainbow row.** **Language** is the lead control, styled as
a **rainbow "windy" button** — a flowing multi-colour gradient (the
worldball 🌐), **always available** (never gated, even at mini). Following
it, **the other seven features sit in a row, each taking one of the seven
rainbow colours in order** (red → violet): a single rainbow read left to
right. **Vizy** comes **after** the rainbow (beyond violet — its own
treatment), since it's the advanced-only one. Each card is gated to **its
own Navigation tier** (the per-element escalation scale, §13.1/§13.8):
below a tier's points threshold the card is **dimmed (~50% opacity) +
inert**, and a locked click says *"Earn more points for upgrading
Navigation."*; it lights to full colour the moment that tier is reached.
Same points economy as mini→basic→normal→advanced (§13.8 counters → gated
tier-pop · §13.13 threshold trigger).

**The seven rainbow cards** (colour ← order in the row):
- 🔴 **Offline** — offline-only mode (`flove:offline`); never touches the network. *(basic)*
- 🟠 **Profile** — your handle/identity (`flove:profile`); the basic info *Add profile* (§13.9) pulls into exports. *(basic)*
- 🟡 **MyWizy** *(seed-data)* — the local AI (F1, §10.6.4 / §15.1) that **seeds suggestions / starter data** while you fill forms. *(basic)*
- 🟢 **PRO** — the **full**-feature unlock across apps (`flove:pro`): PRO is to **full** what **mini** is to the minimal seed — the all-features end of the scale. *(full ⟷ mini)*
- 🔵 **Counters** — the §13.8 arcade counters. *(`normal`)*
- 🟣 **Sound** — the `flove.js` sound engine. *(`normal`)*
- 🟪 **Random** — randomize/shuffle (compass random, §13.4). *(`normal`)*

**After the rainbow — Vizy:** the visualization surface (charts / summary
Views, the `vizy` app) — activates at **`advanced`**.

So the row lights up by ascending tier: **language (mini, always) →
Offline · Profile · MyWizy · PRO (basic) → Counters · Sound · Random
(normal) → Vizy (advanced).**

> **Live card roster — see §13.6.** The seven-card list above is the
> earlier design; §13.6 carries the **later merged roster** (`Offline ·
> Nety · Profile · MyNet · MyWizy · Sety`, 2026-06-24). **PRO** is no
> longer a standalone colour card there — it became the **full**-feature
> tier unlock (PRO ⟷ mini, above); **MyNet** and **Nety** were added.

| Class / hook | Role |
|---|---|
| `entrance-row`, `lang-windy` | The single entrance row; `lang-windy` = the rainbow flowing-gradient language button (worldball). The "windy" animation pauses under `prefers-reduced-motion` (§6). |
| `entrance-feat`, `entrance-feat--rainbow`, `is-locked` | The seven rainbow feature cards (`--rainbow` carries the per-card colour by position); `is-locked` = dimmed (~50%) + inert until its tier is reached |
| `entrance-feat--vizy` | Vizy, placed after the rainbow (advanced-only) with its own beyond-violet treatment |
| `data-flove-gate="<tier>-nav"` | Per-card gate on a Navigation-tier threshold — `basic-nav` (Offline · Profile · MyWizy · PRO), `normal-nav` (Counters · Sound · Random), `advanced-nav` (Vizy) (§13.8/§13.13) |
| `entrance-gate-msg` | The "Earn more points for upgrading Navigation" line shown on a locked click |

**Add a language — self-serve translation prompt.** The entrance shows the
**languages already available** (the worldball options), and beside them a
**`+` button**. Tapping `+` opens a **list of all languages**; choosing one
**copies a plain-text translation prompt to the clipboard** — a
ready-to-paste instruction asking an AI to translate the app into that
language (the user runs it in their own AI; this is the self-serve
companion to the `/translaty` skill Claude runs). The copied text then
**appears in a panel below the button rows**, so the user can read/re-copy
it, with a **big `✕` to collapse it back**, and a **link to a short guide** on
doing the translation quickly and well — the user-facing companion to the
`/translaty` skill, whose canonical home is the flove blog (`flove.org/development/blog`).
Until that post exists, **omit the `…-doclink`** rather than ship a dead link.
**English is the default selection** (the base language).

| Class / hook | Role |
|---|---|
| `lang-available`, `lang-add`, `lang-add-btn` | The available-languages display + the **`+`** add-language button |
| `lang-add-list` | The pop-open list of all languages shown on `+`; selecting one fires the copy |
| `data-flove-lang-add="<code>"` | Selecting a language — copies the plain-text translation prompt for that language to the clipboard |
| `lang-prompt-panel`, `lang-prompt-text`, `lang-prompt-collapse`, `lang-prompt-doclink` | The panel below the rows holding the copied prompt; `…-collapse` = the big **✕**; `…-doclink` = the "how to translate quickly & well" guide link (→ `flove.org/development/blog`; omit until that post exists) |

**Launcher · "Go play".** The launcher carries a **Go play** button
(`go-play-btn` / `data-flove-go-play`) that jumps straight to **appy at the
tier the user is in — or will be in**: it resolves to `appy-mini` →
`appy-basic` → `appy-mini-full` … from their Navigation points (the same
threshold/upgrade economy as §13.8 / appy's `upgradeToBasic`/`upgradeToFull`,
`appy-mini.html:3395`). "Where you are" = current tier; "will be" = the next
tier if its threshold has just been crossed.

### 13.3 · Forms-en-iframe — user-extensible app

blogy ships four sibling form files, each opened by the parent via a
CSS-only modal (`<label for="new-X-modal">` + `:has(#new-X-modal:checked)`):

| Modal | File | What it extends |
|-------|------|-----------------|
| `#new-labeler-modal` | `blogy-newlabeler.html` | New stepper panel ("labeler") |
| `#new-wizard-modal` | `blogy-newwizard.html` | New content-injection wizard |
| `#new-language-modal` | `blogy-newlanguage.html` | New language pair |
| `#new-sound-modal` | `blogy-newsound.html` | New sound for an interaction |

The labeler/wizard rename was executed in blogy on 2026-05-23
(see §13.7 rule 4 for the cascade log).

The parent file is **0 JS** (CSS-pure tiers) or **shell-only JS**
(advanced/super). JS lives in the iframe forms — they may read/write
the parent via `window.parent` for live inject.

**Sync rule:** when adding visible content to the parent, sync the
sibling forms in the same turn:
- New i18n string → `STRINGS` entry in `newlanguage`.
- New stepper panel → `TEXT_VARS` field in `newlabeler` (label by panel
  name, not by step number — visual and DOM order may differ).
- New clickable interaction → key in `newsound` (and `CLASS_MAP` in
  the sound engine if a new prefix is introduced).
- New wizard → only if the wizard mechanics change (rare).

**Pattern reuse:** any app that wants to be user-extensible (custom
sections, languages, sounds) should adopt this 4-iframe shape. Apps
that don't need extension can skip it.

### 13.4 · Compass — re-presents the contents on the surface (pure CSS)

A small circular button in the topbar that reveals a row of layout
modes when clicked. The compass **re-presents the same content —
reordering it *or* re-sizing it — within the current surface** (§13.11);
it does *not* change the surface itself (that is the surface axis).
All CSS, no JS.

**The five canonical compass sub-icons (layout modes):** `list` ·
`random` · `cloud` · `bubbles` · `increase`. (list = ordered list view;
random = shuffled order; cloud = tag-cloud layout, re-flowed and packed
with *each item* sized by its own weight; bubbles = floating-bubble
layout; increase = the items shown **bigger or smaller individually**
according to some parameter applied to each one — the parameter is a
forward-looking hook, not fixed yet — keeping the current arrangement
but emphasising items by that value, unlike `cloud`'s tag-cloud re-flow.)
`list`/`random` reorder; `cloud`/`bubbles`/`increase` re-size or
re-place — both are "re-presenting" the same content. An app shows the
subset that makes sense for its content; the order above is canonical.
```html
<input type="checkbox" id="compass-open" class="ctl">
<div class="compass-wrap">
  <label class="compass-btn" for="compass-open" title="Display modes"
         aria-label="Display modes" tabindex="0"></label>
  <div class="mode-buttons">
    <input type="radio" name="disp-mode" id="disp-default" class="ctl" checked>
    <input type="radio" name="disp-mode" id="disp-random"  class="ctl">
    <!-- … more modes … -->
  </div>
</div>
```
`body:has(#compass-open:checked) .mode-buttons{ display: inline-flex; }`
reveals the row. Each `disp-<mode>` radio drives a layout-reorder
ruleset (`body:has(#disp-random:checked) .X{ order: N; }`).

**a11y.** Because the reorder is pure CSS `order:` (and the resize modes
are pure CSS too), the DOM — and therefore the tab and screen-reader
order — is unchanged. The compass is a *visual* re-presentation, not a
content edit, so the canonical reading order is always preserved; don't
push `order:` so far that keyboard focus jumps around incoherently
(§6 a11y floor).

**When to add:** apps with more than one valid presentation (ordering)
of the same content on the same surface. Apps with a single layout don't
need a compass.

**Best fit — medium-populated lists.** The compass earns its place on a
*moderately populated list of items* (roughly a handful to a few dozen):
few enough that reordering / resizing stays legible, many enough that
more than one arrangement is genuinely useful. On a tiny set there is
nothing to re-present; on a very large one the CSS reorder/resize turns
noisy. The ideal would be a compass that re-presents *any* DOM subtree
generically, but applying it across arbitrary elements is too costly —
per-element `order:` / sizing rulesets don't generalize cleanly in pure
CSS — so the standard scopes it to the app's main item list.

**Compass complexity levels (own scale — independent of the app's tier).**
The compass has its *own* mini→super ladder, **chosen separately from the
app's overall complexity tier** (§13.1). Each level = the level below + one
more mode:

| compass level | layout modes |
|---|---|
| **compass-mini** | `list · random` |
| **compass-basic** | + `cloud` |
| **compass-normal** | + `bubbles` |
| **compass-advanced** | the **5**: `list · random · cloud · bubbles · increase` |
| **compass-super** | the 5 + (future) backend-driven modes |

> **Composable.** A given app picks its compass level *à la carte*: e.g. a
> `blogy-mini` (overall mini app) may still carry a **`compass-advanced`**.
> This applies to standard elements in general — compass, menu (§13.5),
> stepper, summary… each has its own mini→super scale you add where you
> want, not locked to the app's overall tier. *(So the per-tier rows in the
> §13.5 topbar table are the **typical default** escalation, not a
> requirement.)*

Reference impl: `development/addons/demos/blogy-mini-css.html` lines ~181–308 (CSS) and
~854–932 (markup).

### 13.5 · Topbar

The sticky strip at the top of every flove app (the `.flove-bar` /
topbar). Which controls it carries is **itself a per-tier standard** —
the topbar grows with the tier, the same way the content does. blogy is
the reference; the escalation is:

| Topbar element | mini | basic | normal | advanced |
|----------------|:----:|:-----:|:------:|:--------:|
| App mark (inline SVG) | ✓ | ✓ | ✓ | ✓ |
| App title | ✓ | ✓ | ✓ | ✓ |
| Tier switcher (`tier-pop` / `level-pop`, §13.1) | ✓ | ✓ | ✓ | ✓ |
| Menu panel — opened by **logo/title click** (§13.7.13, *not* a ☰ button) | ✓ | ✓ | ✓ | ✓ |
| ⚙ `settings-btn` — topbar collapse (§13.7.13) | — | ✓ | — | ✓ |
| Tier badge | — | — | ✓ | ✓ |
| Compass — display modes (§13.4) | — | — | ✓ | ✓ |
| Magic labelers (✨ + labeler chips) | — | — | ✓ | ✓ |
| Magic-mode header variant · app-toggle | — | — | — | ✓ |

Read each tier's row as the **typical default** topbar for that tier
(not a hard requirement — see the composability note below):
`mini` = mark · title · tier-switcher · menu; `basic` keeps the same
menu and adds a setting row; `normal` adds the compass, magic labelers and
tier badge; `advanced` adds the magic-mode header variant and app
toggle. nano (0) carries no topbar (bare seed); super/mega inherit
advanced's topbar plus their backend affordances.

**Menu trigger (§13.7.13, canonical).** The dropdown menu opens on
**click of the logo (`mark-link`) or the title (`title-label`)** — both
are `for="d-menu"`; the `mark-link` is a `<label>`, not a reload `<a>`.
There is **no ☰ hamburger**. A separate **⚙ `settings-btn`** (reusing the
old `.menu-btn` size/shape) toggles `#topbar-collapsed`, hiding every
non-brand topbar child — it *replaced* the ☰ `menu-btn`, but it collapses
the bar, it does **not** open the menu.

**Menu complexity levels (own scale — independent of the app's tier).**
Like the compass (§13.4), the menu has its *own* mini→super ladder,
chosen separately from the app's overall tier.

**Two blocks — the same in EVERY menu tier.** A menu is always organized into
these two; higher levels add content within them, never new top-level sections:

1. **App** — this app + you:
   - **Why** — opens the app's **Why panel** (identity + value tags left, why
     phrases as slides right; §13.6.1).
   - **About** — opens the What panel; its bar carries **Reasons · Tour**
     (§13.6.1). Neither is a separate menu row.
   - **Profile** — to Appy (`apps/language/sys/appy/index.html`; Profily is the canonical
     profile app in `tools/apps/routing.json`).
2. **Flove section** — below the App block, in this order, with room to grow:
   - **Download App** — the app's file on GitHub (raw):
     `https://raw.githubusercontent.com/floveorg/floveorg.github.io/main/<app-path>`.
     It is the **first** row of the section, labelled **Download App**
     (ES: *Descargar app*).
   - **Parents** — the page's actual parent chain, **expanded by default**
     (`<details open>`), so the chain is visible without a second click.
     The chain runs category launcher → app launcher: Comby → **Language,
     Puzzy**; Daty → **Psychosocial, Trusty**; Goddy → **Metaphysics**.
     No root **Apps** row; a page with no parent links to **Flove.org**.
   - **Flove.org** — the site.
   - **Language** and **Theme** switches — moved here from the App block and
     placed side by side on one row at the end of the section.
   - Leave space for more rows; the section grows without changing the two-block
     shell.

Working demos of the whole section: `apps/metaphysics/goddy.html`,
`apps/psychosocial/trusty/daty.html`, `apps/language/puzzy/comby.html`
(Download App · Parents expanded · Flove.org).

**Why precedes About in every tier.** The nav tab keeps the app's own mark; the
flove sprout stays in the flove-bar, never in the tab title.

**Menu levels (structure constant, content grows):**

| menu level | App block | Flove section |
|---|---|---|
| **menu-mini** | Why · About (Reasons bar) · Profile (to Appy) | Download App (GitHub file) · Parents (expanded) · Flove.org · Language · Theme |
| **menu-basic** | (same) | + a setting if needed |
| **menu-normal** | (same) | + the app's own sub-views |
| **menu-advanced** | (same) | + full settings + Search |
| **menu-super** | (same) | + backend: certify · publish targets · web-of-trust |

*(menu-mini's content is fixed by Marc as the baseline; the basic→super
additions above are the proposed growth — refine per element as needed.)*

**Every page carries the same two-block shell** — apps, launchers, demos and
docs. The Flove section leaves space for more rows; no page is exempt.

**Launchers add the menu as one more highlighted item**, named after the
launcher (e.g. **Apps**, **Bio**, **Trusty**), in the launcher's own choice row
or as a fixed highlighted tile where the page has no row. Clicking it opens this
same two-block menu. The owner excludes the rainbow catalogue
(`apps-full.html`) and graph (`apps-graph.html`) from the tile. The category
launchers share `apps/launcher-menu.js`; `apps/index.html` carries its own
in-row tile.

**App actions stay in the App block.** Rows an app already had in its old top
menu — Export, Import, Expand/Collapse, Tips, Reset — keep working: they sit
after **Profile** under a thin divider, or move to the page where they already
have a home (Reset has its own row, §13.9). They never open a third block.
Force-dark apps keep Language but omit the Theme switch; there is no light
theme to switch to.

> **Composable** (same rule as §13.4): an app sets its menu level à la
> carte — e.g. a `blogy-mini` may carry a **`menu-normal`**. The §13.5
> topbar table above shows the *typical* pairing per tier; the actual
> compass-level and menu-level are picked independently.

The **behaviours** of these controls are specified in §10 (canonical):
🪄 Magic preposition-remix — §10.6.3, loop contract in
[`Frontend/summary.md#139-summary-panel`](summary.md#139-summary-panel);
header UX (logo-reload, filterable
categories, common + custom menu) — §10.8; six-button action bar — §10.6.
This subsection fixes *which controls appear at which tier*; §10 fixes
*how each behaves*.

### 13.6 · Onboarding paso-a-paso at first use

Every app must offer a step-by-step intro, **very visible the first
time** the user enters; available but discrete afterwards.
Implementation is free (overlay, modal, side panel, CSS-only tour) as
long as the "loud first time, ignorable after" contract is met.

Prefer CSS over JS. A `<details open>` collapsed after first dismiss,
or a `:has(#seen-intro:checked)` gate persisted via a CSS-only mechanism,
are valid pure-CSS approaches.

**The tour is ten slides:** the mark and name; what the app is in one phrase;
why it exists; how you start; the core interaction; what you keep (export);
privacy — everything on your device; sharing or inviting; tiers and limits
(including what it does not do yet); docs and the next step. Re-open it from
**Tour** in the About bar (§13.6.1). An app may add slides, never fewer. The stills in
`apps/apps-full.html` are catalogue media, not a tour.

#### 13.6.1 · Reasons · Why panel · About bar (2026-12-10)

**Reasons button.** Each press releases **two chips**. A chip travels for
**20 s** — twice the previous 10 s — and both leave **rightwards and upwards**
on different arcs (a steep right-up and a shallow right-up). The second chip
starts **3 s** after the first. Clicking a chip dismisses it early;
`prefers-reduced-motion` shows the chips static.

**Why panel.** The **Why** surface uses the `apps/apps-full.html` app-preview
shape, not a centred verse: a **left column** with the app's identity and its
value tags (the same tags as the app's cube in `apps-full`), and a **right
column** with the why phrases as a slide deck. The nav has **arrows only, no
text labels**, centred under the deck, and **wraps**: Next past the last slide
returns to the first; Previous before the first returns to the last.

**About bar.** The About panel carries **Reasons · Tour**. Tour opens the full
guided tour; Why in the menu opens the Why panel. These replace generic
Download/Play actions inside About; the canonical **Download App** menu row
(§13.5) stays in the menu.

**Tour card.** The tour card shows only the step title, the step text, the
dots and the arrows. No kicker line, no slide counter, no intro sentence.

This is the only standard declared as **mandatory across the family**
(2026-05-07). All other §13 items are opt-in patterns.

**Reference instance — appy two-moment intro (2026-06-24).** appy applies
the contract at **two** moments, each *loud once → then permanently
re-openable from **Tour** in the About bar — the standard slot, with
About; Language and Theme live in the Flove section (§13.5, §13.14). An app may
add a second entry point, but the menu is the canonical one:
- **`appy-mini`** (download first-landing): global changers shown loud, language
  first (`flove:lang`, §13.2); settles silent once a language is picked.
- **`appy-basic`** (upgrade landing, via `appyTransfer`): "features you reached"
  reveal + a permanent **Go home →** button (→ launcher `index.html`); loud once,
  gated by a one-time flag (`appy-basic-welcomed`).

The intros surface the **unified rainbow-card roadmap** — the §13.2 rainbow
cards merged with the diagonal.
**PRO reframed as the full-feature tier unlock — no longer a standalone
card (PRO ⟷ mini, §13.2); MyNet + Nety added.** Top-level colour cards, each carrying a
mini→super roadmap from the diagonal:
`Offline · Nety · Profile(←profily) · MyNet(←social) · MyWizy(←wizy) · Sety(←sety)`.
**Sety parents** the presentation/data sub-tree: `Sound · Random(→Counters, →Vizy) · Vizy`
(Vizy = shared capstone). **Sety activates at the `advanced` nav** (its children gate
advanced+; Vizy stays the `super` capstone). Locked rainbow cards stay **opacity-dimmed
and keep advertising their "upgrade Navigation" affordance** (not hidden; §13.8/§13.13).
This supersedes the standalone diagonal taxonomy for card UI.

### 13.7 · Canonical vocabulary → [`vocabulary.md`](../vocabulary.md)

> Full spec moved to its own chapter, **[`vocabulary.md`](../vocabulary.md)** (it outgrew this file). The `§13.7` label is unchanged.

<a id="138-counters"></a><a id="flove-counters-138"></a>

### 13.8 · Counters (floating arcade chips)

Three fixed bottom-left chips that track user engagement: **Clicks ·
Selections · Stars**. Hidden until each chip has ≥1 point; they count and
paint, and nothing gates on them (the old tier gate is removed — see §13.8.1
below).

**Markup (canonical):**

```html
<div class="float-counters" aria-live="polite">
  <div class="pc pc-clicks is-empty" id="chipClicks" title="Total clicks">
    <div class="pc-badge"><span class="pc-num" id="pointsClicks">0</span></div>
    <span class="pc-label">Clicks</span>
  </div>
  <div class="pc pc-sel is-empty" id="chipSelections" title="…">
    <div class="pc-badge"><span class="pc-num" id="pointsSelections">0</span></div>
    <span class="pc-label">Selections</span>
  </div>
  <div class="pc pc-stars is-empty" id="chipStars" title="…">
    <div class="pc-badge"><span class="pc-num" id="pointsStars">0</span></div>
    <span class="pc-label">Stars</span>
  </div>
</div>
```

**Vocabulary (`pc-*` family):**

| Class | Role |
|-------|------|
| `float-counters` | Fixed-position wrapper bottom-left, vertical flex |
| `pc` | One counter chip (clicks / sel / stars) |
| `pc.is-empty` | Hides the chip until it has ≥1 point |
| `pc.pulse` | Animation on increment (`ptPop` keyframes) |
| `pc-badge` | The shape (`clip-path` per type) with neutral fill + colour grow via `--col` custom prop |
| `pc-num` | The number text |
| `pc-label` | The lowercase label ("Clicks" / "Selections" / "Stars") |
| `pc-clicks` · `pc-sel` · `pc-stars` | Per-counter modifier — drives shape & colour |

Shapes (clip-path): clicks = dodecagon, selections = triangle,
stars = 5-pointed star. Colour fills (orange / orange / gold) grow
linearly with the count, saturating at the chip's growth-max.

**Canonical default saturation (Marc 2026-05-23):**

| Counter | Growth-max |
|---------|------------|
| Clicks | **100** |
| Selections | **100** |
| Stars | **5** |

These are the defaults all flove apps inherit. Apps may override per
chip if their UX needs different thresholds, but the defaults above are
the canonical reference, carried inline in the app that shows the chips
(Fivy is the live trunk example).

**Counting rules (declared by Marc 2026-05-23):**

| Counter | Rule |
|---------|------|
| **Clicks** | +1 on every click anywhere in the page (cumulative). |
| **Selections** | Live count of the currently-checked: hearts (`#rater-show-*`) + emojis (`name^="rate-"`) + labelers (`name="topbar-labeler"` non-none) + wizards (`name^="wizard-choice-"` non-none) + non-empty textareas. |
| **Stars** | Live count of non-empty textareas (whether typed by the user OR injected by a wizard). |

**JS module — `window.flove.counters`:**

| Member | Use |
|--------|-----|
| `refresh()` | Recompute and repaint all three chips |
| `clicks` (getter) | Cumulative click count |
| `selections` (getter) | Live selection count |
| `stars` (getter) | Live star count |
| `addClick()` | Manual hook to bump the click counter (e.g. for synthetic events) |

**Distro:**

- **Every app that shows counters** inlines the block with the rest of its
  common layer — there is no shared file to load (self-containment rule,
  2026-11-15). Fivy is the live reference: markup in `.float-counters`, module
  at the tail of its inlined `flove.js`.
- Apps that do not need counters simply omit the markup; nothing else changes.

**Collapse + timer toggles (Marc 2026-05-28):**

Two ~26 px round chips wrap the counter stack — both sit inside
`.float-counters` and share the badge palette (`#dcd5d5` neutral, accent
ink). They MUST be ~40 % smaller than the Clicks badge so they read as
satellites, not peers.

```html
<div class="float-counters" aria-live="polite">
  <div class="pc-advance-text" id="advanceText" hidden>…</div>
  <button class="pc-toggle pc-collapse" id="countersCollapse">−</button>
  <div class="pc pc-clicks …">…</div>
  <div class="pc pc-sel …">…</div>
  <div class="pc pc-stars …">…</div>
  <button class="pc-toggle pc-timer-toggle" id="timerToggle" aria-pressed="false">+</button>
  <div class="pc-timer" id="pcTimer" aria-live="polite">
    <div class="pc-timer__row"><span>Total</span><b id="timerTotal">0s</b></div>
    <div class="pc-timer__row"><span>Clicks</span><b id="timerClicks">0</b></div>
    <div class="pc-timer__row"><span>Avg gap</span><b id="timerAvg">—</b></div>
    <div class="pc-timer__row"><span>Last</span><b id="timerLast">—</b></div>
  </div>
  <button class="pc-toggle pc-expand" id="countersExpand">+</button>
</div>
```

| Class | Role |
|-------|------|
| `pc-toggle` | Base round 26 px chip (shared by collapse / timer / expand) |
| `pc-collapse` | "−" above the stack — adds `is-collapsed` to `.float-counters` |
| `pc-timer-toggle` | "+" below the stack — adds `is-on` to `#pcTimer`, flips its glyph to "−" |
| `pc-expand` | "+" shown only when `.float-counters.is-collapsed` — restores default state |
| `pc-timer` / `pc-timer__row` | Timer panel + its label/value rows |

Behaviour rules:

- **Collapse** (`pc-collapse` → `.is-collapsed`): hides the chips, the
  unlock text, the timer panel, and both `pc-collapse` / `pc-timer-toggle`
  themselves; leaves only `pc-expand`. Collapsing also force-hides the
  timer panel (do not preserve `is-on` across collapse).
- **Timer** (`pc-timer-toggle` → `pc-timer.is-on`): souls-style event
  log (each document click pushes `Date.now()` into a soft-capped 500-
  entry array). Rows: **Total** (`now − first`), **Clicks** (count),
  **Avg gap** (mean Δ between consecutive events, `—` until ≥ 2 events),
  **Last** (`now − last`). Tick `renderTimer` once per second while the
  panel is open; clear the interval when closed/collapsed. Duration
  format = the souls `fmtDuration` (sub-10 s shows `1.4s`, then `s` /
  `m s` / `h m`).
- **Click counting**: the toggle clicks DO count toward the page's
  cumulative `Clicks` counter (no `stopPropagation` on the buttons —
  consistent with "any click anywhere on the page").

Reference impl: the counters block at the tail of Fivy's inlined `flove.js`.
There is no shared timer module — each app keeps its own inline copy, which is
the self-containment rule.

#### 13.8.1 · Threshold unlocks — removed from the trunk (2026-11-15)

Counters used to drive WIP `tier-pop` unlocks (`clicks ≥ 20`,
`selections ≥ 10`, `stars ≥ 2`), a `.dl-btn` level message and an iframe
preview of the locked tier. **All of it is gone from this trunk**: the
`UNLOCK` map, `checkUnlocks()`, `showDlMessage()`, `openTierIframe()` /
`closeTierIframe()` and the `#unlockToast` / `#tierIframeOverlay` markup were
removed from `addons/code/js/flove.js` and from every inlined copy.

The counters themselves stay: they count and paint, nothing more. The gated
variant survives only in the demo sketch `development/addons/demos/`, which is not part of
the trunk. Source history is owned by `development/plans/`.

### 13.9 · Summary panel → `Frontend/summary.md`

> Full spec moved to its own chapter, **`Frontend/summary.md`** (it outgrew this file). The `§13.9` label is unchanged.

### 13.10 · Nav-tab title — `<App> · FLOVE` (app favicon · app name · brand)

The browser tab reads, left to right: **the app's own favicon**, then
the **app name**, then the brand **FLOVE**. So the `<title>` (the nav-tab
 label) is the **app name first**, a middle dot `·`, then `FLOVE`. The app
 name is in its natural display case; `FLOVE` is uppercase. The leading
 sprout glyph is **not** part of the tab title — the app's SVG mark is the
 favicon, and the flove sprout mark lives in the flove-bar.

```html
<!-- canonical -->
<title>Goddy · FLOVE</title>

<!-- NOT -->
<title>FLOVE · GODDY</title>       <!-- old order — superseded 2026-07-18 -->
<title>flove · Goddy</title>     <!-- older: sprout + wrong order -->
```

| Rule | Value |
|------|-------|
| Order | **app name → separator → brand** (app first) |
| Favicon | the **app's own** SVG mark = the tab icon (`<link rel="icon">`) |
| App token | app name in **display case** (e.g. `Goddy`, `Blogy`, `Keys`) |
| Separator | ` · ` (space · space, U+00B7 middle dot) |
| Brand token | `FLOVE` (uppercase), **last** |
| Leading glyph | none — no sprout glyph in the tab title |

This is **display text for the tab only**. It does NOT rename the app,
its files, the in-page `.flove-app-name`, or the lowercase brand used in
prose/`flove.css`. **Supersedes the earlier `FLOVE · <APP>` order
(2026-07-18).** Reference impl: `apps/goddy.html`.

<a id="app-metadata"></a>

#### 13.10.1 · App metadata — slogan, about, tour

Every app carries, at minimum, a **slogan** (one line, EN + ES) and an **about**
(one or two sentences). The **tour** is the ten-slide intro owned by §13.6.

| Piece | Canonical home | Rule |
|---|---|---|
| Slogan | `.cube-tag` in `apps/apps-full.html` | one line, `.en` + `.es`; display copy, never an id |
| About | `apps[].description` in `tools/apps/routing.json` | one or two sentences; the app page owns its bilingual rendering |
| Tour | each app's own intro, §13.6 | ten slides, re-openable from **Tour** in the About bar |

- **One home per piece.** The catalogue (`apps-full.html`) holds the slogan; the
  router (`routing.json`) holds the about; this section owns the rule and keeps
  no copy of the values.
- **The catalogue stills are not the tour.** The image slides in
  `apps/apps-full.html` are illustrative media; the ten slides live in the app.
- **Status is derived, not restated.** The 2026-11-15 audit found 15 apps
  without a slogan and no app with a complete ten-slide tour; per-app rows
  belong in Tracker, never in this page.
- Metadata coverage is checked by `tools/dev/checks/check-routing.py`: every
  routed app needs a non-empty `description` (about), and every catalogue
  `cube-tag` needs both language spans. Catalogue/router id or category drift
  is reported as a warning until the open questions in §13.24.8 are closed.

### 13.11 · Surfaces — hardware · 2D · 3D · AR · VR

A flove frontend is described by **three orthogonal axes**. The same
flove element (the content/data — see §3) is one thing; how it is
presented is three independent choices:

| Axis | Question | Values |
|------|----------|--------|
| **tier** (§13.1) | *how many features?* | mini · basic · normal · advanced · super |
| **distro** | *which runtime / backend?* | Solo · SoloRich · Central · CentralRich · Decentral (Nety) |
| **surface** | *into which medium is it rendered?* | **hardware · 2D · 3D · AR · VR** |

`surface` is the new axis: it names the **medium** the content is
rendered into, the way `tier` names the feature count and `distro`
names the runtime qualities. The three compose — in principle any tier
can target any surface — but **2D is the baseline** every tier already
targets, and the richer surfaces grow up from `advanced`.

**The distro axis.** Each distro offers all 5 tiers (mini→super); the backend depth varies, not the feature ceiling. Solo = self-contained per app, no external files. SoloRich = **archived from this trunk (2026-11-15)**: the enrichment loader (`flove-loader.js`) and its tier gate are not used by any app — Solo is fully self-contained with the common layer inlined; the loader survives only as a reference sketch. (If revived, its persistence was: libSQL via `@libsql/client`, fallback localStorage.) Central = FastAPI + Turso (SQLite-compatible HTTP API, serverless on Railway, `flove.org/api/*` via GitHub Pages proxy), shared libs in `addons/`, full CRUD, web-first. Central apps lighter (no topbar, flove.js injects bottom nav). CentralRich = FastAPI + PostgreSQL/JSONB. Decentral (Nety) = P2P network layer, SQLite per peer. DecentralRich = Turso — embedded replicas per peer + cloud sync. Solo/SoloRich live on `main`; Central on `central/` branch (full fork); CentralRich and Decentral/DecentralRich deferred. No MongoDB — Turso for serverless SQLite, PostgreSQL for CentralRich.

Do not confuse `surface` with the **Compass** (§13.4): the compass
re-*lays-out* the **same** medium (2D canonical vs. random vs. compact);
`surface` switches the **medium itself**. A surface switcher, when one
ships, is the natural big-sibling of the compass (same `compass-wrap`
popover pattern, one `disp-surface-<s>` radio per surface).

| Surface | Medium | flove approach | Status |
|---------|--------|----------------|--------|
| **hardware** | tangible — printed decks, cards, boards | export the element to a printable / foldable artifact for analog play; no screen | concept |
| **2D** | flat screen (HTML + CSS) | **the canonical surface** — single self-contained file, pure-CSS-first (§13 as a whole *is* the 2D standard) | shipping · reference |
| **3D** | in-browser 3D scene (WebGL) | Three.js / Babylon.js, glTF art; same element data, spatial layout | planned |
| **AR** | camera overlay (WebXR AR) | A-Frame / WebXR; the element anchored in real space | planned |
| **VR** | immersive headset (WebXR / OpenXR) | web: A-Frame / Three.js WebXR · native: Godot + Monado + godot-xr-tools; locomotion via arm-swing / walk-in-place | planned |

**Open-source-first (firm).** The non-2D surfaces follow the
free-as-in-freedom criterion: WebXR (A-Frame / Three.js / Babylon) for
browser 3D·AR·VR, Godot + Monado for native VR, glTF as the art bridge,
CC0 assets, libre hardware (Relativty / libsurvive / DIY ODT). The full
technology survey, incompatibilities and hardware notes live in the
research source; its owning record is in the plan register.

**blogy is the reference demo for this axis too** (Solo fallback reference —
the Central apps are the canonical spec). As surfaces are
built they ship as blogy variants (e.g. `blogy-3d` / `blogy-ar` /
`blogy-vr`, and a printable `blogy-hardware`), the same way blogy is
the reference for the tier ladder. 2D blogy (`development/addons/demos/*`) is the
shipping baseline; the rest are planned and grow from `advanced`.

**When to add a surface.** Only when the content genuinely gains from
the medium (spatial relations → 3D, situated overlay → AR, embodied
presence → VR, tactile/giftable → hardware). A flat list or form has no
reason to leave 2D — *slow it · flow it · love it* applies to surfaces
too: reach for the simplest medium that carries the meaning.

### 13.12 · Export & share contract — summary-model → portrait JSON

<a id="1312-model"></a><a id="1312-share"></a><a id="1312-renderer"></a>
<a id="1312-exceptions"></a><a id="1312-conformance"></a><a id="1312-distro"></a>
<a id="1312-analytics"></a>

Goddy is the reference. The `/jsony` skill audits this contract: `jsony --app <id>` for one app's surface, `--strict` for the backbone. The former `/exporty` skill is archived; its unique runtime checks — rendered card, full round-trip, card parity, share runtime and empty state — live in `data/ai/skills/jsony/export-surface.md`.

#### 13.12.1 · Model — summary section vs portrait file

| | What it is | Where it lives | Names |
|---|---|---|---|
| **Summary section** | the live panel an app builds from the filled fields: phrase, raters, views | inside the app; `window.floveSummary` exposes its model; Appy stores a published copy as `rec.portrait` | “summary”, `floveSummary`, `rec.portrait` |
| **Portrait file** | the export *from* that section: `flove-portrait/1` JSON with phrase + rows, plus the HTML card from the same rows | two downloaded files, `<app>-portrait.json` and `<app>-portrait.html`, re-importable and renderable | “portrait”, `flovePortrait`, `<app>-portrait.json` · `<app>-portrait.html` |

The model is **JSON plus an HTML card from the same rows**. Every app exports both by default: one `flove-portrait/1` JSON file and one `<app>-portrait.html` card generated in the same pass. An app with no visual card may omit HTML only as a documented exception; it is not the default. The former six-format contract survives only in the documented exceptions below. **Appy is the renderer of portraits**; a profile record stores the portrait (`rec.portrait`). Apps own the summary section; the file it emits is the portrait. The summary panel itself stays owned by §13.9 / `summary.md` and is not restated here.

Built once per export from the summary model:

```js
{
  schema: 'flove-portrait/1',
  app: '<slug>', version: 1,
  generatedAt: '<ISO>',
  lang: '<en|es|…>',
  phrase: '<one italic line>',          // the summary's live (or edited first) line
  rows: [ { key, kind, title, items[] } ],  // the extractive core
  summary: { text, edited: true },       // optional: the editable summary box
  words: [ … ],                          // flattened items (optional)
  completeness: { layers, total },
  stats: { … },                          // flat display counters (optional)
  analytics: { … },                      // run history (optional; shape in §13.17)
  consent: { share, purposes: ['self-reflection','export'] },
  source: { url }
}
```

`rows[]` is the only required payload beyond the identity fields; `phrase` and `words` feed the renderer. API: `window.flovePortrait.get / validate / consult / merge / selfTest / toSummary / toAgent`, with `window.flovePort`, `window.floveImport` and `window.floveSummary` as older fallbacks. JSON keys stay stable English; only prose follows the active language.

**Analytics block.** Run history rides in the same file as the optional `analytics` block, never as a second download. The block shape and the run schema are owned by [`summary.md#1317-analytics`](summary.md#1317-analytics); this section owns only its place in the envelope and its round-trip. `stats` stays a flat display snapshot; `analytics.runs` is the auditable history. An app with no run history omits the key — it never exports an empty array as a placeholder. Advice is derived on read and is **not** exported; only runs and their derived facts travel.

**Parity.** One row per filled item (or app-defined group), no invented data, no dropped items; empty fields are omitted, not exported as blanks. Re-import must return the same phrase and rows. When `analytics` is present, re-import must also return the same runs: validate `v`, migrate explicitly, and reject an unknown future `v` with a clear message rather than coercing it. A failed import leaves the existing history untouched. Export ordering is deterministic, so two exports of one run are byte-identical. **Hostile input.** `JSON.stringify` escapes; no manual string building for the portrait. **Filename.** `<app>-portrait.json`, with no localized suffix; Appy also accepts legacy `<app>-summary.json` uploads, matched by app slug.

#### 13.12.2 · Share

The summary row shows **Magic** then **Share**; the row shape is owned by `summary.md` §13.9, not copied here. **Save** is Share's first item and emits **Save JSON + Save HTML**, both generated from the same rows; an app that documents no visual card may omit the HTML item. On touch, Share calls the native sheet with the JSON file attached (`navigator.canShare({files})` → `share({files:[portrait]})`), with text-only share and clipboard as fallbacks; no HTML file is attached to Web Share. It may also attach a **JPG card** generated from the same rows for mobile apps that can only share images; the JSON stays the source and the JPG is derived-only. On desktop it opens the small menu — Save JSON · Save HTML · Email, plus whatever share targets the app offers — so saving is an option of Share, never its sibling. An app whose Summary is not a persistent panel may host the same two Save items in a floating dock; the items, filenames and rows do not change.

DOM hooks: `#floveSummaryMagic`, `#floveSummaryShare`, `#floveSummaryShareMenu`, `[data-action="save"]`, `[data-action="download"]`, `data-flove-save="json"` — `jsony --summary` reads them. **Share → Appy rollout (2026-11-17).** The standard-tier apps carry the inline `flove-appy-standard` action. It inserts an **Appy** item after Save JSON (or a fixed fallback control when the app's share UI predates the standard), validates `flovePortrait.get()`, writes one `via:'share'` record to `flove:appy:plays` and shows “Saved in your Appy profile · See profile”. The action never uploads: the click is consent and Appy re-validates on read.

#### 13.12.3 · Renderer

**Rendery** (`development/addons/rendery/index.html`) is the live view linked from Appy's Export — a single link, a separate tool, not Appy's renderer. It takes any `flove-portrait/1`, `flove-consult/1` or `flove-profile` JSON and renders **Card · Editorial · Compact**, a **data** view (bars + completeness ring), **JSON-LD / Turtle** linked data, and raw **JSON / XML**. The **default view is Card**: `<select id="viewMode">` has `card` selected and the URL fallback is `params.get('view') || 'card'`; `?view=editorial` / `?view=compact` or the dropdown override it. The Card is the portrait rendered from the same rows, which is why souls and keys open it with **◫ HTML view**. It toggles HTML/XML and **Save view** writes `<app>-portrait.html|xml`. It is a **view, not a format**: escape every value, run `source.url` through Rendery's `safeUrl()` (`/^https?:\/\//i` — no `javascript:` or `data:` source), and build the card from the same rows as the portrait. Appy play cards use their own internal renderer, not Rendery. The conformance smoke does not render a card.

#### 13.12.4 · Exceptions

`fivy` is the only app still in `EXPORT_EXCEPTIONS`: standard Magic · Share (JSON first) plus its separate generic card/ZIP exporter. `blogy` left the set on 2026-11-21: its Save bundle (md · csv · xml · html · jpg + ZIP), Publish row and format picker were removed; it now uses the standard Magic · Share surface with one `flove-portrait/1` download and `canShare({files})` on touch, and `jsony --app blogy` is clean. Its layered display (views, raters, insight cards) stays intact — narrowed by scoped CSS, not deleted. `keys` and `souls` are standard targets since 2026-11-17 with **Save JSON + Save HTML** from one model; the archived multi-format serializers (CSV, XML, JPG, `buildSummaryDocHTML`) stay archived. `worthing` follows the same two buttons and its saved HTML is its **axial view**, cloned from the live SVG. `fivy` has the same JSON/HTML pair alongside its separate exporter. Every envelope is the same `flove-portrait/1`, JSON is the first Save item, and `jsony --app` is clean for all of them. Legacy serializers may remain only to serve a documented exception. These are variants of **one** set: `jsony.py` keeps a single `EXPORT_EXCEPTIONS`, with no second list; the pages outside the contract below belong to the same set, and each page's type is in `development/index.html` → **Web → Apps** (`#web-apps`).

#### 13.12.5 · Runtime conformance

Every routing app with a real portrait bridge — manifest or not (`keys` has no `flove-fields`) — carries inline `window.flovePortrait.conformance()` (`data-flove-conformance`, generated by `tools/dev/build/inject-conformance.py`), returning `{ok, checks[], errors[], advisories[], coverage}`:

| Check | Level |
|---|---|
| `get()` returns an envelope · schema · app slug · `rows[]` | critical |
| `validate()` accepts it · row keys unique · no blank items · filled rows titled | critical |
| `consult()` returns `flove-consult/1` and a subset of `get().rows` | critical |
| filename `<app>-portrait.json` · blob MIME `application/json;charset=utf-8` | advisory |
| field-id coverage vs `floveFields()` (rows are semantic layers, not a field dump) | advisory |
| `merge()` accepts a probe row (`__conformance__`) without applying it | advisory |

**Summary box.** The summary exposes one editable box (all selections) with one global Copy at its bottom-right. Edits are an overlay: the first line becomes `phrase`, the whole text travels as `summary: {text, edited}`; the form fields stay the source of truth for the data. Goddy is the reference.

`development/addons/conformance.html` loads apps from `tools/apps/routing.json` in an iframe; `?app=<id>&auto=1` tests one, `?expand=1` opens the checks, `?skip=lowy,...` omits a blocking page. Serve over HTTP (`file://` iframes are opaque origins; Chrome needs `--allow-file-access-from-files`). An app that blocks its own thread can freeze the harness — reload and run the rest with `?skip=` or one at a time with `?app=`. **Green ≠ filled-data parity**: an empty app passes the envelope checks, so this is a smoke test, not the full round-trip. The rendered card and the real Appy round-trip stay in `jsony/export-surface.md`.

#### 13.12.6 · Pages outside the contract and distro

These routing entries are not summary apps and carry no `flovePortrait`; `jsony --app <id>` reports them as exempt:

| Page (routing id) | File | Why it is exempt |
|---|---|---|
| `puzzy` | `apps/language/puzzy/index.html` | launcher, no summary |
| `questy` | `development/standards/data/ai/skills/questy/index.html` | skill page as web app |
| `loly` | `projects/liberada/risa/index.html` | project site |
| `wizy` · `browsy` · `sety` · `nety` | `apps/sys/*.html` | sys surfaces, no summary |
| `chacrikun` · `electrorchestra` · `frotis` | root folders | project-folder apps |
| `vizy`, `vizy2` | `apps/language/puzzy/dev/*.html` | dev prototypes |
| `profily` | `development/addons/profily.html` | profile surface |
| `rewardy` | `apps/psychosocial/economy/dealy/rewardy.html` | rating playground |

This is a documentation list, not a wish list: remove a row when the page grows a real summary. `fity` is expected to gain one and is not listed. Each page's type is in the development index's app table — `development/index.html` → **Web → Apps** (`#web-apps`). **Distro / offline rule.** The portrait is generated client-side from inlined code; no runtime dependency and no build step. Apps stay single self-contained files and export works offline and from `file://` (download path).

### 13.13 · Locking — gate access to F0-mini files (method × trigger)

An **F0 package** is a set of self-contained HTML files the user already
holds on disk. **Locking** lets some of those files (or a whole subset)
require an unlock before they can be navigated: a gate panel sits at the
**top** of the file, the rest of the page is withheld below it, and the
file becomes navigable only once the gate opens. **Scope: the F0 minis**
(`mini` + `minifull`, §13.9) — locking is a mini-package capability, not
an advanced-tier one.

Locking has **two orthogonal axes** — pick one of each:

- **Method** = *how* the content is withheld (Low / Mid / High).
- **Trigger** = *what* opens the gate (a **pass**, or reaching a
  **threshold**). The trigger axis runs **parallel** to the method axis
  and is **fully independent** of it — either trigger may open any of
  Low / Mid / High.

> **Honesty rule.** Only **High** is real protection. Low and Mid are
> **deterrents** — the content is in the file the user holds, so
> view-source / devtools / disabling JS defeats them. Label them as
> "privacy by default", never as security. Do not imply a Low/Mid lock
> keeps a determined reader out.

**Axis 1 — Method (Low / Mid / High):**

| Level | Mechanism | Real protection? | Bypass |
|---|---|---|---|
| **Low** — hide-only | Content overlaid / blurred (`opacity:0`, `visibility:hidden`, or a covering panel); a pass field on top. The hide is **pure CSS**; any check is a thin JS compare (or none — purely a "are you sure" curtain). | ❌ deterrent only | view-source, or delete the overlay node |
| **Mid** — passphrase gate | JS checks an entered passphrase against a **stored hash** (never plaintext); content stays hidden until it matches, navigation is locked until then. The passphrase can come from anywhere the app likes — the **keys** app is just one *demo* of minting a memorable, shareable phrase; **the rule does not depend on it**. | ❌ stronger deterrent + real auth UX, but content is present in the file | view-source (content is gated, not encrypted) |
| **High** — encryption (Web Crypto) | Content shipped as **ciphertext** (AES-GCM; key derived from the passphrase via PBKDF2/Argon2). Without the pass there is literally nothing to read. **One passphrase can unlock a whole set** — derive one key and encrypt every file in the locked subset with it, or wrap a shared master key per file (package-level unlock). | ✅ genuine | none without the pass; **lose the pass = lose the content** — *unless* the user saved the optional **recovery phrase** (one-time mnemonic; added by the High demo add-on, below) |

**Axis 2 — Trigger (pass / threshold), parallel to method:**

| Trigger | Opens the gate when… | Works with |
|---|---|---|
| **Pass** | the user enters the correct passphrase (the keys-generated phrase for Mid; the decryption key for High). | Low / Mid / High |
| **Threshold** | a **counter / score** milestone is reached (§13.8 gated tier-pop — e.g. N stars/items), unlocking automatically. Same shape as appy's stars → `upgradeToFull` at 100⭐ (`appy-mini.html`). | **Low / Mid / High — freely**, independent of method. (Implementation note: at High the milestone releases the locally-held key — same crypto, key-on-device.) |

Pass and threshold can be combined (open by **either**) — the canonical
case below uses exactly that.

**Canonical use — `mini → minifull` progression.** The gate between a
`mini` and its `-full` variant is a lock: `minifull` (the fuller feature
set) stays withheld until the user **enters a pass** *or* **reaches a
threshold**. This unifies two existing patterns: the §13.8 counter-driven
*gated tier-pop* (threshold) and the appy `upgradeToFull`/`appyTransfer`
handoff (carry state across the unlock). The unlocked `minifull` re-derives
from the same local store (§13.9) — no data is lost across the gate.

**Worked flow — "generate once, crypt forever" (the recommended High path).**
This is the preferred shape when the upgrade unlocks a whole **set** of
files (e.g. the 7-app mini distro, hub = `appy-mini.html`). On the
**upgrade click**, instead of silently releasing an on-device key, the
gate asks the user to **own a passphrase**:

1. **Create or generate.** The user either types their own passphrase
   **or** taps *Generate* for a random one. **Each click of *Generate*
   yields a different password** (re-roll until one is liked — one shown
   at a time, *not* a list of many at once), with a **Copy** button to
   stash the current one.
2. **Enable.** An **Enable** button sits below the create/generate area.
   On click it **decrypts the rest of the files** in the set with that one
   passphrase (single-pass-for-a-set, `data-flove-lock-set`), then shows:
   > *"Enjoy more features from now. You can also change and use this
   > password for crypting all your files when you close your session."*
3. **One pass, both directions.** That same passphrase is the user's
   **crypter pass**: it decrypted the initial set **and** is reused to
   **(re-)encrypt all their files later** (e.g. on session close / leaving
   the device). Entered **once**; not re-prompted per file.
4. **Change it in account.** Account/settings carries a **"change apps
   crypter pass"** field — rotating it re-wraps the key / re-encrypts the
   set under the new passphrase.
5. **Crypt on exit.** The same account section carries a **"Crypt on
   exit"** button, captioned below:
   > *"Leave all encrypted when you close, add the password to decrypt
   > it."*
   When armed, the whole set is (re-)encrypted under the crypter pass on
   session close, so on the next open everything is ciphertext again until
   the pass is entered — closing the "generate once, crypt forever" loop.

**Why this is the best plan.** Because the secret is now **user-owned**
(typed or generated-then-copied), this is **genuine High** protection — it
fixes the honesty catch of a pure auto-unlock (where the key, shipping
on-device, protects nothing from the holder). The user holds the key; the
files at rest are real ciphertext.

**Minimum baseline — always reachable.** The pass-key strategy is present
in **every file anyway, as a minimum version**: absent a user passphrase,
a file still carries the on-device auto-unlock (key-on-device, Low/Mid
grade — deterrent, see the honesty rule). Setting/generating a user pass
**elevates that same hook to real High**. So locking degrades gracefully:
every file is at least minimally gated, and opts up to true encryption the
moment the user owns a pass — no file is ever left with *no* lock hook.

**Markup / vocabulary (the `flove-lock` pattern):**

| Class / hook | Role |
|---|---|
| `flove-lock`, `lock-gate` | The gate panel pinned at the top of a locked file; holds the pass field + the unlock affordance |
| `lock-level--low` / `--mid` / `--high` | Method marker on the gate (drives the CSS hide and which JS path runs) |
| `lock-veil` | The element that withholds the page below (`opacity`/`visibility`/cover) at Low; absent at High (content isn't even in the DOM until decrypted) |
| `lock-pass`, `lock-pass-hint` | Passphrase input + its caption (any source; keys app is only a demo) |
| `lock-pass-gen`, `lock-pass-copy` | *Generate* re-roll button (each click overwrites the field with a **different** random password — one at a time, not a list) + the **Copy** button for the current value |
| `lock-enable`, `data-flove-lock-enable` | The **Enable** button below create/generate — decrypts the set, then shows the "you can **also** change & reuse this pass for crypting on session close" note |
| `lock-threshold`, `lock-progress` | Optional threshold readout — how close the counter is to auto-unlock (§13.8) |
| `data-flove-lock="low\|mid\|high"` | Method hook — bound by the gate script |
| `data-flove-unlock="pass\|threshold\|either"` | Trigger hook — declares what opens this gate |
| `data-flove-lock-set="<id>"` | Marks files that share **one** passphrase/key (the single-pass-for-a-set, High) |
| `lock-crypter-pass`, `data-flove-crypter-pass` | The account/settings **"change apps crypter pass"** field — rotates the one passphrase that (de/re)crypts the whole set |
| `lock-crypt-exit`, `lock-crypt-exit-hint`, `data-flove-crypt-exit` | The account **"Crypt on exit"** button + its caption "Leave all encrypted when you close, add the password to decrypt it" — arms re-encryption of the whole set under the crypter pass on session close |

The F0 launcher/index marks locked entries (🔒) and, where a threshold
applies, may show progress toward the unlock.

**High demo add-on — `Enable login` (F0/F1, recovery + multiuser).** The
reference implementation of this **High** path ships as the optional
**private add-on** to F0/F1. It is the one-button surface the simplification asks for
(`lock-enable` "Enable login" + `lock-crypt-exit` + `lock-crypter-pass`),
**pinned to appy's Privacy tab** (`#tab-privacy` / `switchTab('privacy')` in
`appy-mini`/`appy-basic`, today a hidden placeholder it un-hides + fills),
realised as **always-encrypted-at-rest content/data in
browser storage** (a static `.html` can't rewrite itself on close; the file is
a decrypting shell over an AES-GCM blob). Two refinements it adds to the model
above:

- **Optional recovery phrase.** On Enable the user is shown a one-time
  BIP39-style mnemonic that **independently wraps the data key**, so a
  forgotten crypter pass is survivable (set a new pass from the phrase). This
  relaxes "lose the pass = lose the content" **only when** the phrase was saved
  — itself a second secret to guard. The crypter pass derives a KEK that wraps a
  random data key, so *changing the pass only re-wraps the key* (no bulk
  re-encrypt).
- **Multiuser = copied folders.** A multiuser distro is **N copied whole
  folders**, each with its **own crypter pass + own encrypted data** (no in-app
  user picker — you open your folder). Since browser storage is **per-origin**,
  each copy carries a distinct **`distroId`**; the lock layer namespaces its
  ciphertext by it and derives the key only from that copy's pass, so copies in
  the same browser stay mutually unreadable. *Pack mechanics (copy count,
  generation, labelling) are a deferred follow-up spec.*

**keys app = implementation demo only.** The locking rule is
**self-contained and depends on no keys file.** `apps/language/puzzy/index.html`
and its raw mode `development/addons/demos/keys-advanced-raw.html` are merely a *reference demo* of
one way to mint a passphrase — the triads/combinations the app builds
become a memorable, shareable phrase. Any app may generate or accept a
passphrase its own way; keys is an example, not a requirement. Net-new
there — no lock/crypto exists in those files yet.

**CSS-over-JS.** Low's hide is CSS (`opacity`/`visibility` + the §6 a11y
rule: closed gate is `inert`/`visibility:hidden` so withheld content
leaves the a11y tree). Mid (hash check) and High (Web Crypto) **require
JS** — a justified exception (§3): a secret check and decryption cannot be
expressed in CSS. All of it stays **inline, single-file, offline / `file://`**
(no external module), consistent with §13.9's inline-is-the-rule.

**Cross-refs:** §13.1 (tiers + `-raw` mode), §13.8 (counters → gated
tier-pop = the threshold trigger), §13.9 (F0 minis, local store, the
`-one`/`minifull` naming), §10.5 (shared origin — a lock guards only its
own file's view, never other apps' data), §13.12 (a High-locked file
**exports as ciphertext** until decrypted).

### 13.14 · Contrast · theme switcher — `flove:theme` (2026-07-18)

A standard **light ↔ dark appearance toggle**, offered as a switch in the
Flove section beside Language (the ◐ control, §13.5/§13.7). It
mirrors the language switcher (§13.2): an **OS-aware default** plus a
manual override, persisted under **one shared, app-agnostic key** so the
choice carries across the whole family.

**Mechanism (CSS-first — JS only for the click + persistence, §3):**

1. **Palettes in CSS.** Ship a light `:root` palette as the base, and a
   dark palette under `@media (prefers-color-scheme: dark)` — so with no
   choice made, the app **follows the OS**.
2. **Manual override.** `:root[data-theme="light"]` and
   `:root[data-theme="dark"]` force a theme regardless of the OS.
3. **The control.** A ◐ button (`aria-label="Toggle theme"`). On click,
   read the **effective** current theme — `data-theme` if set, else the
   media-query result — and flip to the opposite:

   ```js
   const KEY = 'flove:theme';                       // shared, family-wide
   const saved = localStorage.getItem(KEY);
   if (saved) document.documentElement.dataset.theme = saved;   // on load
   btn.onclick = () => {
     const cur = document.documentElement.dataset.theme
       || (matchMedia('(prefers-color-scheme:dark)').matches ? 'dark' : 'light');
     const next = cur === 'dark' ? 'light' : 'dark';
     document.documentElement.dataset.theme = next;
     localStorage.setItem(KEY, next);
     // if the page advertises one, keep <meta name="theme-color"> in sync
   };
   ```

4. **Persistence.** Shared key **`flove:theme`** in `localStorage`
   (`light` | `dark`; **unset = follow OS**) — the exact parallel of
   `flove:lang` (§13.2), so setting the theme in one app carries to the
   next. Do **not** namespace it per app.

| Rule | Value |
|------|-------|
| States | **light ↔ dark** (2-state); unset = **auto / OS** |
| Default | `@media (prefers-color-scheme: dark)` — respects the OS |
| Override | `:root[data-theme="light" \| "dark"]` |
| Control | ◐ switch in the Flove section, beside Language |
| Key | **`flove:theme`** (shared, family-wide — like `flove:lang`) |
| theme-color | update `<meta name="theme-color">` on toggle if present |

Each app supplies its **own two palettes** (its light look and its dark
look — e.g. psychosocial's *night/dawn* is that app's flavor of dark/light).
The switcher is the shared mechanism; the palettes are the app's own.
**Reference impl:** `apps/psychosocial/economy/lowy.html`. Roll-out is app-by-app
(harmonize any existing per-app theme key to `flove:theme`).

<a id="flove-publish-to-appy-1315"></a>

### 13.15 · Publish to Appy — portrait → profile

One **shared contract** so every flove app hands its result to the user's
**Appy** profile the same way. Phase 0/1, **no backend**: the app exports its
`flove-portrait/1` JSON and the user drops it on Appy, which stores it locally
(`flove:appy:plays`, one record per play, field `portrait`).

> **The app-side writer bridge is archived.** Apps no longer inline a
> `data-flove-publish` bridge; their summary section offers **Magic · Share**
> with Save JSON first, and the portrait file is the transfer. Appy still ships
> its **reader** (same API names) so older pages and the profile view keep
> working.

**The path.** Two paths, same portrait:

1. **Share → Appy (one click).** The app validates its own
   `flove-portrait/1`, writes one play (`via:'share'`) to `flove:appy:plays`,
   and shows **"Saved in your Appy profile · See profile"**. No extra confirm —
   the click is the consent. Appy re-validates on read and **renders the card
   automatically** (no raw-JSON view). If local storage is blocked, the app
   falls back to Save JSON + upload. On `file://` (per-file storage) the app
   opens Appy and hands the play over by `postMessage`, so the profile is
   actually updated there.
2. **Manual.** Download `<app>-portrait.json` (§13.12) and drop it on Appy's
   **"Upload played app here"**. This is the durable fallback everywhere,
   including `file://` and private windows.

That file is the **portrait exported from the app's summary section** — Appy
renders portraits; the summary stays in the app and travels to the profile as
the play's `portrait`.

**WRITER contract (an app that exports).** The summary section exposes
**Magic · Share** with **Save JSON** first (§13.9), producing
`<app>-portrait.json` from `window.flovePortrait.get()` (falling back to
`window.floveSummary` only for older apps). **Send to Appy** is the second
Share item. The old inlined `data-flove-publish` trio stays archived; the
one-click write lives in the app's Share action, not in a separate bridge.

Optional richer agent payload: `window.floveAgentBlock = (portrait) => ({
prompt, schema, context, suggestions })` — used when Appy hands a portrait to an
agent.

**Reader (Appy).** `apps/language/sys/appy/index.html` renders any uploaded portrait,
stores every play in `flove:appy:plays`, and shows the profile. A play opens as
the **rendered flove card** (auto-render), not as raw JSON; the bridge API
(`window.floveAppy.read/played/publish/clear`) remains for pages that include
it, and auto-sync is a convenience over the upload — never the only path.
Downloads stay current by re-downloading; the stored profile updates on upload.

**Reference:** `apps/language/sys/appy/index.html` (the reader + profile store) ·
`apps/language/sys/appy/appy-mini.html` (the compact reader) · `apps/metaphysics/goddy.html` (a
working portrait exporter).

### 13.16 · CSS pattern catalog — shared interaction classes

Reusable CSS patterns extracted from flove apps. These classes are available
in `flove.css` (full) and should be used instead of redefining equivalent
styles per-app.

#### Focus ring (`.flove-focus:focus`)

```css
.flove-focus:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 3px var(--glow-a);
}
```

Use on any interactive element (inputs, textareas, selects, buttons) that
needs a visible focus state. Satisfies the contract's accessibility floor.

#### Selected state (`.flove-selected`)

```css
.flove-selected {
  background: var(--accent);
  color: var(--bg);
  border-color: var(--accent);
  font-weight: 600;
}
```

Use on buttons/options that are in the "active" or "chosen" state. Toggle
via JS (`el.classList.toggle('flove-selected')`).

#### Hover lift (`.flove-lift`)

```css
.flove-lift { transition: transform .15s ease, box-shadow .15s ease; }
.flove-lift:hover { transform: translateY(-1px); box-shadow: 0 4px 12px -4px rgba(0,0,0,.2); }
```

Use on cards or buttons that should subtly lift on hover.

#### Section label (`.flove-section-label`)

```css
.flove-section-label {
  font-size: 0.72rem; color: var(--muted);
  text-transform: uppercase; letter-spacing: 0.08em;
  margin-bottom: 0.4rem;
}
```

Use for small uppercase labels above option groups or config sections.

#### Tiered CSS imports

Apps should import the lightest CSS that covers their needs:

| Tier | Import | Lines | Covers |
|------|--------|-------|--------|
| nano/mini | `flove-base.css` | ~90 | reset, tokens, utilities |
| basic/normal | `flove-base.css` + local forms | ~90 + app CSS | + form fields |
| advanced/super | `flove.css` | ~883 | full design system |

Questy (a forms-heavy dev tool) demonstrates the pattern: it imports
`flove-base.css` and keeps ~300 lines of component-specific CSS, avoiding
the ~580 lines of unused layout/nav/feed CSS from the full `flove.css`.

**Collapsed-but-rendered panels stay out of the a11y tree.** A panel hidden via
`max-width:0` / `opacity:0` / `transform` (not `display:none`) keeps its focusable
controls in the tab order and the screen-reader tree while invisible. Remove them
when closed: **JS builds** mirror the toggle with `el.inert = !open` (CSS cannot
toggle `inert`; reference `worthing.html` `.magic-arms` ↔ `#magic-open`);
**CSS-pure builds** add `visibility:hidden` to the closed state (plus
`visibility 0s linear <dur>` on the close transition so the animation is not cut).
Panels already `display:none` when closed need nothing.

<a id="1317-transparent-stats"></a>
### 13.17 · Analytics — transparent stats, depth A1–A5 → `Frontend/summary.md#1317-analytics`

> Full spec moved to the Summary chapter, where the stats panel lives; the
> `§13.17` label is unchanged. The analytics contract (model, A1–A5 depth,
> measurement schema, facts/insight/advice, persistence/export/consent) is
> owned by [`Frontend/summary.md#1317-analytics`](summary.md#1317-analytics).
> Per-page gate: [`experience.md#exp-analytics`](experience/experience.md#exp-analytics).
> Runner: [`analyty`](https://flove.org/development/standards/data/ai/skills/analyty/SKILL.md)
> (read-only audit, `analyty1–5`).
> App example: [`apps/metaphysics/cathy-analytics.md`](https://flove.org/apps/metaphysics/cathy-analytics.md).

### 13.18 · Stages — 3 minimum · 4 function · 5 craft

The bar `optimizy3` checks. **Level 3 is the minimum usability of flove**: if a
row's minimum is missing, the app does not pass. Level 4 adds a concrete deeper
job per section; level 5 is the finished craft. Skip sections the app does not
have, and say so.

The a11y floor in [`contract.md#the-floor`](https://flove.org/contract.md#the-floor) and the analytics in [`summary.md#1317-analytics`](summary.md#1317-analytics) are part of every
minimum. A dash means the section is not required at that level; if the app ships
it, it must still be usable.

**Status survey:** the level 4–5 per-app confirmation pass is UX01 in the Tracker register; Tracker filter:
[frontend · tours](https://flove.org/development/index.html#frontend).
Section-level UX status remains in `development/index.html` (`#data-ux`); applied-pass evidence is recorded with each stage ledger, in a single per-file record owned by the executor skill.

| Section | 3 · Minimum | 4 · Function | 5 · Craft | Handler in optimizy |
|---|---|---|---|---|
| **Identity & tokens** | App mark = favicon; `<App> · FLOVE`; accent/signal, radii and easing from tokens; no invented accent, radius or easing. | Per-app accent/ink harmony on every surface; the same tokens in icons and exports. | Elevation, texture and motion tuned per surface without adding a new language. | `optimizy1` · validaty · §13.19 |
| **Self-contained** | One self-contained file; no external fetch for core use; works offline; no CDN. | Install/PWA where the app claims it; cached shell; no blocked first paint. | Offline recovery and background refresh where the app needs it. | `optimizy1` · artifact probe · `optimizy4/5` |
| **Persistence** | States what survives a reload; reset clears only its own `flove:<app>*` keys; no silent data loss. | Draft/autosave and undo for long forms; export before a destructive reset. | Versioned migration and a backup/restore path. | `optimizy2` · export · `optimizy4/5` |
| **Menu** | One topbar; mark + `<App> · FLOVE`; logo/title opens; every item reachable by keyboard; Esc / outside closes; focus returns to the trigger. | Why · About (Reasons bar) · Profile; Flove section = Download App · Parents (expanded) · Flove.org · Language/Theme; state remembered. | More rows in the Flove section; no layout shift. | `optimizy1` · validaty · §13.5 |
| **Tour** | Ten slides; loud the first time, re-openable from **Tour** in the About bar; keyboard and close work; progress shown. | Skip and resume; remembers "seen"; reduced-motion safe. | Contextual entry from each section; the tour updates with new features. | `optimizy1` · validaty · §13.6 |
| **Metadata** | `<title>App · FLOVE</title>`; one-line description; app-mark favicon; `lang`; basic Open Graph. | OG image/card; canonical URL; slogan and about match `flove-fields`. | Share preview tested; localized metadata; no stale title or description. | `optimizy2` · jsony · §13.10 |
| **Stats** | Local only; total time; reset clears only the app's keys; honest copy; no network. | Per-section breakdown, one insight, counters and checks; works offline. | Trends and comparisons; export or clear per section; privacy statement in the app. | `optimizy3–5` · analyty · §13.17 · [`summary.md#1317-analytics`](summary.md#1317-analytics) |
| **Summary** | Selections visible; empty state; no dead end. | Portrait export; re-entry; copy and share. | Live preview, undo, jump to the section that needs attention. | `optimizy2` · export · §13.9 |
| **Export/share** | Save/download works; valid JSON. | Import round-trip; native share; stable filename and date. | QR/link, schema version, recovery from a failed import. | `optimizy2` · `jsony --app` · §13.12 |
| **Forms** | Labels, required marks, visible error text, focus to the first error. | Validate on blur; draft/autosave; undo. | Inline help, smart defaults, progress, no data loss offline. | `optimizy1` · validaty · §13.3 |
| **Theme** | Switcher; both themes readable; choice persists. | Respects the system theme; no flash; contrast proven in both. | Accent harmony; images and illustrations adapt to the ground. | `optimizy1` · validaty · §13.14 |
| **Language** | `.t-en` / `.t-es` spans; worldball; choice persists; no untranslated leftovers. | Fallback chain; metadata localized; RTL-ready where needed. | Per-app memory; language in share links; typography per locale. | `optimizy1` · validaty (i18n readiness) · §13.2; language polish separate |
| **States** | Empty, loading and error states are visible and actionable. | Retry and recovery; offline notice; no layout shift. | Skeleton/optimistic UI; reduced-motion variants; graceful degradation. | `optimizy1` · validaty · `optimizy4/5` |
| **Navigation** | Back/home always works; no dead ends; focus order; deep links. | History, tabs and compass where the app has them; position remembered. | Transitions, restored scroll, shareable state. | `optimizy1` · selector probe · `optimizy3–5` |
| **Compass** | — | Present where the app has several views; keyboard reachable; no focus trap. | Remembers the last view; re-presents without reload; shares state. | `optimizy4/5` · §13.4 |
| **Counters** | — | Floating chips are labeled, local and never gate content. | Trends and insights; per-counter reset; reduced-motion safe. | `optimizy4/5` · §13.8 |
| **Publish (database)** | — | Share → Appy / database hand-off works; the record is valid and re-openable. | Auto-render and import round-trip; clear failure recovery. | `optimizy2` · jsony · `optimizy4/5` · §13.15 |
| **Locking / tiers** | — | — | Gates explained, keyboard reachable, no dead end, clear upgrade path. | `optimizy5` · §13.13 |

**Handler column.** It names the skill or rule that handles each area *inside the
optimizy calls*; it adds no ladder. `optimizy1` = Clean (`simplify` · `validaty` ·
`code-review` plus the artifact/selector probes), `optimizy2` = Data & backbone
(`export` · `jsony`), `optimizy3` = the minimum audit, `optimizy4` = function plus
the flove `pct` sweep, `optimizy5` = craft and the asset-weight audit. A § number
points to the standard detail that owns the area. Copy and language polish
(`texty`, `translaty`) are no longer part of optimizy; they belong to separate
categories.

**Metadata.** `<title>App · FLOVE</title>` (§13.10); a one-line
`<meta name="description">` carrying the slogan; the app's own mark as a data-URI
favicon; an Open Graph card (`og:title`, `og:description`, `og:image`) when the
app is shared; and the same slogan/about words in its `flove-fields` manifest.

## How the levels map

- **3 · Minimum** — every applicable row's minimum column is present. A missing
  minimum fails the level; report the row, do not silently redesign.
- **4 · Function** — each applicable section does its concrete level-4 job.
- **5 · Craft** — the level-5 versions, plus a prioritized recommendation list
  (impact × effort) for anything left.

`optimizy3` audits against this section; `optimizy4` and `optimizy5` implement its
concrete level-4 and level-5 features per section.

<a id="effort-chips"></a>

**Effort chip colours (Tracker view).** Colour encodes effort, not state:
`easiest` (1) and `medium` (3) carry no chip colour until a task carries them;
`easy` (2) is green, `hard` (4) yellow, `hardest` (5) red. A `✓` marks `hecha`
independently of colour. Spanish names are UI labels only, never data. Source
decisions Q123/Q124 are recorded in the archive.
This is a display view of the effort axis, not a third scale; the canonical
values stay in [`AGENTS.md#canonical-values`](https://flove.org/development/AGENTS.md#canonical-values).

---

### 13.22 · Brand marks — the sprout and the genesiacal pair

The warm sprout (two leaves, one stem) is the family mark used across the family
and the shared flove-bar. A second motif is the **genesiacal pair / cyclon**: any
whole is displayed as two complements (subject/object, micro/macro, give/take,
real/realyn, life/death). Many apps lean on this pattern.

Reference page: [`docs/index.html`](../../../docs/index.html) — the sprout mark and
the whole-map taxonomy.

### 13.23 · Harvested UX patterns

Small, smart ideas that recur and define the family's usability identity:

- **Tabs / reveals without JS** — radio/checkbox + `:has()` / sibling selectors.
- **Live as-you-type filtering.**
- **Speech-to-text mic buttons** wherever there is a textarea (Web Speech API).
- **Heart-toggle** to mark "this counts".
- **Reward chips** (★ merit, ⛁ resources, € money) — the gift-economy vocabulary.
- **Native share + clipboard** as the default action bar.
- **Magic combine** — pick N items, get a generated phrase.
- **Wizard `ⓘ` info popups** for inline context.
- **Live "global selected" footer** — a persistent strip showing the current choices.

These are framed by a shared header/footer (`.flove-bar`), not replaced.

<a id="routing-colours-optimisation-and-future-databases"></a>

### 13.24 · Routing colours, optimisation and future databases

> Status: **routing optimisation done; colours and future DB pending**
> (2026-11-18). `tools/apps/routing.json` remains the canonical app/field router.
> Flat index: `tools/apps/routing-index.json`; validator:
> `tools/dev/checks/check-routing.py`. Every app exposes `window.floveFieldsFlat()`
> for technical combination.

**Tracked work:** RC01 (consumer colour map) and RDB01 (future DB) are rows in
the Tracker register; Tracker filter:
[data · json](https://flove.org/development/index.html#data).

#### 13.24.1 · Current state

- `tools/apps/routing.json` (`flove-routing/3`) has **no colour** by design:
  categories are identity only; consumers map category → colour/hat.
- The standard field names and colours are owned in
  [`tools/apps/field-palette.json`](../../../tools/apps/field-palette.json)
  (Metaphysics · Science · Biology · Language · Psychosocial). Use them in
  lists, trees, graphs, launchers and exports.
- The legacy categories (`inside/mating/ling/social/economy`) are the
  **entrance-only** vocabulary of `apps/apps-full.html`; they must not appear
  in another list. See
  [`field-taxonomy-unification.md`](../../plans/frontend/field-taxonomy-unification.md).
- The current category palette and Questy hats are owned in
  [`vocabulary.md#hats-colours`](../vocabulary.md#hats-colours); do not copy
  that table here.
- Fields currently inherit their **category** colour; there is no per-field
  colour, tone or state.

#### 13.24.2 · Done

- `tools/dev/checks/check-routing.py` — app/field/cross/fieldCount validation,
  colour-free rule.
- `tools/apps/v1/build-routing-index.py` — flat `tools/apps/routing-index.json`
  (1,288 fields).
- `window.floveFieldsFlat()` in every app with a manifest — read-only, no UI
  change.
- `routing.json` metadata points at the index; the palette pending entry is
  recorded here instead of in the router.

#### 13.24.3 · Goal

1. Specify **additional colours** for routing fields without turning
   `routing.json` into a palette.
2. Keep the router **identity-only**; colours live in a separate consumer map.
3. Optimise `routing.json` (size, duplication, schema, consumers, pending list).
4. Specify the **future database** for routing and colours.

#### 13.24.4 · Proposed colour model

Keep **category** as the base. Add a small, finite **field tone** layer:

| Tone | Meaning | Use |
|---|---|---|
| `input` | a field the user fills | forms, question slots |
| `output` | a derived/read field | summaries, results |
| `meta` | identity, tags, descriptions | headers, metadata |
| `relation` | cross/related fields | graph edges, cross links |
| `repeat` | repeatable groups | lists, rows |
| `action` | buttons/commands | verbs, actions |

A field colour is a function of **category base + tone**, not an arbitrary
colour per field. Optional per-field overrides are allowed only by path, with a
reason.

<a id="consumer-map"></a>

#### 13.24.5 · Consumer map

Do **not** add `color` to `routing.json` fields. Add a separate map, e.g.:

```json
{
  "schema": "flove-routing-colours/1",
  "base": "category",
  "categories": {
    "inside": { "light": "#ff9b5e", "dark": "#ffb27d" },
    "mating": { "light": "#ffd84d", "dark": "#ffe27a" },
    "ling":   { "light": "#6ed089", "dark": "#8fe0a5" },
    "social": { "light": "#5ea4e6", "dark": "#8cc3f2" },
    "economy":{ "light": "#6b6bd9", "dark": "#9696ef" }
  },
  "tones": {
    "input":  { "mix": 0.0,  "label": "input" },
    "output": { "mix": 0.18, "label": "output" },
    "meta":   { "mix": -0.12, "label": "meta" },
    "relation": { "mix": 0.28, "label": "relation" },
    "repeat": { "mix": 0.08, "label": "repeat" },
    "action": { "mix": 0.35, "label": "action" }
  },
  "overrides": []
}
```

- `mix` is a tint/shade relative to the category base, not a new hue.
- `light`/`dark` are required for both themes.
- Contrast is checked, not hand-waved: each pair must meet the project's
  contrast bar.
- Consumers (Questy, Browsy, Appy, charts) can render the same field
  consistently.

<a id="appy-launcher-colours"></a>

#### 13.24.5.1 · Appy launcher — category vs tile colour

The launcher has two surfaces in `apps/apps-full.html`: the **catalogue fichas**
and the **tile grid**. Their counts are derived from the page; read them there
and never restate them here.

| Axis | What it paints | Canonical? |
|---|---|---|
| **Category** (`cat-*`, `cube-cat-*`) | title gradient and category pill | **yes** — the classification; `routing.json` is the router and the ficha must agree with its id and category |
| **Colour** (`tile-rb-*`, `cube-rb-*`) | tile and cube gradient | no — the launcher's colour freedom |

**Seven fixed colour tokens**, each a two-stop gradient plus its ink:

| Token | Colour | ES | Light (`--grad-1`) | Saturated (`--grad-2`) | Ink |
|---|---|---|---|---|---|
| `r` | 🔴 Red | rojo | `#ffd6d6` | `#ff8a8a` | `#3a0e0e` |
| `o` | 🟠 Orange | naranja | `#ffe1cc` | `#ff9b5e` | `#3a1a0a` |
| `y` | 🟡 Yellow | amarillo | `#fff5cc` | `#ffd84d` | `#3d2a0a` |
| `g` | 🟢 Green | verde | `#d4f0db` | `#6ed089` | `#0a3a1f` |
| `b` | 🔵 Blue | azul | `#cfe1f4` | `#5ea4e6` | `#0a2438` |
| `i` | 🟦 Indigo | índigo | `#d6d6f4` | `#6b6bd9` | `#0e0e3a` |
| `v` | 🟣 Violet | violeta | `#e7d4ff` | `#b27aff` | `#28104a` |

**Five category classes**, one per category. Labels are bilingual (`.en` +
`.es`); `Mating` displays as «Vínculos» in Spanish:

| Label | Class | Title gradient (3 stops) |
|---|---|---|
| Inside | `cube-cat-inside` | `#ff7a2e` → `#ff9b5e` → `#ffcf9a` |
| Mating | `cube-cat-mating` | `#e8a200` → `#ffce3a` → `#fff0a0` |
| Social | `cube-cat-social` | `#2e74c8` → `#5ea4e6` → `#bcd9f5` |
| Economy | `cube-cat-economy` | `#4b4bc0` → `#6b6bd9` → `#b8b8f0` |
| Words | `cube-cat-ling` | `#ff8aae` → `#c133ff` → `#ffd9d9` |

- **Colour does not classify.** Several apps share a colour, and some paint the
  ficha differently from their tile. That is deliberate: the classification is
  the title gradient and the pill, not the hue.
- **One class per category.** Economy retired the `economia` alias; the class
  vocabulary is closed.
- **Social is blue** and **Economy indigo** in the ficha title; the tiles keep
  the launcher's colour freedom.
- `routing.json` stays colour-free; this launcher palette is a **consumer map**
  (§13.24.5), not router data. The category **hat colour** is owned by
  [`vocabulary.md#hats-colours`](../vocabulary.md#hats-colours).

#### 13.24.6 · Optimisation guardrails

Pass already applied; no schema break in v1:

1. **Validate** against a JSON Schema; `tools/dev/checks/check-routing.py` owns
   the live check.
2. **Dedupe** field IDs and repeated labels; keep the tree parent/order.
3. **Normalise** `field` / `fieldPage` / `fields` semantics; one source for the
   field tree.
4. **Check** `fieldCount` against the actual tree; fix drift.
5. **Trim** `cross[]` duplicates and dead `pending[]` items.
6. **Document** `consumers{}` and what each reads.
7. **Size budget**: set a target and measure before/after; do not split the
   canonical file without a migration plan.
8. **Exporter**: keep a generated read-only view for consumers, with a version
   and hash.

#### 13.24.7 · Future database

The JSON stays the authored source; a database is a read model/mirror.

Proposed tables:

| Table | Key fields |
|---|---|
| `routing_version` | `id`, `schema`, `version`, `hash`, `created_at` |
| `categories` | `id`, `name`, `slug` |
| `apps` | `id`, `name`, `url`, `category`, `status`, `description` |
| `fields` | `id`, `app_id`, `parent_id`, `order`, `label`, `type`, `tone` |
| `cross_relations` | `id`, `source_field`, `target_field`, `merge`, `why` |
| `consumers` | `id`, `name`, `reads[]` |
| `pending` | `id`, `kind`, `reason`, `status` |
| `palettes` | `id`, `name`, `schema`, `version` |
| `category_colours` | `palette_id`, `category_id`, `light`, `dark`, `contrast` |
| `field_colours` | `palette_id`, `field_path`, `tone`, `light`, `dark`, `contrast` |

- **SQLite/Turso** is the likely mirror (Central), not the authority.
- JSON → DB migration is versioned; a hash identifies the source.
- The colour tables are separate from `routing` tables: the router remains
  colour-free.
- If a DB is not needed yet, keep the JSON + consumer map; do not add a server
  dependency.

#### 13.24.8 · Open questions

1. Category-only colours, or category + tone? (proposed: category + tone)
2. Who owns future tone colours? (proposed: this section owns the contract;
   `vocabulary.md` keeps the category palette)
3. Is a per-field override ever allowed, or only tone?
4. Which contrast target: WCAG AA, AAA, or a custom flove bar?
5. When does the DB arrive: before or after the routing optimisation?
6. Does `routing.json` stay the only authored source? (proposed: yes)
7. Is the colour map shipped in `tools/` or `development/standards/`?
8. Reconcile the Ling title gradient (`#ff8aae → #c133ff`) with the green
   palette identity (`#6ed089`) in [`vocabulary.md#hats-colours`](../vocabulary.md#hats-colours);
   decide which one is the category colour and which is only the ficha title.
9. Does `Mating` become `cube-cat-links` so the class matches the Spanish
   «Vínculos»? (the label is already bilingual; the class is not)
10. The ficha catalogue and the tile grid are not identical. Decide whether every
    ficha gets a tile, or the grid stays a curated subset.
11. Catalogue and router ids diverge today: `app-moraly` ↔ `cathy`,
    `app-shary` ↔ `shareful`, and `sys`, `central`, `community` have no router
    row. `fity` is `ling` in the router but `inside` in the catalogue. Reconcile
    before treating the ficha category as canonical.

## 14 · Frontend adoption gates → `../experience.md`

The per-page gates that prove the standards hold. The old per-app adoption table
drifted and is archived; the enforceable list lives in **`../experience.md`**.

---

## Regions

A flove frontend is partitioned into **regions**. The top level is the
*presentation context*; each context is itself structured into the same four
sub-regions.

**Contexts (top-level regions):**

| Context | What it is |
|---------|------------|
| **Normal** | the base in-page flow (the document itself) |
| **ModalSoft** | a *soft* overlay — dismissible (outside-click / Esc), non-blocking: popovers, menus, light sheets |
| **ModalHard** | a *hard* dialog — blocking; the backdrop catches clicks; the user must act or cancel |

**Sub-regions (inside each context):**

| Sub-region | What it holds |
|------------|---------------|
| **Topbar** | sticky identity / nav strip (mark, title, tier-pop, menu, compass…) |
| **Middle** | the main content area (entry, stepper, summary…) |
| **Footer** | bottom strip (stepper nav, action bar, badges…) |
| **Modal** | the slot where this context raises an overlay |

The **Modal** sub-region is recursive: a `Normal` page raises a `ModalSoft` or
`ModalHard` into its Modal slot, and that modal in turn has its own
Topbar / Middle / Footer / Modal. Regions are *where* an element lives; pair this
with Elements (below, *what* it is).

---

## Elements

The component families a region is built from — grounded in the canonical
vocabulary (§13.7) and the real blogy components. Categories and their sub-classes:

| Category | Elements (class families) |
|----------|---------------------------|
| **Identity** | `flove-mark` / favicon · `flove-bar` / topbar · `title` · tier badge |
| **Navigation** | `tier-pop` / `level-pop` · `step-` (stepper) · `compass-` · `menu-` |
| **Input** | `entry-` (field / textarea) · `labeler-` (personality switch) · `wizard-` / `wizardry-` (content suggester) · `rate-` (rater) · `field-fab` (mic / file) |
| **Feedback** | `counter-` / counters · `summary` panel · insights · `splash`/`bubble` · toast |
| **Action** | action bar (copy · share · magic · insight · publish · format) · `add-` / Add |
| **Overlay** | `modal-` · `act-pop` / popover · forms-in-iframe (`newlabeler` · `newwizard` · `newlanguage` · `newsound`) |
| **State** | `.ctl` hidden inputs + `body:has(#x:checked)` (the pure-CSS state machine) |

Each element declares which **region** (above) it sits in and carries a canonical
prefix (§13.7); specialise with `--<variant>`, never a synonym.

---

## Implementation conventions (from the code)

Concrete patterns the blogy code establishes, beyond the catalogue:

- **State machine = `.ctl` + `:has()`.** Hidden `<input>` (checkbox/radio)
  `class="ctl"` toggled by a `<label for>`; layout reacts via
  `body:has(#x:checked) …`. `.ctl` MUST be **`position: fixed`** (1×1, top-left) —
  *not* `absolute` — so focusing a hidden input via its label never scroll-jumps the
  page.
- **CSS-variable-driven labelers.** Each labeler (personality) is a
  `body:has(#labeler-X:checked){ --labeler-logo:…; --labeler-title:…; … }` block
  (40+ overridable `--labeler-*` vars). Adding a labeler = one radio + one block,
  zero JS.
- **"Bare" components.** Topbar toggles / labeler chips are transparent by default
  (no bg, no border); the accent fill appears only on activation. The glyph reads
  full-size and clear at rest.
- **Tokens scale with tier.** mini/basic use flat values; advanced adds explicit
  stacking tokens (`--z-overlay/-topbar/-dropdown/-subdrop`) and panel tokens
  (`--panel-blur`, `--fill-pressed`, `--grad-active`, `--btn-trans`).
- **Favicon** = inline SVG data-URI of the app mark (24×24 for light tiers, 32×32 for
  advanced); never external `<use>`.
- **Reduced motion** = `@media (prefers-reduced-motion: reduce)` in every file;
  advanced tiers *also* gate JS animations with `matchMedia('(prefers-reduced-motion:
  reduce)').matches`.
- **Mic FAB offset** (normal+): `.field-fab{ bottom: -31px; left: 50%;
  transform: translateX(-50%) }` centres a 32px button on the field's bottom border.

---

## Accessibility pass (2026-11-15)

Static gate: `python3 tools/dev/checks/validaty-static.py`. What it enforces, and what the pass
changed across the 51 apps:

| Check | Rule | Where we are |
|---|---|---|
| Language marking | bilingual spans carry `lang="en"`/`lang="es"` | **986 spans** fixed in 14 apps |
| Main landmark | `<main>` or `role="main"` | every app (16 added, Fivy included) |
| Page heading | at least one `<h1>` | 37 hidden `.a11y-h1` added (one app, Souls, uses one h1 per stage) |
| Reduced motion | `prefers-reduced-motion` query | all apps (7 were missing) |
| Placeholder links | no `<a href="#">` | **60 anchors** became `role="button" tabindex="0"` with a delegated Enter/Space handler |
| Accessible names | every control named (invisible: `aria-label`, no visible text) | **151 controls** in 24 apps |
| Keyboard | `role=button/menuitem/tab` are focusable + activate on Enter/Space | 112 `tabindex` + the handler in 34 apps |
| Touch targets | ≥ 40 px on `pointer: coarse` | one shared rule per app (desktop untouched) |
| Images | every `<img>` has `alt` | already clean |

Two apps (`blogy`, `keys`) build their UI in JS — the gate notes them and leaves
their checks to a runtime pass.

**Runtime sweep.** The axe checker (`python3 tools/dev/checks/validaty-browser.py --axe`)
runs axe 4.10.2 in Chrome per
app. It measures the settled UI (animations are jumped to their end state) and
audits a sibling copy with remote requests neutralised, so pages that pull
fonts or images still reach axe offline. The report path is owned by `development/plans/`.

**Keyboard walk-through.** `python3 tools/dev/checks/validaty-browser.py --keyboard` focuses every
`label[for][tabindex]` and every non-button `role=button/menuitem/tab`, sends
Enter then Space, and expects the delegated handler to fire a click. Native
buttons and real links stay the browser's job. 2026-11-19: **49 apps, 72
hand-rolled controls, 0 failures** (the other apps use native controls only).

## Fonts & icons — inlined everywhere

**Status (2026-11-15): no page links a stylesheet for type or icons.** Every file
in the repo carries its own `@font-face` and FontAwesome rules with `data:` URIs.

**Re-checked 2026-11-19:** `nety` and `sety` had reverted to linking Google
Fonts. Their Fredoka (500–700, one variable file) and Space Mono (400/700)
latin subsets are now `data:` URIs — ~84 KB each — so every routed page is
self-contained again.

| Asset | What is inlined | Cost |
|---|---|---|
| Webfonts (Inter + a display face) | latin woff2 per family, weights as ranges (Google ships one variable file per subset) | +34–264 KB per page; **31 pages, +3.5 MB** |
| FontAwesome 6 | base rules + only the icons that page renders, subset with `pyftsubset` | **4.5–63.6 KB** per app (11 apps, 146 KB total) — was 335 KB each |

Two findings from doing it:

- **The old solid woff2 was corrupt.** `fa-solid-900.woff2`'s brotli stream does
  not decompress (fontTools and Chrome both reject it), so the browser had been
  silently falling back to `fa-solid-900.ttf` — 298 KB per app. The subsets are
  built from the **TTFs**, which are intact.
- **`file://` never loaded the linked fonts.** Chrome refuses a font fetched from
  another file-origin stylesheet, so the linked pages fell back to Georgia/system
  type when opened directly. Inlining fixed that too.

FontAwesome is subset per app, and the kit + generator live in the repo:

```
tools/dev/assets/fa/icons.json          name -> codepoint (2116 names, 46 KB)
tools/dev/assets/fa/union.json          codepoints each union font carries
tools/dev/assets/fa/union-{solid,regular,brands}.woff2   every icon any app uses (43 KB)
tools/dev/build/fa-subset.py           generate / verify / extend
```

```bash
python3 tools/dev/build/fa-subset.py            # verify every block against the kit (stdlib only)
python3 tools/dev/build/fa-subset.py --apply    # rewrite the blocks (needs fonttools + brotli)
python3 tools/dev/build/fa-subset.py --fetch    # force re-download of the pinned release
```

**Auto-extend**: use a new icon in an app, run `--apply`, and the script notices
the codepoint is missing — it downloads Font Awesome **6.0.0-beta3 once**,
verifies the sha256, grows the union, records the codepoint in `union.json`, and
regenerates. From then on that icon is offline for every app. Output is
deterministic (head timestamps pinned), so re-running changes nothing.

**`addons/vendor/` is gone entirely** (4.6 MB: 3.7 MB of Google CSS +
woff2 and 908 KB of FontAwesome). Nothing referenced it: it was untracked, so it
never reached the repo, the site or the zip — and because
`build-flove-zip.sh` still listed it in its `git archive` pathspec, **the
packaging step aborted** (`fatal: pathspec did not match`). Removing the folder
and that one line fixed the zip build.

Latin-only is deliberate: EN/ES are fully covered. For Polish/Romanian, re-inline
the `latin-ext` subset from Google Fonts.

---

### 13.19 · Design tokens

The standard owns these values; `flove.css` implements them. Apps consume the
tokens and keep their own accent in `--app-accent`.

#### Effects

| Token | Purpose | Light | Dark |
|-------|---------|-------|------|
| `--glow-a` | accent glow | `rgba(108,92,231,.20)` | `rgba(141,137,255,.18)` |
| `--glow-s` | signal glow | `rgba(3,168,119,.16)` | `rgba(3,168,119,.14)` |
| `--glass` | glassmorphism bg | `rgba(255,255,255,.82)` | `rgba(17,19,26,.85)` |
| `--glass-border` | glassmorphism border | `rgba(108,92,231,.16)` | `rgba(141,137,255,.18)` |

#### Layout

| Token | Purpose | Value |
|-------|---------|-------|
| `--nav-h` | bottom nav height | `56px` |
| `--safe-b` | safe area bottom | `env(safe-area-inset-bottom,0px)` |
| `--safe-t` | safe area top | `env(safe-area-inset-top,0px)` |
| `--transition` | default transition | `.3s ease` |

#### Per-app accent tokens (Solo distro)

| Token | Purpose |
|-------|---------|
| `--app-accent` | app's accent color |
| `--app-accent-soft` | soft variant |
| `--app-ink-on-accent` | text color on accent bg |

#### Geometry tokens (Solo distro)

| Token | Value |
|-------|-------|
| `--flove-radius-sm` | `12px` |
| `--flove-radius` | `20px` |
| `--flove-radius-lg` | `28px` |
| `--flove-radius-pill` | `999px` |

#### Motion tokens (Solo distro)

| Token | Value |
|-------|-------|
| `--flove-ease` | `cubic-bezier(.2,.8,.2,1)` |
| `--flove-fast` | `.15s var(--flove-ease)` |
| `--flove-medium` | `.25s var(--flove-ease)` |
| `--flove-slow` | `.4s var(--flove-ease)` |

#### Font tokens (Solo distro)

| Token | Value |
|-------|-------|
| `--flove-font-ui` | `'Inter', system-ui, sans-serif` |
| `--flove-font-display` | `'Georgia', serif` |

### 13.20 · Data depth levels

Canonical depth ladder for text, labels, metadata, data values and contracts. Skills
reference this table by level number; each skill defines its own stop/scope.

| Level | Name | What it covers | Commands |
|---|---|---|---|
| 1 | Surface | Every string the reader sees: headings, prose, buttons, hints, empty and error states, text read aloud. Labels/metadata display values are included at this level. | texty1 · translaty1 |
| 2 | Labels and names | Metadata and field labels: `<title>`, description, aria-label, title, placeholder, field labels, data-aria-*/data-ph-*, i18n display values. Internal names: classes, ids, JS identifiers, data and i18n keys — rename or translate display values; never the keys. | texty2 · translaty2 |
| 3 | Data and contracts | Display values inside manifests and envelopes: flove-fields, routing descriptions and tags, flove-portrait values, i18n tables. Keys stay untouched. Canonical identifiers and contracts: routing.json, flove-fields, the export schema, routes and enum names — read-only for text and translation; report drift and hand structural changes to the owning skill. | texty3 · translaty3 |

### 13.21 · Single-file app skeleton

A flove demo is a **single self-contained HTML file**:

```
<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover" />
  <title>{App} · FLOVE</title> <!-- app name · FLOVE; app favicon; no sprout glyph in the title — frontend.md §13.10 -->
  <style data-flove-inlined="flove.css">
    /* flove.css, inlined and pruned to the components this app renders —
       no <link href> to addons (self-contained rule, 2026-11-15) */
  </style>
  <style>
    :root { --app-accent: …; --app-accent-soft: …; --app-ink-on-accent: …; }
    /* app-local styles */
  </style>
</head>
<body>
  <nav class="flove-bar"> … </nav>
  <main> … </main>
</body>
</html>
```

There is no template file: copy an existing app that matches the shape you want
(`metas/souls.html` for a full rated app, `puzzy/raty.html` for a pruned-inline
one). Do not introduce a build step, framework, or bundler. Vanilla HTML + CSS +
small JS only, and **no external code** — the common layer
(`floveStore`/`floveFields`/`flovePort`) and any stylesheet travel inside the
file. Fonts and icons are inlined as `@font-face` + `data:` URIs; the only
`<link>`s allowed are a favicon (and an app's own local `vendor/` assets, as Freed
does with Leaflet).

## Known inconsistencies / migration debt

The old vocabulary (`ray-*`/`bot-*`) is archived: `labeler-*`/`wizard-*` are
canonical (§13.7). Real today — blogy is mid-migration; these are the gaps to
close (canonical → keep):

- **i18n prefix:** `.l-en`/`.l-es` (mini·basic·normal) vs `.t-en`/`.t-es` (advanced).
  → unify on **`.t-*`**.
- **Radio group names:** `name="labeler"`/`"wizard"` (light tiers) vs
  `"topbar-labeler"`/`"wizardry-pick"` (advanced). → unify.

---

*Source of truth for the flove frontend. Contract: `../../../contract.md`. Map:
`../../../README.md`. *
