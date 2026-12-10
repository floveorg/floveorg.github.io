<!-- CONTEXT:BEGIN
schema: flove-page/1
id: frontend/experience
path: development/standards/frontend/experience/experience.md
trunk: frontend
topic: experience
kind: topic
status: stable
html_place: ["#apps"]
owns: ["UX tiers", "model labels", "pending surfaces", "analytics gate"]
updated: 2026-12-04
read_next: ["#ux-flags-evidence", "#ux-1318-minimums", "#exp-analytics", "#ux-audit-scope", "#ux-frontend-stages", "#ux-experience-stages", "#ux-experience-plan", "#ux-visual-craft-plan", "#exp-quality-03", "#exp-quality-05", "#exp-quality-06", "#exp-tours-02", "#exp-quality-09", "#exp-quality-10", "#exp-quality-11", "#exp-quality-12", "#exp-tours-05", "#exp-quality-13", "#exp-tours-06"]
CONTEXT:END -->

# Experience

```text
frontend/
├─ frontend.md                         §13 catalogue · §13.12 export owner
├─ accessibility/accessibility.md      a11y pass owner
├─ experience/experience.md            §14 gates  ★ YOU
├─ apps/apps.md                        app tree / shell / tiers
├─ summary.md                         §13.9 summary panel owner
├─ counters.md                   ✗     → frontend.md#138-counters
├─ publish.md                    ✗     → frontend.md#flove-publish-to-appy-1315
├─ routing-colours-db.md         ✗     → frontend.md#routing-colours-optimisation-and-future-databases
├─ export.md                     ✗     → frontend.md#1312-model
└─ optimizy-pass.md              ✗     removed, no home
See also: ↑ ../../../../README.md · ↓ data/content/json.md · → data/ai/skills/optimizy/SKILL.md
```


<a id="css-abstraction-checklist"></a>
## CSS abstraction checklist (§13.16)

**Trunk status (2026-11-15): no app links shared CSS.** Every app in the trunk is
self-contained — it carries its own palette and, where it uses the family skin,
an inlined copy of `flove.css` pruned to the components it actually renders
(Raty and Socy are the reference for that pruning).

| App | Shared CSS | Tokens | Notes |
|---|:---:|---|---|
| all 48 routing apps | — (inline) | per-app `--app-accent*`, `--ink`, `--line`, `--panel` | no `href` to `addons/` anywhere |
| `addons/code/css/flove.css` | reference copy | canonical token block | shipped in the offline package, never loaded at runtime |

The canonical tokens (`--ink`, `--line`, `--card`, `--signal`) live in that
reference file; apps redeclare only their accent overrides. `.flove-focus`,
`.flove-selected` and `.flove-lift` remain the shared interaction vocabulary —
they travel inside the inlined copy, not through a stylesheet link.

## Onboarding copy

Every 10-step sequence follows the same rhythm: welcome · the one idea · the
first field · the main action · a second layer · review · save/export · privacy ·
a power tip · done/start again.

