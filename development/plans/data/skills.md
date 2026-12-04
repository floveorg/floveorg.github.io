---
status: stable
section: ai/skills
created: 2026-11-21
also: []
---

# ai/skills plan

> **Child plan.** The stable page owns the facts; this file records the dated
> source history and open plan decisions. Updated 2026-11-25.

## Protocol — skill registry (2026-11-25)

The AI skill lane reads the same register as Work; it does not keep a second
vocabulary.

- `category` and `checker_of` in `SKILL.md` frontmatter are taxonomy keys and
  cannot be overridden by a personal override. `skilly.py` validates them and
  `flove-common/1` publishes them to Work · AI → Skills.
- `checker_of` points at one canonical standard URL. Local-first URL resolution
  has a single source: [`development/AGENTS.md#local-first-url-resolution`](https://flove.org/development/AGENTS.md#local-first-url-resolution);
  `tasky` and the other skills only refer to it.
- Names in code and docs are English (`stage`, `section`, `path`,
  `milestone_id`); Spanish is UI copy in `<span class="es">` only. A skill
  restates a standing rule only when it deviates from
  [`skills.md#skill-skills-01`](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01).

## flovy — 2026-11-25

`questy-flove` is deleted, not kept beside `flovy`; there is no `questy-flove-0..5`
migration path. The promoted record is `development/plans/data/flovy.md`.

- Intake asks placement first (`Type something here `, then added external or
  local paths), then Influence 1–5. Depth and `depthLevel` are gone; pressing
  enter on both defaults to project-attached, Influence 3. The pure-session reply
  is "I just and a pure flove session" and is Influence 5.
- Influence mixes 20/40/60/80/100% flove into the batch, with effort ×1–×5
  including relatedness; labels: `20 theoretical (from whole/)`, `40 (Apps)`,
  `60 (Profiling)`, `80 (Mates)`, `100 (...)`. `100 (...)` is a label for full
  effort in all declared scopes, not an extra pass. Old labels and web displays
  stay; the mismatch with 1–5 is accepted.
- All fixed sources are read at every level: `whole/`, `docs/`,
  `development/standards/`, `tools/apps/routing.json` and the routed app pages,
  local-first with `https://flove.org/...` pointers; `apps/` is never scanned
  wholesale. Added paths are read directly and recorded as given. Relevance
  matches the project's knowledge field to the same or near `whole/` category
  through the app → `fieldPage` anchors. Per-batch flove questions round to the
  nearest: at batch 3, levels 1–5 give 1/1/2/2/3.
- The exit prints a decision summary and offers text file / profile / no /
  no + remove traces. The text file is `exports/flove-session-YYYY-MM-DD.md`
  with `-HHMM` only on collision, holds the full record and total, per-batch and
  per-question timing. A profile write needs preview and explicit confirmation;
  slots are `influenceLevel` and `session`, with `influence` kept as legacy alias
  and no `depthLevel`. `session` mirrors the full text file. Removal clears the
  eight `flovy-*` and eight legacy `questy-flove-*` keys plus session-created
  files, never existing profile fields; there is no resume.
- `whole/` paradigms per field of knowledge, and the deferred Q022 preview
  format and Q023 confirmation wording, stay out of this change.

## Skill-library core — 2026-11-25

Settled facts for the skill library itself; the operating detail lives in
[`skills.md`](https://flove.org/development/standards/data/ai/skills/skills.md)
and the gate in [`skilly`](https://flove.org/development/standards/data/ai/skills/skilly/SKILL.md).

- Standing rules have one home, [`skills.md#skill-skills-01`](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01).
  `standing.md` is deleted; a skill restates a rule only when it deviates.
- Category guidance is indexed at [`skills.md#skill-skills-26`](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-26)
  and its detail lives in the flat pages `maintenance.md` (`sys`), `authoring.md`,
  `planning.md` and `utility.md`. Every skill links to its own category page.
- Written pointers are full `https://flove.org/...` URLs — including category
  links — and are read locally first by deriving the repo path and jumping to
  the explicit id or heading slug; follow the URL only when the local target is
  missing. The rule is owned by
  [`development/AGENTS.md#local-first-url-resolution`](https://flove.org/development/AGENTS.md#local-first-url-resolution)
  and is not repeated in the skills. `skilly` validates anchors.
- The body budget in [`skills.md#skill-skills-08`](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-08)
  aims for 700–900 words, caps the body at 1,000 words / 150 non-blank lines,
  requires exactly one `Use for` trigger clause and caps the description at 320
  characters. Over the cap, split into a flat companion — never delete content.
- [`README.md`](https://flove.org/development/standards/data/ai/skills/README.md)
  states the idea only, keeps the three-column category table and points to
  `skills.md#skill-skills-08` for the operating contract. `skilly` parses the
  skills cell as the last column, validates flat linked companions, and emits
  `--json` for machine-readable reports.
- The Questy skills menu labels the `flovy` page `Flovy`; the "Flove influence"
  concept wording stays unchanged.

## Source index

### apps/README.md — 2026-11-09

- Archive: `development/archive/old/apps/README.md`
- Stable home: `development/standards/data/ai/skills/skills.md`
- Status: summarised in the stable page; no open decision is recorded here.

### proposals/frontend-wizy.md — 2026-11-19

- Archive: `development/archive/old/proposals/frontend-wizy.md`
- Stable home: `development/standards/data/ai/skills/skills.md`
- Status: summarised in the stable page; no open decision is recorded here.

### questy-proposals.md — 2026-11-15

- Archive: `development/archive/old/questy-proposals.md`
- Stable home: `development/standards/data/ai/skills/skills.md`
- Status: summarised in the stable page; no open decision is recorded here.

### standards.md — 2026-08-01

- Archive: `development/archive/old/standards.md`
- Stable home: `development/standards/data/ai/skills/skills.md`
- Status: summarised in the stable page; no open decision is recorded here.

### skills-library.md — 2026-11-19

- Archive: `development/archive/old/skills-library.md`
- Stable home: `development/standards/data/ai/skills/skills.md`
- Status: summarised in the stable page; no open decision is recorded here.

### 2026-11-25 flovy debate

- Record: `development/plans/data/flovy.md`
- Stable home: `development/standards/data/ai/skills/flovy/SKILL.md`
- Status: promoted and implemented; settled facts recorded above; no open decision remains.
