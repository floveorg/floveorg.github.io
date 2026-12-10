---
status: draft
section: metaphysics/confluentism
created: 2026-12-08
updated: 2026-12-08
owner: fity
---

# Fity geometry v2 · implementation plan

## 1. Executive summary

The geometry must keep each pair's two measures together, show species as areas, and
scale from one pair to all five. The basic view stays stable; the cube becomes a
cube is a wide five-plane view; rotation browses it. Free mixing is a separate mode.
A row of geometry buttons sits above the figure:

`Line (current) · 90 · Axis · Cube`

`90` is the default. It starts as small multiples and exposes the overlay layout
through a `Over` subchip.

## 2. Locked decisions

| Decision | Value |
|---|---|
| 1st pair | bottom-left |
| 2nd pair | top-right |
| 3rd pair | bottom-left, overlaid on the 1st (only in `Over`) |
| 4th pair | top-right, overlaid on the 2nd (only in `Over`) |
| 5th pair | facet strip in 90; fifth plane in the wide cube |
| Pair selector | multi-select, order defines anchors |
| Cube | **wide cube, five fixed planes**; rotation browsable, not dynamic |
| Line (current) | frozen legacy view, read-only |
| Modes | Line (current), 90 (default), Axis, Cube |
| 90 default | five fields in a column on the right |
| 90 overlay | `Over` one-square overlay |
| Axis subchips | `parallel` (10 axes), `radar` (10 spokes) |
| Area buttons | `Regions` (full square, 30%) and `Diagonal` (triangles, 30%) |
| Global filters | `link` (linked highlighting), `log` (log normalisation) |
| Normalisation | rank by default; `log` optional; raw values in tooltip |
| Area vocabulary | **region ellipse**, data-driven when a range exists |
| Coverage | **field header count + tooltip** |
| Partial values | own symbol (`~`), never counted as full |

## 3. Geometry modes

| Button | Default view | Subchips | Purpose |
|---|---|---|---|
| **Line (current)** | existing line view | — | continuity |
| **90** | small multiples | `Over` | one field per pair; overlays on demand |
| **Axis** | axes | `parallel`, `radar` | compare measures across pairs |
| **Cube** | wide cube, five fixed planes | `link` | all fields in one browsable 3D view |

The old **Line (new)** mode is removed. Only one mode is active at a time; the
selection persists in `localStorage`.

### 90 · small multiples

Default `90` shows one field per active pair in a strip/grid:

```
┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐
│ Spans    │ │ Repro    │ │ Senxual  │ │ Matri    │
│ A vs B   │ │ A vs B   │ │ A vs B   │ │ A vs B   │
└──────────┘ └──────────┘ └──────────┘ └──────────┘
```

Each field keeps its own axes, pair colour and species areas. Positions do not move
when another pair is activated.

### Over · overlays on click

Clicking `Over` switches to the overlay square:

```
┌─────────────────────┬─────────────────────┐
│                     │ 2nd pair + 4th      │
│                     │ top-right overlay   │
├─────────────────────┼─────────────────────┤
│ 1st pair + 3rd      │                     │
│ bottom-left overlay │                     │
└─────────────────────┴─────────────────────┘
```

The overlay is not the default. It appears only while `Over` is active.

### Axis subchips

- **`parallel`** — five vertical axes, one line per species.
- **`radar`** — 90° petals, one petal per pair.

### Global filters

- **`link`** — linked highlighting across modes: hovering or focusing a species in
  one mode highlights it everywhere.
- **`log`** — switches the normalisation from rank to log magnitude. Raw values stay
  in the `<title>` tooltip.
- **`facet`** — shows the fifth pair (Patrilateral) as a strip **above** the figure.

## 4. Cube · wide cube

The cube is **not dynamic** in the sense of adding or removing axes. It is a wide,
browsable cube with five fixed planes:

| Plane | Pair |
|---|---|
| 1 | Spans |
| 2 | Reproductive |
| 3 | Senxual |
| 4 | Matrifocal |
| 5 | Patrilateral |

