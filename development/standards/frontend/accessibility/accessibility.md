<!-- CONTEXT:BEGIN
schema: flove-page/1
id: frontend/accessibility
path: development/standards/frontend/accessibility/accessibility.md
trunk: frontend
topic: accessibility
kind: topic
status: stable
html_place: ["#apps"]
owns: ["a11y baseline", "axe report"]
updated: 2026-11-21
read_next: ["#accessibility-audit","#contrast-audit","#extraction-consent","#frontend-catalogue-in-accessibility","#accessibility-report"]
CONTEXT:END -->

# Accessibility

```text
frontend/
├─ frontend.md                         §13 catalogue · §13.12 export owner
├─ accessibility/accessibility.md      a11y pass owner  ★ YOU
├─ experience/experience.md            §14 gates
├─ apps/apps.md                        app tree / shell / tiers
├─ summary.md                         §13.9 summary panel owner
├─ counters.md                   ✗     → frontend.md#138-counters
├─ publish.md                    ✗     → frontend.md#flove-publish-to-appy-1315
├─ routing-colours-db.md         ✗     → frontend.md#routing-colours-optimisation-and-future-databases
├─ export.md                     ✗     → frontend.md#1312-model
└─ optimizy-pass.md              ✗     removed, no home
See also: ↑ ../../../../README.md · ↓ data/content/json.md · → data/ai/skills/optimizy/SKILL.md
```


## Accessibility audit

Generated axe-core + keyboard audit for the flove apps. Regenerate with
the axe checker (`python3 tools/dev/checks/validaty-browser.py --axe`); the report path is owned by `development/plans/`.
Chrome headless + axe 4.10.2; the static gate remains `tools/dev/checks/validaty-static.py`.

Last generated result: **0 violation nodes across 0 rules** (49 apps).

## Contrast audit

> Owner: accessibility. Token pairs from `Frontend/frontend.md` and the inlined
> `flove.css`; measure light and dark.

Every token pair (ink/bg, ink-2/panel, line/bg, signal/panel, accent/ink) has a
measured contrast ratio. The release-blocking threshold is recorded here; a
failing pair blocks a release until fixed or explicitly excepted.

## Extraction consent

> Owner: accessibility/experience; spec: Browsy bridge consent (Q005).

Extraction shows a persistent indicator while pulling, a one-action **Stop**, and
a per-site allowlist. The allowlist persistence decision is recorded here; no
silent pull is allowed.

## Frontend catalogue in accessibility

> Source: [Frontend/frontend.md#accessibility-pass-2026-11-15](../frontend.md#accessibility-pass-2026-11-15).

The §13 and §14 accessibility rows are applied to the catalogue. Every row has an
owner; exceptions are recorded in the Tracker page, not silently skipped.

## Accessibility report

> Source history is owned by the child plan in `development/plans/`.

The report lists axe and keyboard results for every in-scope page. Regenerate with
`python3 tools/dev/checks/validaty-browser.py --axe`; the static gate is `tools/dev/checks/validaty-static.py`.

## Sources

Source history is owned by `development/plans/`; this page holds the accepted facts.

