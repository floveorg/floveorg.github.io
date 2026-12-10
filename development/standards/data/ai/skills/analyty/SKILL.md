---
name: analyty
description: >-
  Audit one page's Summary views and analytics against §13.17 A1–A5 and the
  per-page gate, read-only. Use for /analyty <file|page> or /analyty1–/analyty5.
category: sys
checker_of:
  - https://flove.org/development/standards/frontend/summary.md#1317-analytics
  - https://flove.org/development/standards/frontend/experience/experience.md#exp-analytics

---

# analyty

```text
data/ai/skills/
├─ README.md · CONFIG.md · skills.md
├─ analyty/SKILL.md                    analytics auditor  ★ YOU
├─ jsony/SKILL.md · jsony/export-surface.md
├─ optimizy/SKILL.md · validaty/SKILL.md
See also: ↑ summary.md#1317-analytics · → frontend.md#1312-model · → contract.md#the-floor
```

Read one page's Summary and analytics, compare them with the owner standard, and
report the gaps. This is a **read-only audit**: it edits no page and adds no rule.
The standard owns the contract; this skill owns the pass order.

`/analyty1–/analyty5` run the matching levels; `/analyty` with no number runs
level 1. Run it once per app page. Polish after the report is `optimizy`;
the contract check is `validaty`; the envelope audit is `jsony`.

## Category

`sys` maintenance/checker, scoped to one page's Summary and run history. Follow
[Category guidance → sys](https://flove.org/development/standards/data/ai/skills/maintenance.md#sys-maintenance-and-checkers):
run only the level asked for, keep every claim traceable, and route a structural
fix to `optimizy`, `jsony` or `validaty` instead of doing it here.

## Inputs

- The page or file, and its app id.
- Its `flove-fields` manifest and its `routing.json` row.
- Every selected field and its chosen input, as the Summary should show them.
- Its Summary section (`window.floveSummary`) and portrait bridge
  (`window.flovePortrait`), if present.
- Its local keys, read by name; never print a stored value.

If the page has no Summary, stop and report `no summary`; the analytics contract
does not apply to a page outside §13.12.6.

## Levels

Run only the level asked for. Each level reports `PASS`, `GAP` or `N/A`, with the
evidence that decided it. A level below the one asked for is checked first and
reported as a prerequisite, not re-scored.

**L0 Fields** is the prerequisite: the Summary shows every selected field and the
input chosen for it, not a sample. It is reported before L1 and never re-scored.

### 1 · Measure

- Total elapsed time, per-section time and total clicks are visible in the ⏱
  chip and the Summary; the first expansion shows the reassurance line.
- Data lives under `flove:<app>:*`; reset removes only the app's keys, never
  `localStorage.clear()` and never the language preference.
- No request, cookie, fingerprint or account; works offline.
- The timer is a fact, never a score, and never gates content.
- Reduced motion does not stop the count.

### 2 · Structure

- One versioned run, one `v`, a stable `id`, `lang` and `modelVersion`.
- Events are typed and bounded; a retention cap exists and is stated.
- Ids are stable, never display words; a language switch does not break history.
- Plain data: integer ms or ISO, deterministic order, no functions or `undefined`.
- No PII and no free text unless the app declares it.

### 3 · Explain

- A per-stage breakdown, not only a total.
- One insight, and every figure traces to a source event or a stated formula.
- Fact, insight and advice are separate in data and in copy.
- An empty or insufficient-data state is shown; it never invents a number.
- Copy is bilingual and describes behaviour, never the person.

### 4 · Advise and compare

- A comparison names `N` (reference items) and `D` (`N` or `N - 1`), then applies
  the fixed 20 % / 33 % bands; below the app's minimum `n`, show the empty state.
- A placement uses slots and a declared reading order; DOM order matches; meaning
  is never carried by position or colour alone.
- Advice is three lenses — `flaws`, `careMore`, `careLess` — over one surface,
  each an array of `{id, evidence, effect, confidence}`; advice is derived on
  read and stores no seen/accepted/dismissed state.
- The advice surface is opened through the app's **Magic button**, not a
  permanent panel or a score.
- Five-item lists use the Square order `TL → TR → BL → BR → C`; shorter lists
  keep the same corner order. Line is the fallback for 1–2 items.
- No preferred or expected zone is imposed by the standard; an app that uses one
  declares its formula in its own plan.

### 5 · Benchmark and round-trip

- The `analytics` block rides in the one `flove-portrait/1` file, not a second
  download; an app with no history omits the key.
- Export → import returns the same runs; a failed import leaves history untouched;
  an unknown future `v` is rejected with a clear message.
- The same rows share to Appy and as a JPG card for mobile sharing; the JPG is
  the readable card, the JSON stays the source.
- A5 percentiles, cohorts or cross-player aggregates exist only with explicit
  consent, k-anonymity, a stated purpose and a revoke path. Without them, A5 is
  `N/A`, not a gap.
- The app states what is measured, why, how long it is kept, how to clear it, how
  to export it and whether anything leaves the device.

## Report

```text
analyty <app> · level <N>
L0 Fields       PASS | GAP | N/A   evidence
L1 Measure      PASS | GAP | N/A   evidence
L2 Structure    …
L3 Explain      …
L4 Advise       …
L5 Benchmark    …
GAP  <level> · <what> · <owner section> · <consequence>
```

Order gaps by level, then by owner section. Name the owner, never restate the
rule: §13.9.1 views, §13.9.2 comparisons, §13.9.3 advice, §13.17 analytics,
§13.12 export, `#exp-analytics` gate. A gap is a fact; the fix belongs to a
later edit.

## Rules

- **Read-only.** Report the gap; do not edit the page or the standard.
- **One owner.** If the standard is ambiguous, report the ambiguity against its
  owner; do not invent a local rule.
- **Honest coverage.** A partial pass stated plainly beats a green claim.
- **No stored state.** Do not propose seen/accepted/dismissed advice, a score or
  a verdict on the person.
- **No browser.** Verify by reading the file and its data; the owner opens it.
- **No secrets.** Read keys by name; never print a value.

## Sources

- [§13.17 Analytics](https://flove.org/development/standards/frontend/summary.md#1317-analytics)
- [§13.9.1 Views](https://flove.org/development/standards/frontend/summary.md#1391-placement-views) · [§13.9.2 Comparisons](https://flove.org/development/standards/frontend/summary.md#1392-comparisons) · [§13.9.3 Advice](https://flove.org/development/standards/frontend/summary.md#1393-advice)
- [§13.12 Export](https://flove.org/development/standards/frontend/frontend.md#1312-model) · [analytics block](https://flove.org/development/standards/frontend/frontend.md#1312-analytics)
- [Per-page gate](https://flove.org/development/standards/frontend/experience/experience.md#exp-analytics)
- [App example](https://flove.org/apps/metaphysics/cathy-analytics.md)