- Each plane carries the pair's two measures.
- Species are translucent region ellipses with emoji.
- Rotation is browsable with a slider; depth ordering keeps the nearest plane on top.
- Clicking a species links its five planes.
- The **View all** button downloads the whole wide cube as `2400 × 1600` SVG.
- The cube is the complete five-pair view; the 90 view uses small multiples and a
  facet strip for the fifth pair.

## 5. Fifth pair · Patrilateral

Patrilateral is ordinal (`N/A`, `no`, `partial`, `yes`, `variable`). It cannot be a
continuous axis without inventing a scale. Decision: **facet strip above the figure**.
It survives greyscale, does not overload size or colour, and keeps the main figure at
four fields.

In 90, the facet strip is the home of the fifth pair. In the wide cube, Patrilateral
is the fifth plane. It is not duplicated as a ring, size or colour channel.

## 6. Pair selector · multi-select

- five pair buttons;
- several active at once;
- selection order defines corner/anchor order;
- deselecting re-flows the remaining anchors;
- drag to reorder;
- active count visible;
- order persisted in `localStorage` and the URL/portrait.

## 7. Data contract

| Pair | A | B | Channel |
|---|---|---|---|
| Spans | Life midpoint | Fertility midpoint | field |
| Reproductive | Quantity per event | `1 / Regularity` | field |
| Matrifocal | PreNatality | PostNatality | field |
| Senxual | Signaling | Availability | field |
| Patrilateral | ordinal level | ordinal level | facet strip |

### Normalisation

| Method | Use when | Risk |
|---|---|---|
| **Rank** (default) | comparing species inside one figure | hides magnitude |
| **Log magnitude** (`log`) | showing real ratios | units differ across pairs |

Raw values always live in the tooltip. `percentile` is deferred until the species set
grows beyond the current six.

## 8. Interaction and information

- Each mode has a one-line description under the mode row.
- A **More** button expands the brief info text, including `Over`, `parallel`,
  `radar`, `link` and `log`. Clicking again collapses it.
- Linked highlighting is opt-in through `link`.
- Mode, active pairs, pair order, normalisation and species are stored in
  `localStorage` and in URL/portrait state.
- The summary button and panel remain independent of geometry.

## 9. Accessibility and performance

- Each field/plane has an accessible name with pair and measures.
- Species areas include `<title>` with species and both raw values.
- Shape, position and label differentiate pairs, not colour alone.
- Areas are plain SVG circles/ellipses; no filters or blurs.
- Re-render only when mode, active pairs, species, language or theme changes.
- Animated transitions respect `prefers-reduced-motion`.

## 10. Acceptance criteria

1. `90` opens in small multiples, not overlays.
2. `Over` switches 1st+3rd bottom-left and 2nd+4th top-right.
3. `Line (new)` no longer exists.
4. `Axis` exposes `parallel` and `radar` subchips.
5. `Cube` shows five fixed planes and is browsable by rotation; it does not add or
   remove planes dynamically.
6. Patrilateral appears as a facet strip in 90 and as the fifth plane in the wide cube.
7. `link` highlights the same species across modes.
8. `log` switches normalisation; raw values remain in the tooltip.
9. Mode, pairs, order, normalisation and species survive reload.
10. 360 px viewport → no horizontal scroll.
11. No active pairs → empty geometry.
12. The plan page ends with the decision summary and export standards.
13. Areas are “regions”: ellipses with a data-driven axis when a range exists and a
    fixed floor otherwise.
14. Coverage shows a header count and a tooltip with missing species; partial values
    use `~` and are never plotted as zero.
15. Hovering/focusing a species links its regions across fields with ribbons.
16. `link` shows all ribbons faintly; no ribbon connects different species.

## 11. Milestones

| Milestone | Deliverable | Exit criterion |
|---|---|---|
| **M0** | Freeze data contract and mode names | §2 approved |
| **M1** | 90 small multiples + `Over` | criteria 1–2 |
| **M2** | Axis `parallel` + `radar` | criterion 4 |
| **M3** | Wide cube + facet strip | criteria 5–6 |
| **M4** | `link`, `log`, mode info | criteria 7–8 |
| **M5** | URL/portrait persistence, A11y/mobile | criteria 9–11 |

