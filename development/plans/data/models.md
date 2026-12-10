---
status: stable
section: ai/models
created: 2026-11-21
also: []
---

# ai/models plan

> **Child plan.** The stable page owns the facts; this file records the dated
> source history and open plan decisions. Updated 2026-11-25.

## Protocol — AI consumer contract (2026-11-25)

AI-facing pages and skills consume the Tracker register, not a parallel model of
it.

- Find a consumer by `path` and `section`; `sectionMeta` supplies the toptab and
  label. `source`, `field`, `category` and `subtab` are archived keys, so a
  consumer keyed on them will drift.
- Evidence is machine-checkable: `evidence.by = optimizy`, one non-empty
  `gaps[0]` done criterion, and `depends_on` ids that exist in the live task
  set. Queue numbers come from `taskSet.queuePolicy`, never from hand-typed
  prose.
- Every external ref is an absolute `https://flove.org/development/…` URL. See
  [AGENTS.md](https://flove.org/development/AGENTS.md) for URL resolution and
  [schemas.md](https://flove.org/development/plans/data/schemas.md) for the
  envelope shapes.

## Source index

### UseCase-adv.md — 2026-08-01

- Archive: `development/archive/old/UseCase-adv.md`
- Stable home: `development/standards/data/ai/models/models.md`
- Status: summarised in the stable page; no open decision is recorded here.

### browsy/spec.md — 2026-11-17

- Archive: `development/archive/old/browsy/spec.md`
- Stable home: `development/standards/data/ai/models/models.md`
- Status: summarised in the stable page; no open decision is recorded here.

### proposals/frontend-wizy.md — 2026-11-19

- Archive: `development/archive/old/proposals/frontend-wizy.md`
- Stable home: `development/standards/data/ai/models/models.md`
- Status: summarised in the stable page; no open decision is recorded here.

### root/adoption.md — 2026-08-01

- Archive: `development/archive/old/root/adoption.md`
- Stable home: `development/standards/data/ai/models/models.md`
- Status: summarised in the stable page; no open decision is recorded here.

### root/backend.md — 2026-08-01

- Archive: `development/archive/old/root/backend.md`
- Stable home: `development/standards/data/ai/models/models.md`
- Status: summarised in the stable page; no open decision is recorded here.

### roadmap-2026-06.md — 2026-11-19

- Archive: `development/archive/old/roadmap-2026-06.md`
- Stable home: `development/standards/data/ai/models/models.md`
- Status: summarised in the stable page; no open decision is recorded here.
