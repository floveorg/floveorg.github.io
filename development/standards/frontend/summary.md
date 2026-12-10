# flove · Summary and analytics — §13.9 · §13.17

```text
frontend/
├─ frontend.md                         §13 catalogue · §13.12 export owner
├─ accessibility/accessibility.md      a11y pass owner
├─ experience/experience.md            §14 gates
├─ apps/apps.md                        app tree / shell / tiers
├─ summary.md                         §13.9 summary · §13.17 analytics  ★ YOU
├─ counters.md                   ✗     → frontend.md#138-counters
├─ publish.md                    ✗     → frontend.md#flove-publish-to-appy-1315
├─ routing-colours-db.md         ✗     → frontend.md#routing-colours-optimisation-and-future-databases
├─ export.md                     ✗     → frontend.md#1312-model
└─ optimizy-pass.md              ✗     removed, no home
See also: ↑ ../../../README.md · ↓ data/content/json.md · → data/ai/skills/optimizy/SKILL.md
```

Part of the flove frontend standards catalogue. Index / matrix: `../../../README.md` · contract: `../../../contract.md` · back to the catalogue: `../frontend.md`.

**Chapter map.** §13.9 owns the panel surface; §13.9.1–§13.9.3 own the
placement/list views, comparisons and advice; §13.17 owns analytics. The
per-page gate is [`experience.md#exp-analytics`](experience/experience.md#exp-analytics).

---

<a id="139-summary-panel"></a>
## 13.9 · Summary panel — phrase + insights + views + cycles + download

The **last** step-panel of every app (the one users arrive at after
filling in their fields) aggregates the user's input into a single
**live phrase**, then exposes the full action surface for sending that
phrase out (Magic · Share, with Save JSON inside Share). Reference impl:
`.step-panel.is-summary` in `apps/metaphysics/goddy.html`; the canonical rule is
§13.12 ([`frontend.md#1312-export-share-contract-summary-model-portrait-json`](frontend.md#1312-export-share-contract-summary-model-portrait-json)). Blogy (`apps/psychosocial/blogy/index.html`)
is now a standard target — its layered display stays, its multi-format Save
menu and Publish row are gone. The Central apps remain the canonical spec
(the Apps standard).

**Phrase presentation — one italic line, no verse formatting.** The live phrase
is a single sentence set in *italic*, wrapping normally: no `<pre>`, no manual
line breaks, no bullet lists, headings or decorative markup. Feedback/hint text
uses the same plain italic voice (no icon/bold decoration). Action order:
**Magic first, Share second**; Share carries **Save** as its first option.

**A summary pass is an app pass.** While reading the file's data structure for
the export, audit bugs and simplify the surrounding code — dead paths, duplicate
helpers, selector/event errors, keyboard gaps. Fix the Safe ones in the same
visit; survey behavior changes.

> **Revision 2026-11-17 — first applied in Goddy.**
> Where this block conflicts with the older text below, this block wins.
>
> 1. **Magic first, Share second**; Save JSON + Save HTML inside Share.
> 2. **Magic has two types:** **General** (the app’s insights / reflections)
>    and **Custom** (Wizy-influenced). The separate
>    Insight button disappears.
> 3. **One global Copy**, at the bottom-right of the exposed summary box.
> 4. **The summary box is editable in place.** It shows every selection; any
>    line can be rewritten there, and the wording travels with the export as
>    `summary: {text, edited}`. Individual form fields stay editable too.
> 5. **Share menu:** Save JSON · Save HTML · Appy · Telegram · More (native sheet).
> 6. **Send to Appy** is one click, no extra confirm: store the play locally
>    and show “Saved in your Appy profile · See profile”. Appy renders the
>    card automatically. Manual Save → upload remains the fallback.
>
> Goddy is the reference implementation. **Keys** now uses this surface through
> the scoped standard-buttons bridge (legacy controls unreachable, displays
> intact); deleting its dead serializers is the cleanup pass. Roll the rest out
> app by app.

**Summary standard — the Goddy model.** Every app in `tools/apps/routing.json`
uses the same summary surface: one italic phrase, **Magic first, Share second**,
Save as Share's first option, and **JSON + HTML export** from the same rows. No
Views row, no Publish/Update/Insight/Get-creative buttons, no format menus;
**one global Copy** (revision above).

> **Revision 2026-12-04 — HTML is default.** Save offers Save JSON and Save HTML
> from the same rows; an app with no visual card documents the omission. An app
> whose Summary is not a persistent panel may host the same two items in a
> floating dock; the filenames and rows do not change.

**Exceptions (documented, not bugs).**

| App | Exception |
|---|---|
| `metas/souls.html` | keeps its layered display; standard buttons |
| `economy/worthing.html` | keeps its axial view; standard buttons |
| `economy/dealy/rewardy.html` | axial rating playground — keeps its display; no export surface |

Exceptions keep their **summary displays** fully featured (views, raters, HTML
portrait). `souls` and `worthing` keep their layered/axial displays with the
standard buttons; `rewardy` is a rating playground with no export surface.
**`keys` left this table on 2026-11-17** and **`blogy` on 2026-11-21**: both
are standard targets — the display stays, the legacy Save menu and Publish row
are gone. In every exception the
**JSON export follows the common standard** — `flove-portrait/1`,
`<app>-portrait.json`, a `phrase`, `rows[]` — and JSON is the first item in the
Save menu (where the exception has one). Insight/Copy controls may be hidden in
their exported standalone HTML, but the live page keeps the display intact.

`raty` and `fivy` follow the **standard** surface (Magic · Share with Save inside)
while keeping their axial display; fivy's generic card/ZIP exporter is documented
in `Frontend/frontend.md` §13.12.

**Two buttons, one menu.** The action row has exactly two controls: **Magic**
first, **Share** second. Save is not a sibling button — it lives *inside* Share
as its first item (Goddy is the reference). On a touch device **Share opens the
native share sheet directly with the JSON portrait attached**, so the user can
save the file from the sheet if they want; on desktop Share opens the small menu
(Save JSON · WhatsApp · Telegram · Mail). Phone detection is
`navigator.canShare({files})` plus a coarse pointer, never a user-agent string.

**Magic — the three-click preposition loop.** Magic is not a one-shot rewrite;
it cycles a **3-step loop**:

1. Clicks **1–3** show three different creative mixes of the same data.
2. The **4th click returns to the untouched default summary** and clears the
   Magic pressed state — no creative label, no “default view” toast, no extra
   intro or title.
3. On every click the selected items are **re-ordered at random** and each item
   is **introduced by its own random preposition** from the per-language pool,
   without repeats until the pool is exhausted (§10.6.3). The random mix is
   seeded per step, so each step differs and step 0 restores the original.
4. Only selected or filled fields take part; Magic never invents rows.

Working demo: `apps/psychosocial/trusty/daty.html` (`creativeReshape()` +
`#magicBtn`); the pool reference is §10.6.3.

> **Standalone Magic is different.** Appy and Browsy have a `✨ Magic` button
> that opens the Wizy Love/Joy/Wisdom panel (Myself / With others). That is not
> the summary’s Magic menu; its contract lives in
> Source history for the Wizy draft is owned by `development/plans/`.

Axial views only work in those apps; everywhere else remove the view toggles and
the legacy summary buttons. `jsony --summary` audits the list.

**Removal, not hiding.** Legacy controls (Insight, Copy, Update, Publish and any
separate Save) are **removed from the markup**, app by app, with their orphaned
listeners. A scoped `display:none` block is a temporary bridge only — it must
carry the comment `Standard summary buttons: Magic · Share (Save inside Share)`
so `jsony --summary` can see that the controls are unreachable while the display
still needs them. The goal is zero markers.

**Insights are a base feature here — static, pure-CSS reflection cards.**
The 4 `insight-*` cards are hand-authored editorial prompts (in blogy:
Who / What / Where / Why), cycled by `#insight-0..4` radios with no AI:
the same four prompts show for every user, so they belong in this
frontend standard. They are the *static* occupant of the Insight slot;
the **AI** version — the 💡 Insight action of §10.6.4, which calls a
user-customizable / local AI (**`MyWizy`**, F1) or the global **wizy**
(Athenea, F4 / §15.1) — later **augments or replaces** these cards. So
§13.9 owns the static cards; §10.6.4 owns the AI behaviour that fills
the same slot.

**Markup outline (canonical):**

```html
<section class="step-panel is-summary">
  <!-- Title row: just the ✦ Summary title + Update (right), shown when the
       summary is expanded, with a caption below explaining when to use it
       (Update = §10.3a). Reset is NOT in the title row anymore — it sits on
       its OWN destructive row at the BOTTOM of the summary, below the action
       buttons (see the reset-row after the actions below), and ALSO as an
       item in the app's menu where the app has one. Reset is carried on
       `mini` and `basic`, except appy (no Reset there). -->
  <header class="summary-head">
    <h2>✦ Summary</h2>
    <span class="update-wrap update-wrap--title">
      <button class="btn ghost update-btn" type="button" data-flove-update>
        Update <span class="stale-dot" hidden aria-label="Out of date"></span>
      </button>
      <small class="update-hint">
        <span class="t-en">if you re-edited the form</span>
        <span class="t-es">si has reeditado el formulario</span>
      </small>
    </span>
  </header>

  <!-- 4 static reflection cards, one at a time via #insight-N (states 1..4 = a card, 0 = none).
       AI-filled variant = the 💡 Insight action, §10.6.4 -->
  <section class="insight-panel insight-1-content"> … </section>
  <section class="insight-panel insight-2-content"> … </section>
  <section class="insight-panel insight-3-content"> … </section>
  <section class="insight-panel insight-4-content"> … </section>

  <!-- Two clause variants — magic-toggle swaps which is shown -->
  <output class="clause clause-default" data-flove-phrase
          spellcheck="false" aria-label="Summary phrase"> … </output>
  <output class="clause clause-magic"
          spellcheck="false" aria-label="Magic phrase"> … </output>

  <div class="action-grid">
    <!-- Hidden view toggles -->
    <input type="checkbox" id="views-open"     class="ctl">
    <input type="checkbox" id="view-bars"      class="ctl">
    <input type="checkbox" id="view-vertical"  class="ctl">
    <input type="checkbox" id="view-axial"     class="ctl">
    <input type="checkbox" id="view-spider"    class="ctl">

    <!-- Row 1: Views · Insight cycle · Magic/Phrase · Update · Copy -->
    <div class="action-row">
      <label class="btn ghost views-btn" for="views-open"> Views </label>
      <span class="insight-cycle"> 5 insight-step labels (0..4) </span>
      <label class="btn ghost magic-btn-summary" for="magic-toggle">
        <span class="label-off">Magic</span><span class="label-on">Phrase</span>
      </label>
      <!-- Update: re-derives the summary from storage (§10.3a); stale-dot
           lights on an edit event (no polling), clears on click -->
      <button class="btn ghost update-btn" type="button" data-flove-update>
        Update <span class="stale-dot" hidden aria-label="Out of date"></span>
      </button>
      <label class="btn ghost copy-btn" for="copy-hint"
             data-flove-copy="phrase"> Copy </label>
    </div>

    <!-- Row 2 (views subtabs) — 4 view-pick labels -->
    <div class="action-row action-row--views" data-active-view="plain"> … </div>

    <!-- Chart slot — pure-CSS bars + vertical, plus JS-painted SVG -->
    <div class="cssviz-out" aria-hidden="true">
      <div class="cssviz cssviz--bars">     … cssbar.cssax--h/f/l/t  … </div>
      <div class="cssviz cssviz--vertical"> … csscol.cssax--h/f/l/t … </div>
      <div class="cssviz cssviz--svg"></div>            <!-- axial / spider -->
    </div>

    <div class="copy-hint-panel" role="status"> … </div>

    <!-- Row right: 3 cycle-wraps (Save · Share · Publish) -->
    <div class="action-row right">
      <span class="cycle-wrap save-wrap">  … </span>
      <span class="cycle-wrap share-wrap"> … </span>
      <div  class="cycle-wrap pub-wrap">   … </div>
    </div>

    <!-- Export extras — opt-in rows on the right; each, when checked,
         injects an extra field into the summary-model so it rides into
         the portrait JSON and the Save HTML card (§13.12).
         Off by default. -->
    <div class="export-extras">
      <label class="export-extra-row">
        <input type="checkbox" class="ctl" id="add-date" data-flove-add-date>
        <span class="t-en">Add date</span><span class="t-es">Añadir fecha</span>
      </label>
      <label class="export-extra-row">
        <input type="checkbox" class="ctl" id="add-profile" data-flove-add-profile>
        <span class="t-en">Add profile</span><span class="t-es">Añadir perfil</span>
      </label>
    </div>

    <!-- Download — JSON first, then the Save HTML card (§13.12).
         Older per-format rows are legacy debt pending conversion. -->
    <div class="download-row">
      <a class="btn ghost dl-btn" download="…" data-flove-save="json">JSON</a>
      <a class="btn ghost dl-btn" download="…" data-flove-save="html">HTML</a>
    </div>
  </div>
</section>
```

**Canonical name = "Summary" (family-wide).** The panel is **always**
called **Summary** — label `✦ Summary` and the `summary-*` / `is-summary`
class family below. Apps that named it something else — `invitation`
(willy/myfamily's `invitation-card`), `resume` (worthing), a bare
`phrase`-as-panel, or any other word — **rename to `summary` / `summary-*`**
(label + internal classes/ids). The one exception is the canonical
**live-phrase element** `data-flove-phrase` (and the `summaryModel`
keys): that hook keeps its name — it's a *part* of the Summary, not an
alternate name for it.

**Vocabulary (`step-panel.is-summary` family):**

| Class / hook | Role |
|---|---|
| `step-panel.is-summary` | The last step panel — owns padding/border so the absolutely-positioned download-toast sits inside |
| `insight-panel`, `insight-N-content` | 4 static reflection cards above the phrase (blogy: Who/What/Where/Why; per-app labelling). AI-filled variant = §10.6.4 |
| `insight-cycle`, `insight-step` | Button cycle showing 1 of 5 states via `#insight-0..4` radios (states 1..4 reveal a card, 0 = none) |
| `clause`, `clause-default`, `clause-magic` | The two phrase variants; swapped by `#magic-toggle` |
| `clause-code`, `flove-phrase-heart`, `flove-phrase-picked`, `flove-phrase-text`, `flove-phrase-emos`, `flove-phrase-note-lbl` | Inline parts the JS injects into `[data-flove-phrase]` |
| `flove-recap`, `flove-recap-row`, `flove-recap-emo`, `flove-recap-lbl`, `flove-recap-val`, `flove-mini-bar`, `flove-mini-fill` | Rater recap rows appended to the phrase |
| `action-grid` | The grid that wraps the rows under the phrase |
| `action-row`, `action-row--views`, `action-row.right` | Button rows (default, views subtabs, right-cluster) |
| `views-btn`, `view-pick` | The "Views" trigger + the 4 subtab buttons (Bars / Vertical / Axial / Spider) |
| `cssviz-out`, `cssviz`, `cssviz--bars`, `cssviz--vertical`, `cssviz--svg` | Chart slot — reserved height so toggling never reflows |
| `cssbar`, `csscol`, `cssbar-emo`, `cssbar-trk`, `csscol-trk`, `cssax--h/f/l/t` | Per-axis bar/column primitives (one per rater emoji) |
| `copy-btn`, `copy-hint-panel` | Manual-copy affordance + how-to panel |
| `summary-head`, `update-wrap`, `update-wrap--title`, `update-btn`, `stale-dot`, `update-hint` | Re-derive-from-storage button + staleness dot (§10.3a), in **two places**: action-row 1 (left of Copy) and beside the `✦ Summary` title (`update-wrap--title`, shown when the panel is expanded, with the `update-hint` caption "if you re-edited the form"). Dot lights on an edit event, clears on Update — no polling/timer |
| `reset-wrap`, `reset-btn`, `reset-hint` | **Reset** ("start new play") — sits on its **own destructive row at the bottom of the summary, below the action buttons** (Update / export / share / publish), set apart as the last, irreversible action, with the `reset-hint` caption "Clear all and start new play" below the button. Also surfaced as a **`Reset` item in the app's menu** where the app has one — both go through the same confirm-guarded handler. Overrides persistence: clears this app's own keys and reloads to a fresh, all-to-be-filled state (§10.3a). Carried on **`mini` and `basic`** (advanced/super may inherit); **not in appy**. *(The old `reset-wrap--title` title-row-left placement is superseded — the title row now holds just ✦ Summary + Update.)* |
| `cycle-wrap`, `cycle-trigger`, `cycle-step`, `cycle-step--open`, `cycle-step--close`, `cycle-row`, `cycle-row.above`, `cycle-row.below` | The open/close pattern shared by Save / Share / Publish; "above" rows reveal contextual pickers (e.g. schedule), "below" rows reveal sub-buttons |
| `save-wrap`, `save-btn` | Save cycle host. Older apps still carry the six `save-fmt-*` toggles; they are legacy DOM pending conversion, **not** the §13.12 surface. Canonical: Save JSON in Share, plus the Save HTML card. |
| `share-wrap`, `share-btn`, `share-sub` | Share cycle host + sub-targets. **Mobile** and **Apps** are the §13.12-canonical share targets (`data-flove-share="mobile"` / `"apps"`); **Print** and **Email** are optional per-app extras. |
| `pub-wrap`, `publish-btn`, `pub-row--schedule`, `pub-cal`, `pub-cal-panel`, `pub-cal-sel`, `pub-cal-d/m/y`, `pub-hh`, `pub-mm`, `pub-colon`, `pub-target`, `pub-all-btn` | Publish cycle + the date/time/audience scheduler that rides on the "above" cycle-row |
| `plat-row`, `plat-viewport`, `plat-track`, `plat-set`, `plat-nav` | 3-pane slider (3 platforms per page, `＋` advances; wraps 2→0) |
| `plat-card`, `plat-card-icon`, `plat-card-name`, `plat-card-info` | Per-platform cards. **The legacy tier deck (`plat-more`, `plat-more-tier`, `plat-tier-*`) was removed** — the hidden markup and its dead CSS are gone (2026-11-15). |
| `plat-intro`, `plat-intro--wizardry/reddit/0asis` | Per-platform intro blocks revealed by the chosen `pub-plat-*` radio |
| `wizardry-grid`, `wizardry-cell`, `wizardry-cell-icon`, `wizardry-cell-name`, `wizardry-cell-info` | Wizard-picker grid shown when Wizy is the publish target |
| `go-btn` | Inline "✈ Go" beside Publish when the publish cycle is open |
| `magic-btn-summary` | Magic/Phrase toggle inside the summary (NOT the topbar `magic-btn`) |
| `download-row`, `dl-btn` | Download row. §13.12 canonical hooks are `data-flove-save="json"` and `"html"`; older `<fmt>` variants are legacy debt. **Not** an unlock anchor — the tier toast was removed (§13.8). |
| `export-extras`, `export-extra-row`, `add-date`, `add-profile` | Two opt-in checkbox rows on the **right** of the summary. **Add date** stamps the current date into the model; **Add profile** pulls basic profile info (the username/handle, read from the appy(-mini) profile) into the model. Both off by default; when checked the field rides into **the portrait JSON and the Save HTML card** (§13.12). |

**Behavior contracts:**

| Contract | Mechanism |
|---|---|
| **Insights cycle** | 5 sibling radios `insight-0..4`; each `insight-step` is a `<label for="insight-N">`; CSS reveals `.insight-N-content` via `body:has(#insight-N:checked)`. States 1..4 reveal a (static) card; state 0 = none. AI-filled variant = §10.6.4. |
| **Magic ↔ Phrase swap** | Single `#magic-toggle` checkbox; CSS shows `.clause-magic` and the `.label-on` variant of `magic-btn-summary` when checked, otherwise `.clause-default` + `.label-off`. |
| **Views (multi-toggle)** | 4 independent `view-*` checkboxes (no "Plain" radio — multiple views can be on at once). `#views-open` only toggles the *subtab row*; checking a view paints the matching `cssviz--<view>` chart. |
| **Cycle pattern (Save/Share/Publish)** | 4 radios `cycle-none/save/share/pub` form one exclusive group; each `cycle-step--open` is `for="cycle-<name>"`, each `cycle-step--close` is `for="cycle-none"`. CSS reveals the matching `cycle-row.below` (sub-buttons) and `cycle-row.above` (schedule, when applicable). |
| **Publish above-row** | The schedule (`pub-row--schedule`) sits in the `cycle-row.above` slot; visibility is *also* gated on the chosen `pub-plat-*` (e.g. 0asis schedules; Reddit doesn't). |
| **Platforms slider** | 3 `plat-set` columns inside one `plat-track`; `plat-nav` (`＋`) is a label for `pub-plat-set-0/1/2` radios that translate the track. Wraps 2 → 0. |
| **Update (re-derive)** | `.update-btn[data-flove-update]` re-derives the summary from storage so "what you see is what you export" holds; the `.stale-dot` lights on an edit event and clears on click. Event-driven, **no polling timer** (§10.3a). Appears **twice** — left of Copy in action-row 1, and beside the title (`update-wrap--title`) when the summary is expanded, with the caption "if you re-edited the form". `basic` and up carry both (F0 reaches down to `basic`, §13.9 distro); on `mini` (pending) both are absent. |
| **Reset (start new play)** | `.reset-btn[data-flove-reset]` returns **this one app** to a fresh start. Mechanic (§10.3a): after a confirm it empties **only this app's own store** (`flove:<app>:items` + `:v`) and calls `location.reload()` — the reload rebuilds the empty default and replays any intro, so no manual in-DOM teardown is needed (Reset ≡ Reload). Surfaced in **two places** wired to the same handler: its **own destructive row at the bottom of the summary, below the action buttons** (`reset-row`), with the caption **"Clear all and start new play"**; and a **`Reset` item in the app's menu** where present. When an app carries two `[data-flove-reset]` controls, bind them with `querySelectorAll`/delegation (not a lone `querySelector`) so both fire. Carried on **`mini` and `basic`**, **except appy** (see below). **Scope is THIS file only** — remove just the app's own namespaced keys; **never `localStorage.clear()`**. Other flove apps share the same origin (`flove.org`, §10.5 shared quota) and **keep their persisted data**. **Destructive** — guard with a confirm so a stray click can't erase a session (the menu Reset routes through the same confirm). **appy is excluded — no Reset button** (it aggregates other apps' imported summaries; a "start over" there is out of scope and would be confusing). |
| **Save / download** | A real `<a download>` whose `href` is rebuilt on click from the summary-model + views. §13.12 owns the canonical hooks: `data-flove-save="json"` and `"html"`; older per-format hooks are legacy debt pending conversion (the `bundle` sketch is archived). |
| **Add date / Add profile (export extras)** | Two right-side opt-in checkboxes that **augment the summary-model before export**, so they round-trip through the portrait JSON (§13.12), and through the exceptions’ extra formats where those exist. `#add-date` adds a `date` field (current date, ISO in machine formats / localized in prose). `#add-profile` adds a `profile` field (basic info — at minimum the username/handle — **read from the appy(-mini) profile**; if no appy profile is present, the checkbox is disabled or yields nothing, never a broken export). Both **off by default**; unchecking removes the field so parity holds (no stale date/profile lingers). |

**JS hooks (data-* contract):**

| Attribute | Bound by |
|---|---|
| `data-flove-root`, `data-flove-title` | `<main>` — identifies the app root + bundle filename |
| `data-flove-phrase` | `clause-default` — the live mirror target the phrase renderer writes into |
| `data-flove-copy="phrase"` | `copy-btn` — manual-copy hint trigger (no clipboard write; pure how-to panel) |
| `data-flove-update` | `update-btn` — re-derives the summary from storage; toggles `.stale-dot` (§10.3a) |
| `data-flove-reset` | `reset-btn` — clears this app's selections + its **own** namespaced store keys only (never `localStorage.clear()`; other apps keep their data) and returns to a fresh start ("start new play", §10.3a clear-my-data); `mini` + `basic`, not appy |
| `data-flove-share` | `share-btn` — opens the share cycle |
| `data-flove-print` | `share-sub` (Print) — `window.print()` |
| `data-flove-share-menu`, `data-flove-share-menu="mobile"` | `share-sub` (Apps / Mobile) — Web Share API |
| `data-flove-publish="go"`, `data-go-publish` | `go-btn` — fires the publish action to the chosen `pub-plat-*` |
| `data-flove-save="json"` (and `"html"`) | §13.12 canonical export hooks — rebuild `href` + filename and trigger the download. Older `<fmt>` variants are legacy debt. |
| `data-fmt`, `data-view`, `data-active-view`, `data-wizardry`, `data-when-set` | Picker labels — used by the renderers/save-bundler to enumerate selections |
| `data-flove-add-date` | `#add-date` checkbox — when checked, the save-bundler adds the `date` field to the model so it appears in every export |
| `data-flove-add-profile` | `#add-profile` checkbox — when checked, the save-bundler adds the `profile` field (username/handle from the appy(-mini) profile) to the model for every export |

**Distro — all F0 JS is inline (no third-file calls).**

- **Inline is the rule.** The summary renderers, save-bundler, share,
  publish, the persistence layer (§10.3a) and the Update/stale loop live
  **inline in each app's own file** — no external renderer module, no
  call out to a shared script — so every app is a self-contained single
  HTML file that can be shared and opened on its own. `addons/code/js/flove.js`
  is a **reference copy** of the summary/sound helpers — no app loads it; the
  summary never depends on an external script. *(This supersedes the earlier
  "renderers live in `apps/flove.js`" framing — they never did; F0 makes inline
  the rule, for portability.)*
- **Every app carries F0.** Persistence + summary + Update + export are inline
  in the file, for every app in `tools/apps/routing.json` — there is no tier gate
  (tiers were removed from the trunk on 2026-11-15; §13.12's tier rule went with
  them). A CSS-pure app with no summary is the only exception, and it says so.
- **No `-one` rename queue.** The `-one`/`-css` suffixes survive only in the
  Blogy demo sketches; trunk apps use their clean names and are already the
  self-contained form.
- **advanced / super** — inherit the same inline F0 surface; `super` adds
  its backend affordances on top.

**Per-app overrides:** apps may drop sub-features (e.g. omit Publish if the app has no outbound surface) but MUST keep the outer `.step-panel.is-summary` + `.clause[data-flove-phrase]` + the `.dl-btn[data-flove-save="json"]` button and the `"html"` button (§13.12) so the renderer and exporters keep working.

---

<a id="1391-placement-views"></a>
### 13.9.1 · Placement views — line, square, line of 1–5 steps, three open slots

The Summary owns the **view**; the app supplies the **items and their order**.
Every view declares four things before it ships: its slots, its reading order,
its geometry and an accessible fallback. DOM order must match the reading
order, and meaning never depends on position or colour alone.

These are the **placement/list views**. The chart Views toggle above (Bars /
Vertical / Axial / Spider) is a separate surface and keeps its own contract.

| View | Items | Geometry | Reading order | Status |
|---|---|---|---|---|
| **Line** | 1–N | one row or one column of steps | left→right, top→bottom | required |
| **Square** | 1–5 | 2×2 for 1–4; 3×3 for 5 | TL → TR → BL → BR → C | required for 1–5; Cathy complies |
| **Line of 1–5 steps** | 5 | five-step rail | 1 → 5 | alternative for 1–5 |
| **View 4** | open | open | declared by the view | reserved |
| **View 5** | open | open | declared by the view | reserved |
| **View 6** | open | open | declared by the view | reserved |

Views 4–6 are reserved for other geometries and other list sizes. A new view
declares its own items, slots and reading order; it does not redefine Line or
Square.

**Square slots.** Fill the corners in the same order for every size:
TL → TR → BL → BR. A 1–4 list uses the 2×2 square; a 5-item list uses the
3×3 square and adds the centre last (C). The centre is the "most valued"
slot, not the third slot. For 1–2 items, Line is the recommended view; Square
stays defined so a list never changes view family as it grows.

| Items | Slots, in order |
|---|---|
| 1 | TL |
| 2 | TL, TR |
| 3 | TL, TR, BL |
| 4 | TL, TR, BL, BR |
| 5 | TL, TR, BL, BR, C |

**Line of 1–5 steps.** A numbered rail, one node per item, read 1 → 5. It is a
distinct view from Line because it shows position in a five-step sequence, not
just a list. It is defined for 5 items; shorter lists use Line or Square.

**Placement event.** A placement is `{ target, zone, via, t }`: the item, the
app-defined slot, `click` or `drag`, and the timestamp. The standard also names
three classes — `click-only`, `drag`, `correction` — so an app can report a
correction without inventing a second event. It does **not** define a preferred
or expected zone: an app that uses one declares it, with its formula, in its own
plan. Cathy's "preferred zone" was an undefined intention, not a rule; see
[`apps/metaphysics/cathy-analytics.md`](https://flove.org/apps/metaphysics/cathy-analytics.md).

<a id="1392-comparisons"></a>
### 13.9.2 · Comparisons — reference set and normalized bands

A comparison names its **reference set** and its **denominator** before it
shows a band. `N` is the number of items in the reference set — the app's
default contents (Cathy's 12, another app's 3 or 4); `D` is `N` for an item
count and `N - 1` for a rank distance.

- band 1 (**a bit**): up to `clamp(round(0.20 × D), 1, D)`
- band 2 (**more**): up to `clamp(max(band1 + 1, round(0.33 × D)), band1, D)`
- band 3 (**much more**): above band 2

`round` is half-up. Clamp the ends so a short list cannot produce an empty band
or a band above `N`. When `N < 3`, skip the bands and show the raw difference:
there is not enough range for three degrees.

| `N` (items) | band 1 | band 2 | band 3 |
|---|---|---|---|
| 1 | — | — | — |
| 2 | — | — | — |
| 3 | 1 | 2 | 3 |
| 4 | 1 | 2 | 3–4 |
| 5 | 1 | 2 | 3–5 |
| 6 | 1 | 2 | 3–6 |
| 8 | 2 | 3 | 4–8 |
| 10 | 2 | 3 | 4–10 |
| 12 | 2 | 4 | 5–12 |

The two cut points are fixed at **20%** and **33%**; only the denominator
changes with the app. A comparison against the player's own runs uses the same
two cut points and states `n`; below the app's minimum `n`, show the empty
state, not a band. For rank distance, set `D = N - 1` and recompute; the bands
describe distance, not item count, so a 3-item list has bands 1–2 only.

**No score.** A band describes a distance; it is not a mark. The copy says
"a bit / more / much more", never a grade, percentage score or pass/fail.

<a id="1393-advice"></a>
### 13.9.3 · Advice — evidence, effect, confidence

Advice is an **interpretation**, not a measurement. Every advice object is:

```js
{ id, evidence, effect, confidence }
```

- `id` — stable, so translation and layout can change without changing the advice.
- `evidence` — the facts or insights it rests on, each with a source pointer.
- `effect` — the direction and expected size in plain words.
- `confidence` — a level or the `n` behind it.

**Three advice lenses.** One Advice surface holds three lists, keyed stably:

| Lens | Key | Question it answers | Typical evidence |
|---|---|---|---|
| **Flaws** | `flaws` | What cost extra effort? | corrections, a click where a drag was possible, Done before any move |
| **Care more** | `careMore` | Where did the care pay off? | shortest stages, few corrections, a change that stuck |
| **Care less** | `careLess` | Where did effort not pay off? | longest stages, time without a change |

The three lenses are sub-sections of one Advice surface, not three separate
features. Cathy is the reference. Each lens is an array of advice objects; a
lens with no evidence shows its own empty state and the other lenses still
render. Keys are stable and language-neutral; labels are copy (a calm build may
show *Quick moves* in place of *Flaws* without changing `flaws`). Advice is
derived on read; only facts and derived metrics are persisted and exported.

Advice is optional. If the evidence is missing or `n` is below the minimum, the
Summary shows an empty state or the fact alone; it never invents a
recommendation.

Layout follows §13.9.1: slots, not position or colour alone; each advice has an
accessible name; the copy separates **fact** ("you took 42 s"), **insight**
("20% slower than your usual") and **advice** ("try…"). It never calls the
person a score or a flaw in themselves.

---

<a id="1317-analytics"></a>
<a id="1317-transparent-stats"></a>
## 13.17 · Analytics — transparent stats, depth A1–A5

> Child of §13.9. The stats panel lives inside the Summary; this section owns
> the generic analytics contract. Per-page gate:
> [`experience.md#exp-analytics`](experience/experience.md#exp-analytics)
> (checklist only; it links back here). Runner:
> [`analyty`](https://flove.org/development/standards/data/ai/skills/analyty/SKILL.md).
> Rollout plan:
> [`analytics-rollout.md`](../../plans/frontend/analytics-rollout.md).
> App example:
> [`apps/metaphysics/cathy-analytics.md`](https://flove.org/apps/metaphysics/cathy-analytics.md).

Analytics means **measured facts about the run**, not tracking the person.
Third-party analytics are not allowed. The default surface is time, local and
clearable; behavioural events are allowed only when the app needs them and says
so.

### 13.17.1 · Model — local, clearable, honest

- **One pill, collapsed by default.** A ⏱ chip in the floating counters shows
  total elapsed time; clicking expands it. The first expansion shows a short
  reassurance line ("Don't feel it as a hurry, it's just a useful fact :)").
- **Details in the Summary.** Total time, per-section time, total clicks, a
  per-section breakdown, one insight ("you spent the most on…"), counters and
  checks — in the app, not in a separate dashboard.
- **Complete.** The Summary mirrors the play: every selected field appears with
  the input chosen for it. A sample is not a Summary.
- **Local only.** Time and events live with the app's own state under
  `flove:<app>:*` in localStorage. No request, no cookie, no fingerprint, no
  account. Works offline.
- **Clearable.** Reset removes every `flove:<app>*` key it owns and nothing else
  — never `localStorage.clear()`, never the language preference. Run history may
  survive a play reset only when the app offers a separate clear-history action
  and says so in the panel.
- **Honest.** The UI says what is measured and why; the timer is a fact, not a
  score, and it never gates content. Reduced motion does not stop it; the number
  is text, not an animation.
- **Consent only when data leaves.** If a build ever sends stats, it asks first
  and says where. Default is no network.

`apps/language/puzzy/keys/index.html` is the model. `apps/metaphysics/souls.html`
is the earlier version; keys (`apps/language/puzzy/keys/index.html`) is the current reference.

### 13.17.2 · Depth — A1–A5

The ladder is a **capability** ladder, not a second usability ladder.
[§13.18](frontend.md#1318-stages-3-minimum-4-function-5-craft) still decides
which depth an app must reach: minimum → A1, function → A3, craft → A4/A5. A2 is
the persistence prerequisite for history, trends and comparisons; an app that
stores runs must meet it even when §13.18 only asks for A1.

| Capability | **A1 · Measure** | **A2 · Structure** | **A3 · Explain** | **A4 · Advise** | **A5 · Benchmark** |
|---|---|---|---|---|---|
| **Time** | total elapsed + per-section time + total clicks | per-stage duration | vs own baseline | trend across runs | export/compare |
| **Events** | counts + total clicks | typed event log | dwell, undo, scroll | sequences, corrections | cohort signatures |
| **Persistence** | total time in own key | one local run | run history | retention + migration | per-section clear/export |
| **Insight** | raw table | one insight | stage breakdown | evidence-linked advice | local narrative |
| **Advice** | none | static tips | rule-based | confidence + Magic button | adaptive local model |
| **Privacy** | no network | namespaced key | lifecycle documented | consent only if data leaves | k-anonymous benchmark |
| **Sharing** | none | JSON export + Appy share + JPG share | share card | import round-trip | opt-in aggregate |

### 13.17.3 · Measurement schema

One versioned run per app; raw events are the source and `derived` is a
reproducible projection, never the only copy.

```js
{
  v: 1,
  app: "cathy",
  id: "run_…",
  lang: "en",
  modelVersion: "flove-vatican-1",
  startedAt: "2026-12-04T10:00:00Z",
  finishedAt: "2026-12-04T10:04:12Z",
  stages: [{
    id: "order1",
    start: 0,
    end: 42000,
    events: [
      { kind: "move", target: "word_12", from: 4, to: 2, via: "drag", t: 1200 }
    ]
  }],
  derived: { totalMs: 252000, perStageMs: { order1: 42000 } }
}
```

- **One `v`.** Migrations are explicit; an unknown future `v` is rejected with a
  clear message, not silently coerced.
- **Stable ids.** Never key a run by display text; a language switch or rename
  must not break history.
- **Bounded.** A retention cap and a maximum events per run; the log never grows
  without a limit.
- **Plain data.** No functions, DOM nodes or `undefined`; timestamps are integer
  ms or ISO; ordering is deterministic so two exports are identical.
- **Context travels.** `lang` and `modelVersion` ride with the run so later
  comparisons know what they compare.
- **No PII.** No free text unless the app needs it and declares it.

### 13.17.4 · Facts, insight, advice

Keep the three layers separate in the data and in the copy:

1. **Fact** — measured and traceable: "you took 42 s", "12 moves".
2. **Insight** — a comparison to the player's own baseline: "20% slower than
   your usual". It needs a minimum `n`; below that, show the fact alone.
3. **Advice** — an interpretation with evidence, effect and confidence
   (§13.9.3). It is never a score and never a verdict on the person.

**The Magic button.** Advice is reached through the app's Magic control: the
three lenses live on one surface, opened on demand, and never become a permanent
score.

Every figure traces to a source event or a stated formula. An empty or
insufficient-data state is a valid result. The same rule as §13.17.1 holds: the
timer is a fact, not a score.

### 13.17.5 · Persistence, export, consent

- **Key.** `flove:<app>:*`; reset clears only the keys the app owns.
- **Retention.** Cap the number of runs and say the cap in the app; offer a
  per-section clear.
- **Export.** One `flove-portrait/1` envelope with an `analytics` block
  (§13.12): `{ v, app, modelVersion, lang, runs }`, plus the HTML card from the
  same rows. Include raw events and the derived projection; a CSV export, if
  offered, is derived-only.
- **Share.** JSON → import returns the same run. The same rows share to Appy and
  as a JPG card for mobile sharing; the JPG is the readable card, the JSON stays
  the source. **Appy accepts the JSON only** — the JPG is for mobile sharing, not
  an Appy input — and merges every JSON it receives into one unified portrait.
- **Import.** Validate `v`, migrate, and return the same run. A failed import
  leaves the existing history untouched.
- **Consent.** Default is no network. A5 (percentiles, cohorts, cross-player
  aggregates) requires an explicit opt-in, k-anonymity, a stated purpose and a
  revocation path; without those, A5 is not available.
- **Privacy statement.** The app says what is measured, why, how long it is
  kept, how to clear it, how to export it and whether anything leaves the
  device.