## 12. Ideas · disposition

| # | Idea | Decision |
|---|---|---|
| 1 | Small multiples | **Default for 90**; overlays behind `Over` |
| 2 | Parallel coordinates | Axis subchip `parallel` |
| 3 | Radar/90° petals | Axis subchip `radar` |
| 4 | Linked highlighting | Global `link` filter + info expander |
| 5 | Convex hull per species | Later, only with repeated observations |
| 6 | Uncertainty ellipse | M4, only if data supports it |
| 7 | Facet strip for fifth pair | **Confirmed**: above the figure, sole channel |
| 8 | Animated transitions | Yes, with reduced-motion fallback |
| 9 | Drag order | Yes, persisted |
| 10 | URL/portrait state | Yes, mode + pairs + order + normalisation + species |

## 13. Conflicts · resolutions

| Conflict | Resolution |
|---|---|
| Fixed anchors vs multi-select order | Persist order; animate re-flow; reset order button |
| Overlays vs readability | Overlays only in `Over`; default is small multiples |
| Wide cube vs legibility | Five fixed planes, rotation and depth ordering; click one species to link planes |
| Fifth pair vs visual channels | Facet strip above; no ring/colour duplicate |
| Rank vs magnitude | Rank default; `log` filter; raw tooltip always |
| Five modes vs cognitive load | Only four modes; `90` default; remember last mode |
| Convex hull vs six species | Hull only when repeated observations exist |
| Areas vs label collisions | Region ellipses, outline + free-spot labels |
| Ribbons vs spaghetti | Hover-only by default; `link` makes all faint |
| Ribbons vs false trajectories | No arrows; identity link only |
| Mobile 360 px vs four quadrants | Stack fields vertically below 600 px |
| Multi-select vs pair integrity | Free mixing stays in Axis only |

## 14. Summary of decisions

| Area | Decision |
|---|---|
| Modes | **Axis (default), 90, Cube**; Line (current) removed |
| Submodes | Axis: Text/Ordinals/Radar; 90: **Over**/Text/Line/Regions/Diagonal/Flip; Cube: Text/Line/Regions/Diagonal/Inside |
| Add link | Removed; no Inside link builder or yaw/pitch sliders |
| Text | Shows pair values; clicking a highlighted icon opens its detail box |
| Floor | No grass; “Fity” / “FLOVE” centred on the floor |
| Inside camera | Out/In control; human avatar mimics the pointer |
| Default | 90 with small multiples |
| 90 overlay | `Over` subchip |
| Axis | `parallel`, `radar` subchips |
| Cube | wide cube, five fixed planes |
| Fifth pair | facet strip in 90; fifth plane in the wide cube |
| Area | region ellipse; data-driven when a range exists |
| Connections | hover ribbons + shared outline; `link` shows all faint |
| Coverage | field header count + tooltip; `~` for partial |
| Pair selector | multi-select, drag order, persisted |
| Normalisation | rank default, `log` filter, raw tooltip |
| Linked highlighting | `link` filter |
| Persistence | URL/portrait + localStorage |
| Info text | one-line per mode + `More` expander |

## 15. Export standards

Geometry state is part of the portrait only when it is stable:

```json
{
  "schema": "flove-portrait/1",
  "geometry": {
    "mode": "90",
    "submode": "Over",
    "pairs": ["spans", "repro", "senx", "matri"],
    "order": ["spans", "repro", "senx", "matri"],
    "normalisation": "rank",
    "linked": true,
    "species": "human"
  }
}
```

Rules:

- `schema` stays `flove-portrait/1` until a breaking change.
- `mode` is one of `line`, `90`, `axis`, `cube`.
- `submode` is optional: `Over`, `parallel`, `radar`.
- `pairs` and `order` contain pair ids, never parameter ids.
- `normalisation` is `rank` or `log`.
- Free mixes are not exported until M4.
- The summary table keeps the same `flove-fields/1` envelope and `items[]` shape.
- Export must include raw values, not only ranks.

## 16. Locked · area vocabulary