The full 30-app table is owned by
[`plans/frontend/experience.md#app-blocks`](../../../plans/frontend/experience.md#app-blocks);
`language.md` links to the same table. No app copy is restated here.

## Central navigation

Central apps share a 48px bottom bar injected by `flove.js`: logo left, full-screen
menu, chapters mirroring `apps/`, two levels (Category → App), current app from
the URL. No per-app topbar. Full spec:
[`plans/backend/systems.md#central-navigation-bottom-bar`](../../../plans/backend/systems.md#central-navigation-bottom-bar).

<a id="model-labels"></a>
## Model labels — Else and the two Browsy chips

**Else** was a dashed chip below Authy meaning “everything outside the flove
loop”. It had no data model, owner, class or index page. **Decided 2026-11-18:
retire the chip** (O24=B); the decentral diagram removes the chip and its
Authy→Else arrow.

**Browsy** appears twice because it is one product with two roles:

- **Browsy entry** — popup, bridge, “open Authy”.
- **Browsy host** — vault, records, groups, Wizy, peer pulls.

Use: **Browsy** (product), **Browsy extension** (installed MV3/Firefox
artifact), **Browsy entry**, **Browsy host**, **Browsy index**. No third meaning.

## Browsy and Nety UI (pending)

Status: pending; design only, no code. Use existing flove tokens, EN/ES copy
pattern, accessibility rules and extension boundaries. No new UI framework.

Browsy surfaces: entry popup, host workspace, Authy ladder, MyFamily editor,
MyNet local, Wizy panel, settings/security. Constraints: EN+ES first, no remote
fonts/CDN/code, no private key or P record in the UI layer, locked/empty/error/
offline states, narrow-screen fit.

Nety surfaces: social feed, public card, moderation, public group card, network
status. S-only; no Local; Nety is a client in Browsy, not a local node; no
moderation UI before the gateway/curator contract.

Gate: do not implement either UI until the local Browsy slice is defined, copy
uses settled vocabulary, screen inventory/states are accepted, and the bridge/
security boundary is signed off.

## Libs and VR research

The flove-libs insights and the abandoned Godot/VR research are owned by
[`plans/frontend/experience.md#libs-insights`](../../../plans/frontend/experience.md#libs-insights)
and [`.md#vr-research`](../../../plans/frontend/experience.md#vr-research).
They are historical evidence, not current build targets.

<a id="ux-flags-evidence"></a>
## Experience flags noted in the docs, with a closing criterion

> Owner: experience. Canonical UX item for `levels-03`; evidence lives in the register.

<a id="ux-1318-minimums"></a>
## Level 3: §13.18 minimums

> Owner: experience. Canonical UX item for `levels-04`; evidence lives in the register.

<a id="exp-quality-03"></a>
## Ana/Bob/Charlie fixtures: expected data and tampered/expired/revoked bundles

> Deliverable: one fixture set owned here. Done when Ana renders the expected
> percentages and Bob (tampered) and Charlie (expired/revoked) fail before merge
> with a message. Decision: which failing case is the negative control.

<a id="exp-quality-05"></a>
## A2 mobile+i18n: structure ready, RTL and externalisation pending

> Owner: experience. Canonical UX item for `quality-05`; evidence lives in the register.

<a id="exp-quality-06"></a>
## Phase A gate: div balance, JS parse and handler resolution

> Owner: experience. Canonical UX item for `quality-06`; evidence lives in the register.
> Procedure: run the gate on the target file and record the date and notes/evidence
> with the stage ledger (app/file, section(s), optimizy level/pass). The section-level
> UX survey remains in `development/index.html` (`#data-ux`, UX01); there is no separate
> per-file pass-log document.

<a id="exp-tours-02"></a>
## REV01: review the tours

> Owner: experience. Canonical UX item for `tours-02`; evidence lives in the register.

<a id="exp-quality-09"></a>
## Response budgets: bridge, key and vouch chain

> Owner: experience. Canonical UX item for `quality-09`; evidence lives in the register.

<a id="exp-quality-10"></a>
## WebCrypto Ed25519 primary with Firefox/Safari fallback

> Owner: experience. Canonical UX item for `quality-10`; evidence lives in the register.

<a id="ux-audit-scope"></a>
## Audit the remaining sections: scope and criterion

> Owner: experience. Canonical UX item for `levels-10`; evidence lives in the register.

<a id="exp-quality-11"></a>
## Implement the web quality gates in Quality

> Owner: experience. Canonical UX item for `quality-11`; evidence lives in the register.

<a id="ux-frontend-stages"></a>
## Implement the frontend degree ladder in Stages

> Owner: experience. Canonical UX item for `levels-11`; evidence lives in the register.

<a id="exp-quality-12"></a>
## Counter catalogue §13.8: when to show them and when to stay quiet

> Owner: experience. Canonical UX item for `quality-12`; evidence lives in the register.

<a id="exp-tours-05"></a>
## Implement all onboarding tours and copy in Tours

> Owner: experience. Canonical UX item for `tours-05`; evidence lives in the register.

<a id="ux-experience-stages"></a>
## Implement User Experience ladder in Stages

> Owner: experience. Canonical UX item for `levels-12`; evidence lives in the register.

<a id="exp-quality-13"></a>
## Execute accessibility report in Quality

> Owner: experience. Canonical UX item for `quality-13`; evidence lives in the register.

<a id="ux-experience-plan"></a>
## Execute the experience-level plan in Stages

> Owner: experience. Canonical UX item for `levels-13`; evidence lives in the register.

<a id="exp-tours-06"></a>
## Execute the advanced-review plan in Tours

> Owner: experience. Canonical UX item for `tours-06`; evidence lives in the register.

<a id="ux-visual-craft-plan"></a>
## Execute the visual-craft plan in Stages

> Owner: experience. Canonical UX item for `levels-14`; evidence lives in the register.

<a id="exp-analytics"></a>
## Analytics gate (§14) — views, comparisons, advice, stats

> Owner: [`summary.md#1317-analytics`](../summary.md#1317-analytics) for the
> contract and [`§13.9.1–§13.9.3`](../summary.md#1391-placement-views) for the
> views. This section owns only the pass/fail checks; it does not restate the
> ladder, schema or privacy rationale.

| # | Check | Pass when | Standard |
|---|---|---|---|
| 0 | Fields and inputs | every selected field and its chosen input appear in the Summary | §13.17 A1 + §13.12 |
| 1 | Local and clearable | total time, per-section time and total clicks visible; reset clears only `flove:<app>:*`; no network | §13.17 A1 |
| 2 | Versioned run | one `v`, stable ids, bounded events | §13.17 A2 |
| 3 | Export round-trips and shares | JSON → import → same run; share to Appy; JPG card for mobile sharing | §13.12 + A2 |
| 4 | Insight is honest | every figure traces to a source; no score | §13.17 A3 |
| 5 | Advice is evidenced through Magic | each advice has a lens (`flaws` · `careMore` · `careLess`), evidence and confidence/min `n`; opened from the app's Magic button | §13.9.3 + A4 |
| 6 | Views are accessible | slots + reading order; DOM order matches; not colour/position alone | §13.9.1 |
| 7 | Comparison is sized | `N`, `D`, 20% / 33%; empty state below min `n` | §13.9.2 |
| 8 | Benchmark is opt-in | consent, k-anonymity, revoke | §13.17 A5 |
| 9 | A11y / i18n | tabs, `aria-live`, bilingual strings, reduced motion | §13.2 + floor |

**Scope.** The export/share check (#3) and the A5 benchmark check (#8) apply to
**core play apps** only. Launchers, demos and non-app pages are excluded from the
export pass; they carry only the shell they can meaningfully export.

## Sources

Source history is owned by `development/plans/`; this page holds the accepted facts.

