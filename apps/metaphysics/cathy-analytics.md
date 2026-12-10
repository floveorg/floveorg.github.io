# Cathy — analytics plan and extensions

Status: living plan · owner page: [cathy.html](https://flove.org/apps/metaphysics/cathy.html) · launcher: [metas](https://flove.org/apps/metaphysics/)

> **This is an app plan, not a standard.** The generic analytics contract is owned at
> [`summary.md#1317-analytics`](https://flove.org/development/standards/frontend/summary.md#1317-analytics),
> with views, comparisons and advice at §13.9.1–§13.9.3. The per-page gate is at
> [`experience.md#exp-analytics`](https://flove.org/development/standards/frontend/experience/experience.md#exp-analytics).
> See §8. The build order is Summary → export → skills.

This document fixes the vocabulary and the roadmap for Cathy's analytics: what is measured
today, what each advice means, and which deeper analyses are worth building next.

## 1. What is measured today

Runtime-only (`STATS`, never persisted yet):

| Stage | Signals |
|---|---|
| 1 · Choosing commandments or sins | start/end, clicks per option, chosen group |
| 2 · First linear order | start/end, every up/down/drag event with timestamp, per-chip counters |
| 3 · Second linear order | same |
| 4 · Square (placement) | start/end, per-chip word/zone/via/timestamp |
| 5 · Geometrical order | start (landing) / end (section See more) |
| 6 · Advice | start/end |
| 7 · Stats | start/end |

Runtime names today are `place` and `results`; the target names are `square` and
`stats`, plus a new `advice` stage. The rename lands with the schema, not before.

Derived today:

- **Time stats** table: duration per stage, moves per order stage, placements, click/drag split.
- **Time advice** lenses: *Flaws* (`flaws`; optional softer display *Quick moves*),
  *Care more* (`careMore`, shortest stages), *Care less* (`careLess`, longest
  stages), each with a See more for the rest.
- **Order advice**: gap between the player's linear order and the Flove order, paired
  lowered/raised values with degree bands normalized to 20% / 33% of the 12-item
  reference (2 / 4 / 5–12; §8.3), five advices in a square + softer ones, register
  flip per advice.

## 2. Clarified extension list

### Tier A — live or one session, data already captured

1. **Guided walkthrough** (old hint level 4) — highlight one arrow family at a time and
   explain the rows it touches.
2. **Interpretation** (old hint level 5) — Flove/Vatican alignment, biggest
   divergences, one shareable summary line.
3. **Pace profile** — time to first action, idle gaps, hesitation before Done, moves per
   second per stage, stage percentiles against the player's own runs.
4. **Click vs drag profile** — click-only placements, corrections after a wrong group,
   deliberate vs accidental geometry.
5. **Order dynamics** — reversals per chip, net displacement, rank stability, first/last
   moved chip, moves per chip.
6. **Comparison analytics** — per-row Flove↔Vatican alignment, most-inverted
   commandments/sins, register consistency (formal vs informal).

### Tier B — needs new event tracking (in-session)

7. **Dwell time per chip** — hover/focus time before a move or a placement.
8. **Undo / redo and deletions** — count and timing of reversals; "regret index".
9. **Scroll and panel usage** — did the player open the Stats panel, tabs, tour?
10. **Language and register switches** — when and how often the vocabulary changed.
11. **Help/legend usage** — did reading the explanation precede better pacing?

### Tier C — needs persistence

12. **Session history** — store runs locally, show improvement, consistency and streaks;
    compare two runs side by side.
13. **Trend per value** — how a chip's rank drifts across runs.
14. **Personal baselines** — "you are 20% faster than usual on placement".

### Tier D — cross-app / aggregate (needs network or shared data)

15. **Percentiles vs other players** — same stage, same register.
16. **Cohort archetypes** — rushed / deliberated / balanced profiles.
17. **Cross-app links** — send the offending chips to the values-order tool with a
    highlighted diff; show related metas apps.

## 3. Advice semantics (keep consistent)

- **Flaws** (optional softer display *Quick moves*): behaviours that are not minimal-effort
  correct, e.g. clicking instead of dragging in the placement square, pressing Done
  without any drag in a list, choosing in under 3 s, finishing a list in under 6 s.
  These are behaviours, not flaws in the person; the 3 s / 6 s cuts are a v1
  heuristic, replaced by the player's own baseline once `n` is sufficient (§8.3).
- **Care more**: the stages that received the least time; intro copy warns that a quick
  decision can be clarity or carelessness.
- **Care less**: the stages that received the most time; intro copy warns about
  over-caring or time spent elsewhere.
- **Order advice**: `Más «X», menos «Y»` with degree bands; `X` is the value the player
  lowered, `Y` the one the player raised. The most valued pair sits in the square centre.

## 4. Data model to add (proposal)

```js
// runtime
STATS = {
  pick:   { start, end, clicks:{cmd,sin}, choice },
  order1: { start, end, events:[{word,kind,t}], words:{word:{up,down,drag}} },
  order2: { … },
  square: { start, end, items:[{word,zone,via,t}] },
  geo:    { start, end },
  advice: { start, end },
  stats:  { start, end }
}

// persisted projection of STATS
RUN = {
  v: 1, app:'cathy', id, startedAt, finishedAt, lang, modelVersion,
  informal:{cmd,sin},
  order:{cmd:[id],sin:[id]},
  placements:{zone:id},
  words:{id:displayWord},          // display lookup, never the key
  stages:[{ id, start, end, events:[{kind,target,from,to,via,t}] }],
  derived:{ totalMs, perStageMs }
}
```

`STATS` may keep display words at runtime; `RUN` persists stable word ids and `v`,
per [`summary.md#1317-analytics`](https://flove.org/development/standards/frontend/summary.md#1317-analytics).

Persistence key: `flove:cathy:runs:v1` (array, capped, with a migration path).

## 5. UI plan

1. Panel opens with **Order advice** (square) directly under the final table.
2. Centred **See more** at its bottom reveals **Time stats**.
3. Time stats holds the stage table and **Consejos (por tiempo)** with tabs:
   *Flaws · Care more · Care less* (keys `flaws` · `careMore` · `careLess`); each
   tab has a See more for the tail.
4. Centred **See more** at the bottom reveals related apps with the **metas launcher**
   highlighted.
5. Leaving through a related link while the session is unsaved opens the save-advice
   modal (placeholder until save/export exists).

## 6. Next steps

1. Add the runs comparison view (Tier C); `RUN` is now persisted.
2. Add per-chip dwell tracking (Tier B) and feed it into *Care more / Care less*.
3. Implement the guided walkthrough and the evidence-linked interpretation (Tier A, 1–2).
4. Extend the export with CSV if needed; the JSON + HTML card is live.
5. Keep copy bilingual; every new string needs `.en`/`.es` spans.

## 7. Open questions

- Should the analytics be visible before the final table exists?
- Do we keep advice descriptive (evidence + effect) and never a score?
- Keep the capped array in `flove:cathy:runs:v1`, or move to one key per run?
- Does the save modal block navigation or only warn once per session?

## 8. Standards, gate and ownership

This plan is app-specific. The generic rules have one owner each; Cathy maps onto them
and keeps no second copy. The Summary, views, gate, export block and runner have
landed.

| Fact | Owner | Answers |
|---|---|---|
| Analytics standard | [`summary.md#1317-analytics`](https://flove.org/development/standards/frontend/summary.md#1317-analytics) | definitions, A1–A5 depth, schema, privacy, advice contract |
| Summary views | [`#1391`](https://flove.org/development/standards/frontend/summary.md#1391-placement-views) · [`#1392`](https://flove.org/development/standards/frontend/summary.md#1392-comparisons) · [`#1393`](https://flove.org/development/standards/frontend/summary.md#1393-advice) | views, comparisons, advice |
| Per-page gate | [`experience.md#exp-analytics`](https://flove.org/development/standards/frontend/experience/experience.md#exp-analytics) | pass/fail checks only; links to the standard |
| Runner | [`analyty`](https://flove.org/development/standards/data/ai/skills/analyty/SKILL.md) | read-only `/analyty1–5` audit; reports gaps, edits nothing |
| Export contract | [§13.12](https://flove.org/development/standards/frontend/frontend.md#1312-export-share-contract-summary-model-portrait-json) | `flove-portrait/1` round-trip + `analytics` block |
| Policy | [VARIOUS_Q43](https://flove.org/development/tasks/pendings.md) | no third-party analytics; local-only default |

**Non-duplication rule.** The standard owns the generic contract; the gate owns
only the checkable condition and links to the exact standard anchor; this plan
owns the Cathy mapping and links to both. No section restates another.

### 8.1 What stays here, what moves

| Element | Stays in this plan | Moves to the standard |
|---|---|---|
| Order gap | Flove order, gap formula, normalized bands 20% / 33% (§8.3), the advice square | run order array, compare-to-baseline pattern, advice evidence + confidence |
| Placement zones | zone names, group mapping if adopted, Cathy advice copy | placement event fields (`target`, `zone`, `via`, `t`), click/drag/correction classes |
| Advice square | five slots, centre rule, register flip, copy | advice object shape, evidence, confidence, a11y rule (not position/colour alone) |
| Cathy signals | `pick` / `order1` / `order2` / `square` / `geo` / `advice` / `stats`, domain meaning | stage envelope, event kinds, key namespace, `modelVersion` |

### 8.2 Cathy mapping to A1–A5

| Depth | Cathy feature | Today | Target |
|---|---|---|---|
| A1 · Measure | `STATS` stages and the time table | partial | add total ⏱ pill and reset scope |
| A2 · Structure | `RUN`, runs comparison | Tier C | schema v1, bounded events, local history |
| A3 · Explain | time advice, order gap | partial | own baseline, minimum n, empty state |
| A4 · Advise | order advice square, walkthrough | Tier A | evidence + confidence |
| A5 · Benchmark | percentiles, cohorts | Tier D | consent-gated or drop |

### 8.3 Normalized degree bands — 20% / 33%

Absolute bands do not travel: Cathy compares 1–12, another app may compare 1–3 or
1–4. Normalize to the reference-set size `N` (the "default contents" being
compared to) and state the denominator `D`:

- `D = N` when the band counts items;
- `D = N - 1` when the band measures rank distance.

- band 1 (**a bit**): up to `clamp(round(0.20 × D), 1, D)`
- band 2 (**more**): up to `clamp(max(band1 + 1, round(0.33 × D)), band1, D)`
- band 3 (**much more**): above band 2

`round` is half-up. The clamp keeps short lists honest: below `N = 3`, skip the
bands and show the raw difference; no band can exceed the denominator.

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

The cut points are fixed at **20%** and **33%**; only `D` changes with the app.
The same two cut points apply to the player's own runs, with `n` shown and the
empty state below the app's minimum `n`. For rank distance, set `D = N - 1` and
recompute; a 3-item list has bands 1–2 only.

### 8.4 Summary views and placements

The Summary owns the output views; the app supplies the items and their order.
Six slots: three defined and three reserved.

| View | List sizes | Geometry | Reading order | Status |
|---|---|---|---|---|
| **Line** | 1–N | one row or column of steps | left→right, top→bottom | required |
| **Square** | 1–5 | 2×2 for 1–4; 3×3 for 5 | TL → TR → BL → BR → C | required for 1–5; Cathy complies |
| **Line of 1–5 steps** | 5 | five-step rail | 1 → 5 | alternative for 1–5 |
| **View 4** | open | open | declared by the view | reserved |
| **View 5** | open | open | declared by the view | reserved |
| **View 6** | open | open | declared by the view | reserved |

Views 4–6 are reserved for other geometries and list sizes; a new view declares
its own items, slots and reading order, and does not redefine Line or Square.

**Square order.** Fill the corners in the same order for every size:
TL → TR → BL → BR. A 1–4 list uses the 2×2 square; 5 uses the 3×3 square and
adds the centre last (C). The centre is the "most valued" slot, not the third
slot. For 1–2 items, Line is the recommended view; Square stays defined so a
list never changes view family as it grows.

| Items | Slots, in order |
|---|---|
| 1 | TL |
| 2 | TL, TR |
| 3 | TL, TR, BL |
| 4 | TL, TR, BL, BR |
| 5 | TL, TR, BL, BR, C |

**Placement event.** `{ target, zone, via, t }` plus the classes `click-only`,
`drag`, `correction`. The standard does **not** define a preferred or expected
zone: an app that uses one declares it, with its formula, in its own plan.
Cathy's "preferred zone" was an undefined intention, not a rule.

**Sub-sections of §13.9 Summary.**
- `13.9.1 · Placement views` — line, square, line of 1–5 steps, three open slots.
- `13.9.2 · Comparisons` — reference set `N`, denominator `D`, 20% / 33% bands.
- `13.9.3 · Advice` — the object `{id, evidence, effect, confidence}` and layout.
- `13.17 · Analytics` — what is measured, the A1–A5 depth, persistence, export.

### 8.5 Export readiness — design for the exporter now

The Summary standard lands first, then §13.12 export, then the skills. To avoid
rework, the analytics model must already be exportable:

| Rule | Why |
|---|---|
| one `v` and one run `id` | import can migrate and de-duplicate |
| stable ids, never display words | a language switch or rename does not break a run |
| raw events plus a derived projection | the export can be recomputed and audited |
| ISO dates or integer ms, deterministic order | two exports of one run are identical |
| no functions, DOM nodes, or `undefined` | JSON round-trip is lossless |
| `lang` and `modelVersion` on the run | comparisons know what they compare |
| bounded arrays and a retention cap | the log cannot bloat the portrait |
| only facts and derived metrics are exported | advice is derived on read, not stored |
| one `flove-portrait/1` envelope with an `analytics` block | §13.12 owns the envelope; the app adds a block |
| JSON + HTML card from the same rows | Save HTML is a default item, not an extra format |

The block, not a second file. Its shape is owned by
[`summary.md#1317-analytics`](https://flove.org/development/standards/frontend/summary.md#1317-analytics)
and its place in the envelope by
[`frontend.md#1312-model`](https://flove.org/development/standards/frontend/frontend.md#1312-model);
Cathy only supplies `app: "cathy"` and its capped `runs`.

### 8.6 Build sequence

1. **Summary standard** — §13.9.1 views, §13.9.2 comparisons, §13.9.3 advice,
   §13.17 analytics. **Landed** in `summary.md`.
2. **Export standard** — §13.12 envelope + `analytics` block, round-trip.
   **Landed** in `frontend.md#1312-model` and `#1312-analytics`.
3. **Skills** — `analyty1–5`, after both owner sections are stable. **Landed**
   and registered in the skills README, `skills.md`, `maintenance.md` and Work ·
   AI → Skills.