**Decision: region ellipse, added now.**

An area is a **region**, not a confidence interval and not a weight. Its size may grow
only from a declared range; otherwise it uses a fixed floor.

### Ellipse geometry

For each measure:

- `rank01` across the six species, as today.
- If the measure has a real range `[a, b]`, half-width in rank space is
  `u = |rank(b) − rank(a)| / 2`.
- If it has no range, `u = u0` (fixed floor, 0.05 of the field).
- Field ellipse:
  `rx = clamp(fieldW * (0.06 + 0.35 * uA), 0.06 * fieldW, 0.18 * fieldW)`
  `ry = clamp(fieldH * (0.06 + 0.35 * uB), 0.06 * fieldH, 0.18 * fieldH)`

Current data:

| Measure | Range available? | Result |
|---|---|---|
| Life | yes (`a`–`b`) | data-driven ellipse |
| Fertility | yes (`a`–`b`) | data-driven ellipse |
| Quantity | per-event only | floor ellipse |
| Regularity | single value | floor ellipse |
| Pre/PostNatality | single value | floor ellipse |
| Signaling/Availability | single value | floor ellipse |

### Visual rules

- Fill: species colour at 0.14; outline: species colour at 1 px.
- Selected species: outline 2 px, same radius; never enlarge.
- Overlap: no filters, no blend modes; outlines preserve identity.
- Missing: no ellipse, never at zero.
- Tooltip/`<title>`: species + both raw values + whether the ellipse is data-driven or
  floor.
- Label the layer **“region”**, not “uncertainty”.

### Resolved conflicts

| Conflict | Resolution |
|---|---|
| Size implies data | Only grows from a declared range; legend says so |
| Selection emphasis | Outline, not radius |
| Overlap colours | Outline + capped opacity |
| Colour blindness | Outline/shape distinction |
| Text equivalent | `<title>` per region |

Deferred: true uncertainty intervals when variance data exists. Convex hull waits for
repeated observations.

## 17. Locked · connected regions

Each species has one region per active pair. **Connected regions** are links between
the same species across fields. They are identity links, not trajectories and not
distances.

### Recommended model · hover ribbon + shared outline

- Default: no ribbons. The same species is identified by its emoji, colour and
  outline across fields.
- Hover/focus one species: draw thin ribbons from its region in one field to its
  region in every other field.
- `link` filter on: draw all species ribbons at 0.08 opacity; hover raises one to
  0.35.
- Ribbons are cubic Béziers between region edges, never arrows.
- No ribbon touches a different species.

### Mode behaviour

| Mode | Connection |
|---|---|
| **90 small multiples** | Bézier from the right edge of field *i* to the left edge of field *i+1* |
| **Over overlays** | Bézier between quadrant anchors, routed around labels |
| **Axis · parallel** | The parallel-coordinate lines are the connection |
| **Axis · radar** | Petal edges connect at the pair boundary |
| **Cube** | Depth-sorted ribbons between plane projections |
| **Facet strip** | One connector from the main region to its facet position |

### Conflict controls

| Conflict | Control |
|---|---|
| Spaghetti with 6 species × 4 fields | Ribbons only for the hovered/focused species by default |
| False trajectory | No arrows; ribbon is a link, not a path |
| Occlusion | Draw ribbons behind regions; labels above |
| Mobile | Ribbons only on tap/focus; optional hide below 600 px |
| Colour-only identity | Ribbon carries the species outline style and emoji at midpoint |
| Performance | Max 5 fields; redraw only on hover change |
| Accessibility | Ribbons are `aria-hidden`; the species list carries the data |

## 18. Locked · coverage

**Decision: option A + E — field header count plus tooltip.**

Each pair field header shows `4/6` plus a `~` marker when partial values exist, for
example `4/6 · 1~`. The tooltip lists the missing species and distinguishes `N/A`
from `missing`. No ghost areas, no dot matrix, no species-row badge.

Resolved conflicts:

