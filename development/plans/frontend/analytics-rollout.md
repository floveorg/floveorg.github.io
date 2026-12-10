---
status: ready
type: ssd
section: frontend/analytics-rollout
created: 2026-12-08
also: [development/standards/frontend/summary.md#1317-analytics, development/standards/frontend/experience/experience.md#exp-analytics, development/standards/data/ai/skills/analyty/SKILL.md]
---

# frontend/analytics-rollout — the massive Summary update

> **Owner:** this plan owns the **order, batches and evidence** of the rollout.
> The contract stays with
> [`summary.md#1317-analytics`](https://flove.org/development/standards/frontend/summary.md#1317-analytics)
> and the pass/fail checklist with
> [`experience.md#exp-analytics`](https://flove.org/development/standards/frontend/experience/experience.md#exp-analytics).
> The runner is
> [`analyty`](https://flove.org/development/standards/data/ai/skills/analyty/SKILL.md).
> This page never restates the ladder, schema or gate.

## 0 · SSD — deployment spec

**What “ready” means.** This page is the single execution spec for the update:
the owner-standard links, the batch order, the per-app checklist, the evidence
and the rollback. It is not a second standard.

**Preconditions**

- `summary.md#1317`, `experience.md#exp-analytics`, `frontend.md#135` and
  `apps.md#app-file-metadata` are the current owners.
- Every `apps/**/*.html` carries the `flove-app-metadata/1` header.
- The plan is approved by the owner; **C1–C8 are resolved**.

**Execution order**

1. **W48** metadata headers — done.
2. **W15 + W49** M0-first sweep with Why = Tour — pair them so the new Why
   item opens a real Tour, not a dead item. **Cathy reference landed 2026-12-08**
   (two-block menu, Why → Tour, About Tour chip, Profile → Appy, Parents/
   Download/Flove.org, Language/Theme in the Flove section). The old
   `.fw-modal` why-slider is inert in Cathy and is removed in the full W49 pass.
   **Willy and Souls landed 2026-12-08** as the second and third references:
   Willy carries the `.app-menu` shell without a theme switch (force-dark);
   Souls carries the `.flove-menu` shell for force-dark apps and keeps its
   worldball inside the Flove section. Both add a real 11-step Tour
   (10 standard slides + Why) built from their existing why slides.
   **Astry and DieSafe landed 2026-12-08**: Astry's header had no dropdown,
   so the logo and title now open a white `.flove-menu`; DieSafe's dead
   Settings/Templates/Privacy rows were removed and its ☰ trigger retired,
   with About opening the existing intro block. Both keep Language and omit
   Theme (force-dark/no toggle).
   **Daty and Crumbly landed 2026-12-08** as the first apps with live menu
   actions: Daty keeps Reset, Export, Import and Tips in the App block (its
   dead "About flove" toast row was dropped); Crumbly keeps Expand, Collapse,
   Reset and Changelog as a "This app" group. Daty's menu was also fixed from
   `position:relative` to viewport-fixed, which had been clipping it off the
   left edge.
   **Trusty and Parenty landed 2026-12-08**. Trusty's Related Apps drawer and
   menu row were removed (no siblings in the menu; Parents carries Apps ·
   Trusty), and its topbar stacking context was fixed so the menu paints above
   the intro card. Parenty mirrors Daty: live Reset/Export/Import/Print stay
   in "This app", the dead About toast row is gone, and its Profile path is
   corrected.
   **MyFamily, Evily and Maty landed 2026-12-08**, completing the Trusty group.
   MyFamily had no dropdown, so logo/title now open a `.flove-menu` (Language
   moved into it); Evily and Maty keep Reset/Print/Changelog in "This app" and
   drop the sibling "All flove apps"/"Crumbler" rows. Maty got the same
   topbar stacking-context fix as Trusty so its menu paints above the intro.
   **Sensy and Varyy landed 2026-12-08**, starting the biology group. Sensy's
   CSS-radio menu became two blocks (Why/About/Profile + Changelog, then
   Flove) and its stray `</div>>` was fixed. Varyy's title menu was restyled
   from individual pills into one panel; the logo now opens it instead of
   reloading, and Reset stays a menu row. App actions in Daty, Parenty,
   Crumbly, Evily and Maty were folded under a divider with no "This app"
   heading, keeping the two-block rule.
   **PracSys and Fity landed 2026-12-08, completing the biology group.**
   PracSys keeps its checkbox menu and folds Reset under the App divider;
   Fity's lockup menu gains Why/About/Profile and a Flove block, and its
   About lives in the shared `<dialog>` with an injected tour chip. Fity is
   English-only, so it omits Language alongside Theme.
   **Goddy and Realy landed 2026-12-08**, starting the metaphysics/social
   group. Goddy's menu was already close: theme moved into the Flove block
   and Parents/Download added. Realy's About toast became the real About
   panel, its ☰ retired in favour of logo/title, and the same
   `position:relative` override that clipped Daty's menu was fixed.
   **Lovy, Hacky and Socy landed 2026-12-08, completing metaphysics/social.**
   Lovy's horizontal pill strip became a vertical two-block panel (dead
   My lists/Stats/Inspiration/Support/Settings rows removed); Hacky and Socy
   moved About/Reset under the App divider and retired their ☰ triggers in
   favour of logo/title. Socy keeps Tree map and Advanced graph as app rows.
   **Keys and Linky landed 2026-12-08**, starting the language group. Keys keeps
   its advanced search row and app actions but drops the Related apps card;
   because i18n re-renders the menu after boot, Why/About use delegated
   handlers so the clicks survive. Linky moves Language into the menu, removes
   the old Puzzy sibling row, and its dead savePop/hideSavePop/closeModal
   references (which threw on every click) are gone.
   **Poly landed 2026-12-08**: it had no header at all, so a dark flove-bar and
   two-block menu were added; the old hidden language radios moved into the
   Flove section, and the tour starts from the About modal.
   **Freed and Shary landed 2026-12-08**, finishing the economy pages. Both
   keep Reset/Changelog (Freed) and parents under Economy; Shary's launcher row
   became Parents, and its Why row is a real button so the placeholder-link
   check stays clean.
   **Wizy landed 2026-12-08, closing the app-page sweep.** Its wide brand menu
   keeps Theme/Language in the foot, drops the Home and Wizy-dev rows, and
   gains Why plus Parents/Download. The slide deck gets a “Take the text
   tour” chip that opens the new 11-step tour; Why opens it at the why step.
3. **W27** launcher state model.
4. **W25** launcher card anatomy.
5. **W29** launcher tour.
6. **T1–T6** tooling and fixtures.
7. **W36** launcher types — navigates to the existing pages.
8. **W39 / W40 / W47** open transition, focus return, type selector contract.
9. **W41 / W43** localization and performance.
10. **W46 / W23 / W24** type parity, apps-tree, future notification bar.
11. **W7** owner app + vocabulary polish, then release.

**Acceptance per batch**

- The batch’s checklist is green.
- `/analyty` is green or a documented exception.
- `/jsony --app` is clean for touched apps.
- `validaty-static`, `check-links`, `check-content` and `check-app-metadata --check` pass.
- No new `localStorage.clear()`, PII or network call.
- M0 is green in the same batch.

**Rollback**

- Each batch is a reversible file edit set; no data migration runs until D7.
- A failed batch restores the last green commit and keeps the previous menu
  shell; the plan stays at the last green batch.
- A failed Appy import leaves the profile untouched (T1).

**Sign-off**

- Owner reviews each batch at close.
- The release is W7; no commit/push without an explicit ask.

## 1 · Goal

Every app page in scope reaches the new Summary contract:

- **L0 Fields** — every selected field and its chosen input is shown in the Summary, not a sample.
- **L1 Measure** — total time, **per-section time** and **total clicks**.
- **L2 Structure** — one versioned run with `v`, stable `id`, `lang`, `modelVersion`, caps.
- **L3 Explain** — per-stage breakdown, one insight, empty/insufficient state.
- **L4 Advice** — three lenses (`flaws`, `careMore`, `careLess`) with evidence/effect/confidence, opened from the **Magic** button.
- **L5 Benchmark and round-trip** — JSON → import → same run; share to **Appy**; **JPG card** for mobile share; A5 only if consent exists.
- Gate **0–9** in `experience.md#exp-analytics` passes, including a11y and bilingual strings.

`L0` is the gate's field check; `L1–L5` follow the `analyty` levels. Gate numbers `0–9` are separate from the level numbers.

**Definition of done per app:** `analyty <app>` reports the same levels it claims; the gate table is green; the **M0 menu/nav/logo** check is green; the app has one Summary, not a second dashboard; and no network call, PII or `localStorage.clear()` was introduced.

## 2 · Scope

Counted from `tools/apps/routing.json` (59 entries):

| Bucket | Count | Pages |
|---|---|---|
| **Core play apps** | 41 | the `apps/**/<app>.html` pages with a play and a `flove-fields` manifest |
| **Launchers** | 8 | Blogy, Browsy, Dealy, Nety, Economy/Offer, Puzzy, Sety, Wizy |
| **Non-app** | 10 | Chacrikun, electrOrchestra, Frotis, Loly, Minioffer, Profily, Questy, Rewardy, Vizy, Vizy2 |
| **Receiver** | 1 | Appy (accepts JSON only, unifies all JSONs given, renders the analytics block) |

Current state from the 2026-12-08 `analyty` pass, split by bucket:

| Bucket | State | Count | Apps |
|---|---|---|---|
| **Core** | Summary + stage/insight | 3 | Cathy, Keys, Souls |
| **Core** | Summary, A1 only | 2 | Fivy, Trusty |
| **Core** | Summary only | 21 | Astry, Comby, Confluenty, Crafty, Crumbly, Daty, Evily, Fity, Goddy, Lovy, Lowy, MyFamily, Poly, PracSys, Raty, Sensy, Shareful, Socy, Varyy, Willy, Wisy |
| **Core** | No Summary | 15 | 2, 23, DieSafe, Freed, Hacky, Inventary, Linky, Maty, Numby, Parenty, Prepy, Realy, Vowy, Wanty, Worthing |
| **Launchers** | Summary | 3 | Blogy, Dealy, Offer |
| **Launchers** | No Summary | 5 | Browsy, Nety, Puzzy, Sety, Wizy |
| **Non-app** | Summary | 1 | Minioffer |
| **Non-app** | No Summary | 9 | Chacrikun, electrOrchestra, Frotis, Loly, Profily, Questy, Rewardy, Vizy, Vizy2 |

Totals: 30 with a Summary, 29 without; the 41 core are 3 + 2 + 21 + 15. The batch tables below are the authoritative order.

**Export pass scope:** core plays only. Launchers, demos and non-app pages are excluded from L5/gate #3 (JSON → import, Appy share, JPG share).

## 2.1 · About + Why gap inventory and options

**Already have About + Why** (26): Willy, Cathy, Souls, Daty, Parenty, Realy, DieSafe, Varyy, Crumbly, Hacky, Socy, Lovy, Goddy, Trusty, Sensy, PracSys, MyFamily, Astry, Keys, Wizy, Poly, Linky, Evily, Maty, Shary, Freed. They keep the Reasons chips; **W49** turns their Why button into the Tour and retires the separate why-slider.

**Core apps with About, missing Why** (7): Fity, Fivy, Inventary, Lowy, Wanty, Wisy, Worthing. Add the Reasons/Why bar and a Why menu row; keep the existing About copy.

**Core apps missing both About and Why** (9): 2, 23, Comby, Confluenty, Crafty, Numby, Prepy, Raty, Vowy. Add a minimal About host first, then the Why bar and menu row.

**Launchers**
- About present, missing Why (3): Blogy, Browsy, Dealy.
- Missing both (3): Nety, Offer/Economy, Sety.
- Why present, missing About (1): Puzzy.
- Both present (1): Wizy.
- No export pass any of them; M0 menu/nav/logo applies.

**Non-app pages** (10): Chacrikun, electrOrchestra, Frotis, Loly, Minioffer, Profily, Questy, Rewardy, Vizy, Vizy2. No export pass and no analytics pass; **M0 on every page**, with room for more rows; no menu exception list.

### Options

1. **Full core + minimal launchers (Recommended).** Add About + Why to the 9 core without, Why to the 7 core with About, Why to the 3 launchers with About, and M0 menu/nav/logo everywhere. Launchers, demos and non-app pages get **no export pass**.
2. **About-first.** Add Why only to the 7 core that already have About; leave the 9 without About for a later pass. Lower effort, but 9 core apps stay without a What/Why pair.
3. **Why-first.** Add a Why host to all 16 core apps even where About is missing; add About later. Faster to Why, but the Why sits without the What, which is the wrong reading order.
4. **Defer.** Keep the current 26 and add the remaining 16 core + launchers to pendings. Lowest effort, but the gap stays visible.

### Why option 1

Option 1 is the only one that leaves every core app with a readable **What → Why** pair and a consistent menu. It separates the work cleanly:

- **About** is the app’s own What panel; it uses the copy already in `about-texts.md` where it exists.
- **Why** is the Reasons + Why bar and the Why menu row, fed by the app’s `why-tours.md` verses.
- **M0** is the menu/nav/logo pass, applied in the same edit so a new Why row does not land in a menu that still uses the old trigger, mark or nav tab.
- **Launchers and non-app pages** are excluded from the export pass; they get only the shell they can meaningfully carry.

The cost is one extra pass over the 9 no-About apps and the 3 launchers. The risk is menu drift; M0 is checked in the same batch to catch it.

## 3 · Order

Every batch includes **M0** — menu, nav and logo — in the same edit as the About/Why/Summary work. M0 is not a separate late batch.

### Batch 0 · Reference (1 app)

| App | Why first |
|---|---|
| **Cathy** | already has A1–A3, `RUNS_KEY`, `analytics`, per-stage time and the three advice tabs. It is the shortest path to a full L0–L5 reference. |

Deliverable: Cathy is the canonical inline implementation; its diff becomes the template for the next batches.

### Batch 1 · Depth siblings (2 apps)

| App | Work |
|---|---|
| **Keys** | add A2 versioned runs/analytics, L3 JPG/Appy, L4 Magic; keep its time-stats and insights |
| **Souls** | same A2/L3/L4 pass; keep its `timestats` and per-stage model |

### Batch 2 · Curated 16 (16 apps)

The remaining core apps of `about-sections.md` / `about-texts.md` (Wizy is a launcher, Batch 5):
Astry, Crumbly, Daty, DieSafe, Goddy, Hacky, Lovy, MyFamily, Parenty, PracSys, Realy, Sensy, Socy, Trusty, Varyy, Willy.

Each gets the full L0–L5 pass against its own Summary host.

### Batch 3 · Six added-about apps (6 apps)

Poly, Linky, Evily, Maty, Shary, Freed.

### Batch 4 · Remaining core (15 apps)

- **4a · Summary exists (10):** Comby, Confluenty, Crafty, Fity, Fivy, Lowy, Raty, Wisy, Worthing, Wanty.
- **4b · No Summary (6):** 2, 23, Inventary, Numby, Prepy, Vowy.

4b decides one of two outcomes per app:
1. add a minimal Summary host (a panel, not a second dashboard), or
2. record a documented exception in the standard's own exception list.

### Batch 5 · Launchers (8 apps)

Blogy, Browsy, Dealy, Nety, Economy/Offer, Puzzy, Sety, Wizy.

- **M0 menu/nav/logo** for all eight.
- **About/Why** only where the launcher has that surface (see §2.1).
- **No export pass**: no L5/gate #3 JSON → import, Appy share or JPG share on a launcher.
- A launcher that keeps a Summary gets L0/L1 only; the rest stop at M0.

### Batch 6 · Non-app (10 pages)

Chacrikun, electrOrchestra, Frotis, Loly, Minioffer, Profily, Questy, Rewardy, Vizy, Vizy2. These are demos, docs or tools, not app plays. **No export pass and no analytics pass.** **M0 applies to every page** — the two-block menu with room for more rows; no exception list.

### Appy · receiver

Appy is not in the 41 plays. It reads the analytics block and accepts **JSON only** from Share to Appy; the JPG is for mobile sharing, not Appy. Appy delivers one **unified JSON** containing all the JSONs given. Add the **Appy profile export check** to Batch 5’s acceptance:

- profile JSON exports with the `analytics` block;
- Appy accepts JSON only; a JPG is rejected with a clear message;
- several JSONs merge into one unified JSON without losing rows or runs;
- profile export → import returns the same unified profile and runs;
- a failed import leaves the profile untouched.

## 4 · Per-app checklist

Use this order for every app; stop at the first failing level and record the gap.

| Step | Owner | Evidence |
|---|---|---|
| **M0** | **Menu, nav and logo:** correct inline mark + favicon; logo/title opens the menu; **two blocks only** — **App** = Why · About (Tour inside) · Profile (to Appy); **Flove section** = Parents (actual chain: Sensy → Apps, Bio; Fity → Docs; electrOrchestra → Music; fallback → Flove.org) · Download (raw GitHub file) · Flove.org · Language/Theme switches; leave room for more rows; Why before About; nav tab uses the app mark, not the sprout | §13.5 · §13.7 |
| 0 | Summary host exists; every selected field + input is shown | `#exp-analytics` #0 · `summary.md#1317` |
| 1 | ⏱ total, per-section time, total clicks; local `flove:<app>:*`; reset | `analyty` L1 |
| 2 | one versioned run: `v`, `id`, `lang`, `modelVersion`, caps | `analyty` L2 |
| 3 | per-stage breakdown, insight, empty state | `analyty` L3 |
| 4 | three lenses + evidence/effect/confidence, opened by **Magic** | `analyty` L4 |
| 5 | JSON → import → same run; Appy share; JPG share; A5 consent | `analyty` L5 · `jsony --app` |
| 6 | bilingual strings, `aria-live`, tabs, reduced motion | `validaty` |

**One owner rule:** the standard owns the fields; the app owns its Summary label and copy. Do not copy the ladder into the app.

## 5 · Data and keys

Use the schema in
[`summary.md#13173-measurement-schema`](https://flove.org/development/standards/frontend/summary.md#13173-measurement-schema)
and the export contract in
[`frontend.md#1312`](https://flove.org/development/standards/frontend/frontend.md#1312-model).
No second envelope, no second download.

Suggested local keys (one per app, never shared):

```text
flove:<app>:runs:v1       versioned runs
flove:<app>:fields        last selected fields, if the app needs a draft
flove:<app>:summary       only where the app already has a summary draft
```

Reset removes every `flove:<app>*` key it owns; never `localStorage.clear()`, never `flove:lang` or `flove:theme`.

## 6 · Risks and guards

| Risk | Guard |
|---|---|
| A shared runtime would break self-containment | inline the block per app; copy the reference implementation, do not add `apps/shared/` |
| A second dashboard | the Summary host is the only surface; no floating duplicate |
| Duplicate Magic/Share | hook the app’s existing Magic and Share controls first; add a control only when absent |
| Field sampling | use the `flove-fields` manifest; a sample is a gate failure |
| PII in fields | no free text unless the app already declares it; never print stored values in the audit |
| JPG size / canvas | derive from the same rows; no external library; cap dimensions |
| Appy double-write | one `via:'share'` record, Appy re-validates on read |
| A5 overreach | no aggregates without consent, k-anonymity, purpose and revoke; otherwise N/A |
| Retention growth | cap runs and events in the app; state the cap in the panel |
| i18n drift | every new label gets EN/ES; test the language switch |

## 7 · Evidence per batch

```sh
/analyty <app>                   # the skill, per app, in the report format
/jsony --app <id>                # the export surface, per app
python3 tools/dev/checks/jsony.py --no-write
python3 tools/dev/checks/validaty-static.py
python3 tools/dev/checks/check-links.py --check
python3 tools/dev/skilly.py      # only if a skill changes
```

A batch closes only when the apps in it have a green `analyty` report or a documented exception, and the gate list in `development/AGENTS.md#sync` stays green.

## 8 · Tracking

- This plan owns the batch order and the per-app state.
- `development/tasks/pendings.md` owns the live blockers; the existing **WHY** section is the precedent for a non-canonical rollout appendix.
- A batch is not a new hito; only a change to the standard or a milestone state goes through the regular task flow.
- The first app to finish (Cathy) is the **reference implementation**; every later batch copies its structure, not its copy.

## 9 · Open decisions

These should be closed before Batch 0 starts; each is a plan decision, not a new standard.

| # | Decision | Why it matters | Default |
|---|---|---|---|
| D1 | **Parents source** — the app-types standard in `development/index.html` → Apps → Types (derived from `routing.json`); no siblings | hand-typed menu links drift | Sensy → Apps, Bio; Fity → Docs; electrOrchestra → Music; fallback → Flove.org |
| D2 | **No-Summary host** — where the minimal host lives | the standard allows a host or an exception; every app needs one answer | inline `<section class="summary" id="summary">` after the main content, hidden until opened by Magic/Share; never a separate dashboard |
| D3 | **Magic fallback** — hook the existing Magic control; add one only when absent | L4 requires the advice surface to be reachable | Magic reads `window.floveSummary()` results; one loopy click adds randomised preposition/conjunction items |
| D4 | **JPG card spec** — mobile share card | the JPG must be readable on a phone and derived from the same rows | 1080 × 1350 portrait, JPEG q≈0.9, same rows, no external library |
| D5 | **Appy profile contract** — JSON only, no JPG; unified export | Appy is the receiver and must not turn into an image gallery | accept `flove-portrait/1` JSON only; one unified JSON containing all JSONs given; reject bad import untouched |
| D6 | **Field coverage and PII** — `flove-fields` is the list; free-text only where declared | L0 says "every selected field'; sampling is a gate failure | manifest first; declared free text only |
| D7 | **Migration** — legacy `flove:<app>` keys and old runs | a rename or key change must not break history | explicit migration, no silent coercion |
| D8 | **Test matrix** — friendly mobile first; owner tests/polishes apps and vocabulary after the update, before release | the gate includes a11y and i18n | prepare mobile-friendly, run the four axes per batch, leave the final app/vocabulary polish and mobile test to the owner |
| D9 | **Release cadence** — publish per batch or at the end | the plan needs a point where a batch is live | publish at batch close, after evidence |
| D10 | **Menu section per bucket** — which links each bucket carries | launchers and pages have different parents | all: Parents (actual chain) · Download (raw GitHub) · Flove.org · Language/Theme; fallback → Flove.org only; leave space for more |

## 10 · What else we can add

| # | Addition | Value | Cost |
|---|---|---|---|
| W1 | **Menu audit checker** — a `check-menu.py` gate for Why → About order, two blocks, Parents links, raw GitHub Download, Language/Theme switches, logo trigger, nav-tab mark | catches menu drift across 59 pages in one run | one new checker + gate wiring |
| W2 | **Download manifest** — one map of app → GitHub raw path and download URL | the Download item never points at a missing file | small JSON + check |
| W3 | **Appy merge test** — feed two or more portraits, assert one unified JSON, dedupe by run id, newest wins | proves the “all JSONs given” rule | a conformance fixture |
| W4 | **Magic word pool** — EN/ES prepositions and conjunctions, randomized per loopy click, seeded per run | makes the advisory loop feel generative without inventing data | small bilingual list |
| W5 | **JPG mobile card spec** — 1080 × 1350, safe margins, share text, alt text, link back | the card is readable and attributable | one canvas helper per app |
| W6 | **Mobile menu test** — 40 px targets, scroll, focus trap, reduced motion | mobile-friendly before the owner’s final test | part of D8 |
| W7 | **Release checkpoint** — after the last batch, the owner tests/polishes apps and vocabulary, then a new release lists the changed pages | closes the rollout | uses the existing release flow |
| W8 | **Parents map** — one per-app map from the app-types standard in `development/index.html`: Sensy → Apps, Bio; Fity → Docs; electrOrchestra → Music; fallback → Flove.org only | no dead Parents link | small JSON + check |
| W9 | **Old-menu removal** — delete Related Apps, Common tree, separate Tour/Language/Theme rows; keep their state and links where they still belong | two blocks only, no orphan CSS/JS | one cleanup pass per app |
| W10 | **Switch move** — Language and Theme become switch rows in the Flove section, still on `flove:lang` / `flove:theme` | one place for the global switches | one move per app |
| W11 | **About · Tour · Profile** — **Why opens the Tour**; About carries a **Tour chip** to the same Tour; Profile goes to Appy; remove duplicate Profily/appy links | one Tour, two entry points; one Profile target | one consolidation per app |
| W12 | **Skill/doc audit** — update `newappy`, `optimizy`, `validaty`, `texty`, `translaty` references to the old four blocks and the moved switches | no stale menu instructions | one docs pass |
| W13 | **Menus everywhere** — launchers, demos and pages all carry the two-block shell; leave space in the Flove section for more rows | one menu language on every page | one shell pass per page; no exception list |
| W14 | **PracSys → Souls verb bridge** — read `flove.pracsys.v1` → `verbs` (slotId → array), map the PracSys slot ids to Souls system ids, fill Souls’ `.pick-suggest`, and fall back to the built-in system verbs; local only, read-only. **This is the only cross-app bridge in scope.** | the two biology apps speak the same system language | one bridge adapter in Souls + one slot→system map |
| W15 | **M0-first sweep** — apply the two-block menu to every page before Batch 0, then each batch only verifies M0 | one menu pass instead of 59 small edits inside analytics batches | touches every page early; isolate it in one branch |
| W16 | **Menu state test** — open/close, Escape, focus trap, Language/Theme switch, Parents/Download/Profile targets | the shell is usable, not just present | one manual/static check per bucket |
| W17 | **About short phrase** — add one short sentence to each About; no full tour-copy rewrite | keeps the About readable without a copy pass | one line per app |
| W18 | ~~Breadcrumb + app search~~ | **rejected** | the Profile + Parents menu is enough for now |
| W19 | ~~Floating action dock~~ | **rejected** | replaced by W24 |
| W20 | ~~Deep links~~ | **rejected** | not now |
| W21 | **Keyboard and focus** — unify across menus and panels: `?`, `Esc`, `←/→`, focus trap and return, `aria-expanded` | one keyboard model for every app | one checklist per app |
| W22 | **Launcher commonalities** — common shell and header, card anatomy, empty/loading states, keyboard, safe-area; each launcher keeps its own metaphor | common feel without flattening the launchers | one design pass |
| W23 | **apps-tree.html** — create `apps/apps-tree.html` with the tree panel (styles + script) moved from `development/index.html`; `development/index.html` removes the Tree/Types subtabs and keeps Types only; `apps/index.html` adds a Tree button in the bottom dock, moves the house to the bottom middle, and links Tree → `apps/apps-tree.html` | the tree gets its own home and Types gets the space | new page + extraction + link pass |
| W24 | **Future notification bar** — Magic, Beeps, Messages, Funds, Settings; deferred until those features exist | one place for future notifications | future work |
| W25 | **Launcher card anatomy** — mark + name + one-line role + count/status; same tokens, local shape (ball/ring/tile/node) | cards read the same without flattening the motif | one design pass |
| W26 | ~~Launcher search/filter~~ | **rejected** | no search, no filter |
| W27 | **Launcher state model** — empty, loading, error, offline, no-results; same copy/skeleton, no layout shift | predictable behaviour in every launcher | shared copy + per-launcher skin |
| W28 | **Launcher view switcher** — covered by **W36 Launcher types**; one selector, the existing launchers are the alternate types | same control, different bodies | see W36 |
| W29 | **Launcher tour** — short tour of the launcher; same 10-slide rhythm, opened from Why/About | the launcher explains its own map | one copy pass |
| W30 | **Launcher badges + focus** — count/new/tier/offline badge; focus ring and dim-others | glanceable state, keyboard clear | one design pass |
| W31 | **Launcher token table** — card size, padding, gap, radius, badge position, focus ring, motion durations | one visual grammar, local shapes | one token sheet |
| W32 | **Launcher data contract** — counts, roles, categories from `routing.json`; no hand-typed numbers | counts never drift | one small extractor |
| W33 | **Launcher copy deck** — one-line role per app + empty/loading/error/no-results EN/ES | same voice in every launcher | one copy pass |
| W34 | **Launcher a11y semantics** — one link per app, `aria-label`, `aria-current`, list semantics, focus return | the grid/ring/bubble field is usable by keyboard and screen reader | one audit per launcher |
| W35 | **Launcher visual QA** — mobile/desktop, light/dark, reduced motion, no layout shift | catches the states that break the motif | screenshots per launcher |
| W36 | **Launcher types** — keep the existing launcher pages; the type selector **navigated** to each (default Apps grid, Field Puzzy, Ring Trusty, Graph apps-graph, optional List). **Retired 2026-12-08.** | one product, different bodies | selector removed + parity pass |
| W37 | ~~Search relevance~~ | **rejected** | no search |
| W39 | **Open transition** — one card/ball/node open; same easing and duration; reduced motion respected | the types feel related when opened | one motion pass |
| W40 | **Focus return** — app/tour/menu → the same card, ball or node | keyboard users do not lose their place | one focus pass |
| W41 | **Launcher localization** — category names, role lines, state copy, EN/ES | the shared shell stays bilingual | one copy/i18n pass |
| W43 | **Launcher performance** — lazy marks, no layout shift, preload above the fold | big launchers stay fast | one perf pass |
| W46 | **Type parity test** — same apps, counts, states, keyboard, focus and empty/loading in every type | a type change never changes the content | one fixture per type |
| W47 | **Type selector contract** — ~~default selected, `flove:launcher-type`, fallback to default when a type fails~~ **Retired 2026-12-08 with W36.** | the type choice survives and never traps | one small contract |
| W48 | **App file metadata header** — every `apps/**/*.html` starts with the `flove-app-metadata/1` block; `type` from the Types table; field/category stay in `routing.json`; recategorization updates the header; `check-app-metadata.py --check` is the gate | one machine-readable metadata line in every file | insertion + checker pass |
| W49 | **Why = Tour** — merge the why-tours lines into the app Tour; retire the separate Why slider; keep the Reasons chips; the Why button opens the Tour | one Why surface, no duplicate overlay | one content merge per app |
| W50 | **Standards docs alignment** — update every related md page (summary, experience, frontend, apps, vocabulary, skills) to the new menu, metadata, analytics and share; no stale Related Apps/Common tree/Tour rows | docs and files tell the same story | one docs pass |

## 13 · Accepted next wave

**Wave 1, in order:**

1. **W27 · Launcher state model** — empty, loading, error, offline, no-results.
2. **W25 · Launcher card anatomy** — mark + name + role + count/status.
3. **W29 · Launcher tour** — short tour, opened from Why/About.

**Tooling, in parallel:**

| ID | Task |
|---|---|
| **T1** | Appy merge fixture: several JSONs → one unified JSON |
| **T2** | PracSys → Souls fixture: verbs map, suggestions, fallback |
| **T3** | JPG fixture: 1080 × 1350, safe margins, share text |
| **T4** | Raw-download check: every Download URL resolves |
| **T5** | Reset / retention / PII / security / offline bundle |
| **T6** | Rollout dashboard: batch, apps, owner, evidence, date |

**Wave 2 accepted:** W36 launcher types, **W39 open transition**, **W40 focus return**, W41 localization, W43 performance, W46 type parity, **W47 type selector contract**, **W48 app metadata header**, **W49 Why = Tour**, **W50 standards docs alignment**.

**Launcher types (W36):**

- **Default · Apps grid** — the current catalogue view, selected by default.
- **Field · Puzzy** — bubble field + category nodes.
- **Ring · Trusty** — hub and threaded figures.
- **Graph · Apps graph** — the node graph.
- **List · compact** — the optional extra type.
- Same app data, counts, roles, states; **no search, no filter**.
- ~~One small type selector; `flove:launcher-type` default~~ (retired 2026-12-08); **W46** still proves link/coverage parity.

**Wave 2 candidates:** W30 badges/focus, W31 tokens, W32 data contract, W33 copy deck, W34 a11y semantics, W35 visual QA.

**Rejected:** W26 search/filter, W37 search relevance.

W1–W3 run as one efficiency pass: one menu-audit fixture, one download manifest and one Appy merge fixture, not three separate harnesses.

## 11 · Backlog — all other ideas

Ideas not yet scheduled are kept here. **Status:** `candidate` = can enter a batch; `covered` = already in W/D/M0; `deferred` = after the update; `skip` = decided against.

| ID | Idea | Status | Where / note |
|---|---|---|---|
| **G01** | Reset + retention audit: only `flove:<app>*`; caps stated; no `localStorage.clear()` | candidate | new audit |
| **G02** | PII / free-text audit: declared free text only; redact from JSON/JPG | candidate | extends D6 |
| **G03** | Summary host for no-Summary apps | covered | D2 · 4b |
| **G04** | Raw Download manifest | covered | W2 |
| **G05** | Parents map from `development/index.html` Apps → Types | covered | W8 |
| **G06–G12** | Per-batch M0 → L0 → L5 | covered | §4 checklist |
| **G13** | Cross-app bridge inventory | skip | only PracSys → Souls |
| **G14** | PracSys → Souls bridge test | candidate | extends W14 |
| **G15** | Appy unified JSON schema | covered | D5 · W3 |
| **G16** | Legacy menu cleanup | covered | W9 |
| **G17** | About short phrase, not a tour-copy rewrite | covered | W17 |
| **G18** | i18n / a11y matrix | covered | D8 · W6 |
| **G19** | Performance budget: lazy Summary, caps, no network | candidate | new |
| **G20** | Security / escaping: HTML, JPG, portrait, no secrets | candidate | new |
| **G21** | Offline test: play → Summary → export → JPG → Appy | candidate | new |
| **G22** | A5 consent: N/A unless opt-in, k-anonymity, revoke | covered | standard |
| **G23** | Mark / nav-tab propagation | covered | M0 · W6 |
| **G24** | Catalogue / docs alignment | covered | W12 |
| **G25** | Conformance harness | skip | owner tests instead |
| **G26** | Rollout dashboard: batch, apps, owner, evidence, date | candidate | new |
| **G27** | New release after the batch set | covered | W7 |
| **G28** | Owner tests/polishes apps + vocabulary before release | covered | D8 · W7 |
| **G29** | A5 benchmark design | deferred | only if an app wants it |
| **G30** | Cross-app semantic layer | deferred | only PracSys → Souls now |
| **N1** | Persistent back/launcher affordance | covered | menu Profile + Parents is enough for now |
| **N2** | Recent apps on the launcher | rejected | not now |
| **N3** | Safe-area + 40 px targets | covered | W6 · W22 |
| **N4** | One icon/label vocabulary for Why/About/Tour/Summary/Magic/Share | covered | W12 · W22 |
| **N5** | Preserve active tab/scroll on return | rejected | not now |
| **N6** | Clear Home / Apps / Flove.org labels | covered | W22 |
| **N7–N9** | Dock icons: Launcher, Summary, Magic, Share | rejected | replaced by W24 when notifications exist |
| **N10** | Focus trap and focus return | covered | W21 |
| **N11** | Deep-link hash state | rejected | W20 rejected |
| **N12** | Launcher recents | rejected | N2 rejected |
| **N13** | Global app search | rejected | W18 rejected |
| **N14** | Breadcrumb | rejected | W18 rejected |
| **N15** | Floating action dock | rejected | W19 rejected |

**Guardrails for the backlog:** no shared runtime; no second dashboard; no score or verdict; no export pass on launchers/demos/non-app; no new envelope; no bridge other than PracSys → Souls; no conformance harness.

## 12 · apps-tree.html plan (W23)

1. **Extract.** Move the `#apps-tree` panel content, its tree CSS and its tree script out of `development/index.html` into `apps/apps-tree.html`. Keep the nodes generated from `tools/apps/routing.json`; never hand-write the tree.
2. **Types-only.** In `development/index.html`, remove the Tree/Types subtabs and leave `#apps-types` as the only Apps panel, using the freed vertical space.
3. **Tree button.** In `apps/index.html`, add a Tree button in the bottom dock where the house sits; move the house to the bottom-middle slot; the Tree button opens `apps/apps-tree.html`.
4. **House form.** `apps-tree.html` keeps the house form at the bottom middle, with the same return/home behaviour as the catalogue.
5. **Evidence.** `check-links` passes; `apps-tree.html` opens offline; Types still renders; the Tree button reaches the page; the house returns to Apps.

**Landed 2026-12-08.** `apps/apps-tree.html` was created as a **generated**
page: its inline data comes from `tools/apps/routing.json` (59 apps, 5
categories, folder groups), so the tree is not hand-written. It carries the
standard metadata header, the house at the bottom middle, the launcher menu
item named “Tree”, and links every app. `apps/index.html` now has a **Tree**
button in the bottom dock beside the house. Also done: the Tracker's
Tree/Types subtab is now **Types only** (`build-tracker.py` + the static
`development/index.html` shell), and the Types panel links to
`../apps/apps-tree.html`. The tree panel, its subtab and its row mapping were
removed; the tree lives only in the new page.

**Launcher menu placement (owner, 2026-12-08).** The launcher menu is **one
more item in the launcher's own choice row**, not a separate shell: a
highlighted tile **named after the launcher** (e.g. “Apps”). Clicking it opens
the standard two-block menu. Reference implemented in `apps/index.html`: the
tile sits beside Graph/Entrance/Boxes, the panel carries Why · About · Profile
and Flove (Parents fallback → Flove.org, Download, Flove.org, Language), and
About opens a small launcher About with a Tour chip. Language labels drive the
existing house radios, so there is one language state.

**Close-out (2026-12-08).** The app sweep is complete: every app page and all
selected launchers carry the shell; `tours-03.4f` moved to **hecha**. Appy now
accepts **JSON only** (JPG and other files are rejected before any play is
added), accepts several files in one pick, and exposes
`window.floveAppyUnified()` as the single profile JSON that flattens every
play; the Upload card says “JSON only. Several files merge into one profile.”
The tree has its own generated page and the Tracker is Types-only.
**W36 type selector removed (2026-12-08).** The Grid · Field · Ring · Graph
bar was retired everywhere and `apps/launcher-types.js` was deleted: it carried
a second launcher vocabulary that competed with the standard field taxonomy.
The launcher pages remain; the selector no longer navigates between them.
Remaining wave work: W39/W40 motion and focus passes, W46 parity and the Appy
PRO packaging.
**Appy PRO packaging (defined 2026-12-08):** “PRO/full package” means the
complete local export bundle a person can carry: the unified
`flove-profile` JSON (`exportProfile()` / `window.floveAppyUnified()`, all
plays merged), the `flove-settings` JSON (`getSettings()`), and the
shareable self-contained profile HTML snapshot (`View & Export` /
`buildProfileHtml()`). No network, no new schema; the Privacy Export block
exposes the JSON downloads explicitly beside the existing View & Export /
Rendery path.
**Menu/copy pass (2026-12-08):** the standard two-block shell is now applied
to more pages that had a partial or one-block menu: `apps/biology/fity.html`
(Flove label), `apps/language/sys/appy/index.html` (split into App/Flove blocks),
`apps/language/puzzy/fivy.html` (Why · About · Profile + Parents · Download ·
Flove.org · Language), `apps/language/puzzy/raty.html` (full two blocks + About
and Tour), `apps/language/puzzy/comby.html` and
`apps/language/puzzy/confluenty.html` (new menu + About/Tour),
`apps/language/puzzy/onty/index.html` (Flove block + Why), and
`apps/language/puzzy/prepy.html` / `vowy.html` (self-contained two-block menu +
About/Tour). `apps/language/puzzy/wisy.html` got the same rows in its existing
menu panel. Remaining About/Tour copy is drafted with two versions per page in
`development/plans/frontend/copy-about-tour-remaining.md` for the owner.
**W39/W40 motion and focus landed:** `apps/launcher-focus.js` gives the Puzzy
balls, Trusty figures and graph leaves one press animation (scale .96 +
opacity, 180 ms, disabled under reduced motion), remembers the app link in
`sessionStorage`, and on return focuses the same card/ball/node with a visible
return ring. Wired on Puzzy, Trusty and Graph; the grid uses its own tile.
**W46 parity landed as a gate:** `check-launcher-parity.py` verifies every
internal link resolves and each launcher body keeps its expected coverage
(grid 4, field 20, ring 9, graph 32 unique links). The bodies are deliberately
different, so this is link/coverage parity, not a claim that every body lists
the same 59 apps. The selector check was dropped with the W36 removal. Wired
into both AGENTS gate lists; `tours-03.4g` → **hecha**.
**W41 shared-shell localization landed:** `launcher-menu.js` carries EN/ES
label pairs, syncs `html[lang]` from the page's language radios, and switches
without reload (the retired selector had the same pairs); `apps/index.html`'s in-row panel
also carries EN/ES spans (the page is Spanish-first). Launcher page copy
outside the shell is still the owner's polish pass.

**Launcher rollout (2026-12-08).** The same item is now on Bio, Linguistics,
Music, Puzzy, Inside, Social, Economy, Dealy, Trusty, Science and Sys through
one self-contained `apps/launcher-menu.js` (styles, tile, panel and About are
injected; the page only adds a data-attribute script tag). The tile is named
after the launcher and fixed bottom-right; Language appears only where the
launcher already has language radios, and the rainbow catalogue
(`apps-full.html`) and graph (`apps-graph.html`) are deliberately excluded.

This is a **navigation** change, not an analytics pass. It can run before or beside the M0 sweep.

## 14 · Conflicts — resolved

| # | Conflict | Decision |
|---|---|---|
| **C1** | Why = Tour vs Why slider | **Why = Tour everywhere.** Merge the why-tours lines into the Tour; retire the separate Why slider; keep the Reasons chips. **W49.** |
| **C2** | Launcher types | **Keep the existing launcher pages; remove the type selector.** The Grid/Field/Ring/Graph bar was retired 2026-12-08; the bodies stay reachable from their own links. |
| **C3** | Metadata type values | **Keep the Types values:** Fity `page`, Appy `standard`, music/index `launcher`. |
| **C4** | Parents source | **Owner examples:** Sensy → Apps, Bio; Fity → Docs; electrOrchestra → Music; fallback → Flove.org. |
| **C5** | Download URL | **Yes:** `raw.githubusercontent.com/floveorg/floveorg.github.io/main/<path>`. |
| **C6** | Old menu blocks | **Remove** Related Apps and Common tree from every menu; the tree lives in `apps/apps-tree.html`. |
| **C7** | Tracker queue cap | **Resolved:** `hardCap` raised 1566 → **1573**; live tasks 1573, headroom 136. |
| **C8** | App actions in the new menu | **Keep them in the App block** after Profile (Export, Import, Expand/Collapse, Tips), or move Reset to its own row (§13.9). Never a third block. Force-dark apps omit the Theme switch. |

## 15 · Tracker tasks

Added under hito **`tours-03 · menu · tour · metadata · stats`**, which now sits at
`part` with **7 tasks**. The queue cap moved from 1566 to **1573** (live tasks
1573, headroom 136). The rows are live in
[`milestones.json`](https://flove.org/development/tasks/milestones.json) and
`common.json`.

| Task | State | Owner evidence |
|---|---|---|
| **tours-03.4a** Owner and scope | hecha | this plan §0 · execution order, batches, evidence |
| **tours-03.4b** Align related standards pages | pendiente | this plan §15 |
| **tours-03.4c** App metadata headers + checker | hecha | `check-app-metadata.py --check` → 88 headers |
| **tours-03.4d** M0 menu + Why = Tour in Cathy | hecha | Cathy ships Why → Tour, About chip, Profile, Flove section |
| **tours-03.4e** Verify the menu/Why shell | hecha | headless checks: Why → Tour title, chips, no JS errors |
| **tours-03.4f** Roll the shell to every app | parcial | Cathy, Willy and Souls landed; batch continues |
| **tours-03.4g** Launcher types + parity | pendiente | this plan §13 |

The canonical rows stay in
[`milestones.json`](https://flove.org/development/tasks/milestones.json); the plan keeps the
order and the evidence.
