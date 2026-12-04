---
name: flovy
description: >-
  The flove-session skill: choose where flove is added and one 1–5 Influence
  level, read the flove sources, then run a questy over them. Save the session
  to a text file or the owner's flove profile. Use for /flovy or "flove session".
category: planning
---

# flovy — the flove session

```text
data/ai/skills/
├─ README.md · CONFIG.md · skills.md
├─ optimizy/SKILL.md                   level orchestrator
├─ jsony/SKILL.md · jsony/export-surface.md
├─ validaty/SKILL.md · updaty/SKILL.md
└─ optimizy/levels-detail.md      ✗    merged into optimizy/SKILL.md
├─ data/ai/skills/flovy/SKILL.md  ★ YOU
See also: ↑ data/content/json.md · → frontend.md#1318 · → ../../../../../../contract.md#the-floor
```

Uses the main process in [`questy/SKILL.md`](https://flove.org/development/standards/skills/questy/SKILL.md) and adds the flove layer: intake, source reading and the exit. Questy owns the hats, batches and question format; this skill does not restate them.

```text
placement → Influence 1–5 → read all flove sources → questy batches
→ decision summary → exit question
```

## Category

`planning`. Follow [Category guidance → planning](https://flove.org/development/standards/data/ai/skills/planning.md#planning-decide-before-writing): intake/read before write, batch decisions, ask on ambiguity, record chosen level/sources.

## 1. Intake — two questions

1.1 **Placement.** In the terminal, show `Type something here ` and accept what is typed; then ask to add external or local folders/documents paths too. Read those paths directly — local paths on disk, external URLs fetched — and record them as given, not rewritten to `https://flove.org/...` pointers. The alternative reply, "I just and a pure flove session", has no project frame: it is the Influence 5 choice.

1.2 **Influence level (1–5).** One ladder carrying the amount of flove mixed in, the research effort and the name at that level. All sources are read at every level; the level changes the mix and the effort, not which files are opened.

| Level | Flove mixed in | Effort | Name |
|---|---|---|---|
| 1 | 20% | x1 | 20 theoretical (from `whole/`) |
| 2 | 40% | x2 | 40 (Apps) |
| 3 | 60% | x3 | 60 (Profiling) |
| 4 | 80% | x4 | 80 (Mates) |
| 5 | 100% | x5 | 100 (...) |

The names are the owner's words, not names from a canonical table. `Mates` and `100 (...)` are not back-filled with invented app names. `100 (...)` is a label for full effort in all declared scopes, not an extra pass. The relatedness effort lives in the same multiplier.

1.3 Pressing enter on both questions gives project-attached, Influence 3.

## 2. Reading

2.1 Read `whole/`, `docs/`, `development/standards/` and `tools/apps/routing.json` locally first, plus the app pages that routing names; fall back to the URL when a local file or anchor is missing. Keep `https://flove.org/...` pointers to those paths in the session output, even when read locally. `apps/` (111M) is not scanned wholesale.

2.2 Relevance: derive the project's field of knowledge, then draw flove questions from the same or near `whole/` category using the app → `fieldPage` anchors in `tools/apps/routing.json`. The level's research effort applies here especially. `whole/` does not yet carry a paradigm for every field of knowledge; that upgrade is a separate, non-blocking task.

2.3 Question mix: per batch, round the Influence percentage to the nearest question. At batch 3 the levels give 1 / 1 / 2 / 2 / 3 flove questions; the remainder come from the project text. A pure flove session is Influence 5, so all questions are flove-sourced.

2.4 Wizy ([wizy](https://flove.org/apps/sys/wizy/)) is an additional source of app and field suggestions; consult it when it helps, never as answers.

## 3. Exit

3.1 Print a short decision summary, then ask: save the flove session?

| Reply | Action |
|---|---|
| 1. Yes, in a text file here. | Write at the repo root `exports/flove-session-YYYY-MM-DD.md`; append `-HHMM` only when that name exists. |
| 2. Yes, to my flove profile. | Preview the fields, then require explicit confirmation; never edit an existing profile on the fly. |
| 3. No. | End without saving. |
| 4. No, and remove traces of it. | End, clear both the `flovy-*` and legacy `questy-flove-*` localStorage keys and the files created in this session; never touch existing profile fields. |

3.2 The text file holds the full record — intake, `https://flove.org/...` pointers, added paths in their original form, the question/answer log and the profile-field preview — plus total, per-batch and per-question timing.

3.3 `flove-profile` uses `influenceLevel` and `session`, keeps `influence` as a legacy alias and has no `depthLevel`. `session` mirrors the full text file. The skill page writes that text as `flove-session-YYYY-MM-DD.md` beside the JSON and copies it verbatim into `session`; its `influenceLevel` is the 1–5 ladder, while `influence` keeps the page's 0–5 gauge. There is no resume: every launch is fresh and the `flovy-*` keys are catalog cache only.

3.4 The old influence labels (None · Little · Some · Blend · Much · Very much) and their web displays remain outside this skill. The 1–5 levels live here and in the profile.

## 4. Sources

Canonical plan: [`flovy.md`](https://flove.org/development/plans/data/flovy.md) · sibling: [`questy/SKILL.md`](https://flove.org/development/standards/skills/questy/SKILL.md) · personal overrides: [CONFIG.md](https://flove.org/development/standards/skills/CONFIG.md) · standing rules: [standing rules](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01).