- `partial` is not missing → shown as `~`, counted separately.
- `N/A` vs `missing` → distinguished in the tooltip.
- Count hides identity → tooltip lists names.
- Duplication with scales → the count is geometry-only; it does not repeat the table.
- Mobile → the count survives; no matrix.
- Missing as zero → never plotted; zones are omitted, not placed at zero.
- Keyboard/touch → tooltip content is reachable on focus, not hover only.

Deferred: **B (species × pair matrix)** only if users need per-pair comparison.
**C (ghost area)** is rejected because it invents a position. **D (species badge)**
is too coarse.

## 19. Implementation delta · 2026-12-08

The current implementation in `docs/biology/fity/fity-advanced.html` supersedes the earlier
layout details where they differ:

| Area | Implemented behaviour |
|---|---|
| Default mode | **Cube** |
| 90 | Five fields in one **horizontal row** |
| Over | One 90° square with chosen pairs overlaid; line thickness 1→5 by pair order |
| **Flip 2↔4** | Inverts pairs 2 and 4 into the inverse region |
| Regions | Fills the square from the highlighted species coordinate **towards the axis origin**, at 30% |
| Diagonal | Fills the origin-to-coordinate triangle along the same direction as Regions, at 30% |
| Cube | **Only a cube**: five full 2D faces (top + four sides), one pair per face; no layer list |
| Cube mechanics | Species multi-select, Regions/Diagonal on faces, rotation |
| Inside | Button opens a camera at the cube centre; yaw/pitch/drag/wheel; Three.js when available, SVG panorama fallback |
| Inside engine | Three.js + GLTFExporter; scene shared with the SVG/JSON view |
| GLB export | Real `.glb` export of the five-face inside scene |
| Camera | Drag to look, wheel to zoom, sliders kept in sync |
| Inside floor | Textured grass plane + instanced blades; no house |
| Inside links | Curved tubes, pair-order thickness, animated pulses, hover species isolation |
| User links | Add-link mode, two nodes or keyboard selects, undo, right-click removal |
| Link labels | Midpoint billboard on hover |
| Export | User links included in scene JSON and GLB |
| Text toggle | Shows pair values below the species regions |
| Inside camera | Out/In button leaves or re-enters the cube |
| Floor | Lower grass plane with blades; human avatar at its centre |
| Avatar | Body, head and hands rotate with the pointer |
| Line persistence | `fity:line` stored in localStorage; deselection survives reload |
| Default state | 90 · Human · first pair (Life + Fertility) · Line on |
| Line button | Shows only the exposed/selected links when checked; unchecked = no links |
| Inside mode | Radio-style: hides pair/legend/submodes and stage, restores them on exit |
| Inside scene | Floor grid, hands from the centre, emoji species nodes |
| Axis | No Parallel button: **10 axes and one line through all of them** |
| Axis Ordinals | Solid line through odd parameters, dashed line through even parameters; no side table |
| Radar | Ten spokes, one polygon per species |
| Species | Multi-select; every selected species gets its links |
| Line | Removed; Basic/Medium/Advanced live under `docs/biology/fity/` |
| Parameters | Always visible; no Filter, Unite or Resume buttons |
| Motion | Fade transition with reduced-motion fallback |
| Export | Wide-cube SVG plus scene JSON for AR/Blender pipelines |

## 20. Out of scope

- Changes to parameter definitions or values.
- Changes to scales, summary table structure or export schema version.
- New species or parameters.
- Publishing a new app route.

## 21. References

- `PARAMETERS_BANK.md` — parameter definitions and values.
- `docs/biology/fity/fity-medium.html` — current implementation.
- `docs/biology/fity/fity-advanced.html` — geometry v2 implementation: 90 small multiples, Over, Axis parallel/radar, wide cube and full-resolution SVG download.
- `README.md` — debate index.


| Modes | **Axis (default), 90, Cube**; Line (current) removed |
| Submodes | Axis: Text/Ordinals/Radar; 90: **Over**/Text/Line/Regions/Diagonal/Flip; Cube: Text/Line/Regions/Diagonal/Inside |
| Add link | Removed |
| Text | Toggle before Line; values under each species region |
| Inside camera | Out/In control; floor lower with grass and human avatar |
