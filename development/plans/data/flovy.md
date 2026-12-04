---
status: stable
section: ai/skills
created: 2026-11-25
also: [development/standards/data/ai/skills/flovy/SKILL.md, development/standards/data/ai/skills/flovy/index.html, development/standards/data/ai/skills/questy/SKILL.md, tools/apps/routing.json]
---

# flovy — the flove-session skill

Captured from the owner decision of 2026-11-25 and a questy that ran the same
day. Promoted from the debates tray on 2026-11-25; the settled facts live in
`development/plans/data/skills.md` and the owning skill page. `questy-flove`
was deleted with its page; `flovy` owns intake, source reading and the exit,
while core `questy` owns the hats and batches.

## 1. Decision captured

1.1 **Name** — `questy-flove` is deleted and replaced by `flovy`. The core
`questy` skill stays as it is; flovy reuses its question process and owns the
flove layer (4.7).

1.2 **Intake** — two questions before any scan: where flove is added, and the
Influence level. The Depth question was removed and merged into Influence
(Q029); the earlier three-question launch no longer applies.

1.3 **Influence level** — one 1–5 ladder carrying three things at once:

- amount of flove mixed into the session: 1 = 20%, 2 = 40%, 3 = 60%, 4 = 80%,
  5 = 100%;
- research effort over the sources: level 1 is one pass, each higher level adds
  one (x2, x3…), with the relatedness effort inside the same multiplier (Q030);
- the name at that level: 20 theoretical (from `whole/`), 40 (Apps),
  60 (Profiling), 80 (Mates), 100 (`(...)`). `100 (...)` is only a label for
  full effort in all declared scopes — no extra pass (Q031).

The `None` position is dropped from the skill; the old labels and their web
displays remain (4.8). All sources are read at every level; the level changes
the mix and the effort, not which files are opened.

1.4 **Build** — after the two replies, read the flove.org sources in 4.5 at
every level, then make a questy about them. Questions match the project's field
of knowledge to flove content in the same or near category via the `fieldPage`
anchors in `tools/apps/routing.json` (Q005/Q015).

1.5 **Exit** — print a short decision summary (Q025), then ask whether to save
the flove session, with four replies: text file here, flove profile, no, or no
plus removal of traces. A profile write is previewed and explicitly confirmed;
it is never applied on the fly.

## 2. Session flow

### 2.1 Question 1 — placement

| Reply | Meaning |
|---|---|
| 1. Write project here... | In the terminal, show `Type something here ` and accept what is typed; then ask to add external or local folders/documents paths too. Those paths are read directly — local paths on disk, external URLs fetched — and recorded in their original form, not rewritten to `flove.org` pointers (Q020). |
| 2. I just and a pure flove session | No project frame; the session is about flove itself. This is the Influence 5 choice (Q026). |

### 2.2 Question 2 — Influence level (1–5)

| Level | Flove mixed in | Effort | Name |
|---|---|---|---|
| 1 | 20% | x1 | 20 theoretical (from `whole/`) |
| 2 | 40% | x2 | 40 (Apps) |
| 3 | 60% | x3 | 60 (Profiling) |
| 4 | 80% | x4 | 80 (Mates) |
| 5 | 100% | x5 | 100 (...) |

The names are the owner's words, not names from an existing canonical table.
`Mates` and `100 (...)` must not be back-filled with invented app names.
`100 (...)` is a label for full effort in all declared scopes, not an extra
pass (Q031). The relatedness effort lives in the same multiplier (Q030).

Pressing enter on both intake questions gives project-attached, Influence 3
(Q016, rewritten for the two-question launch).

### 2.3 Build step

After the two replies: read the whole source set in 4.5, then run the `questy`
question process over what was read. Local-first URL resolution applies —
derive the repo path from each `https://flove.org/...` pointer and read it
locally before following the URL. Every source is referenced by its
`https://flove.org/...` path in the session text and profile, even when it was
read locally. `apps/` is not scanned wholesale (111M).

All sources are read at every Influence level (Q012). Relevance rule
(Q005/Q015): derive the project's field of knowledge, then draw flove questions
from the same or near `whole/` category using the app → `fieldPage` anchors in
`tools/apps/routing.json`; the level's research effort applies here especially.
`whole/` does not yet carry a paradigm for every field of knowledge — that
upgrade is a separate, non-blocking task (Q008).

Question mix (Q017): per batch, round the Influence percentage to the nearest
question. At batch 3 the levels give 1 / 1 / 2 / 2 / 3 flove questions; the
remainder come from the project text. A pure flove session is Influence 5, so
all questions are flove-sourced (Q026).

### 2.4 Exit question — save the flove session?

Print a short decision summary first (Q025). Then:

| Reply | Action |
|---|---|
| 1. Yes, in a text file here. | Write at the repo root `exports/flove-session-YYYY-MM-DD.md`; append `-HHMM` only when that name exists (Q021). Full record and timing, fixed in 4.2. |
| 2. Yes, to my flove profile. | Preview the fields, then require explicit confirmation; never edit an existing profile on the fly. Preview format and confirmation wording are deferred (Q022/Q023); slots are fixed in 4.3. |
| 3. No. | End without saving. |
| 4. No, and remove traces of it. | End, clear both localStorage key sets and files created in this session; never touch existing profile fields (4.4). |

## 3. Blast radius and conflicts

3.1 The current name appears in 39 files at the time of this draft (31 text
files and 8 JSON files), including `tools/apps/routing.json`,
`development/standards/data/ai/skills/questy-flove/{SKILL.md,index.html}`,
`build-questy-flove-data.py`, Wizy, the vocabulary matrix and the skills map in
`README.md`. This is a deletion plus replacement, not a
blind find/replace: delete the old skill, update only the references that name
the skill, and leave the existing web labels and displays alone (4.7, 4.8). No
second copy of the skill is created.

3.2 `flovy` is already a used name in this repo: the archived app was renamed
`flovy → blogy`, and residual links to `apps/flovy/...` still exist. Reusing
the name for the skill is the owner's decision; stale app links must not be
mistaken for the new skill.

3.3 The 0–5 gauge is also exposed by the plain `questy` app and by Wizy, not
only by `questy-flove`. The labels and those web displays stay as they are
(4.8); the 1–5 levels live in the flovy skill and in the profile. This leaves
a deliberate display/data mismatch, accepted by the owner. The old
`questy-flove-0..5` invocations disappear with the deleted skill (4.7).

3.4 `flove-profile` currently carries `influence`. Decision 4.3 replaces the
old gauge with `influenceLevel` and `session`, keeps `influence` as a legacy
alias, and drops `depthLevel` with the Depth question. The jsony gate and the
export roundtrip check (PROC-07) must cover the new fields.

## 4. Resolved and deferred items

4.1 **Resolved 2026-11-25** — `100 (...)` stays literal; the owner left it
unnamed. It is a label for full effort in all declared scopes, not an extra
research pass (Q031).

4.2 **Resolved 2026-11-25** — exit reply 1 writes to the repo root
`exports/flove-session-YYYY-MM-DD.md` (create `exports/`); a second session on
the same day appends `-HHMM` (Q021). The file holds the full record — intake,
`https://flove.org/...` pointers, added paths in their original form,
question/answer log and the profile-field preview — plus total, per-batch and
per-question timing (Q010/Q013).

4.3 **Resolved 2026-11-25** — the `flove-profile` slots are `influenceLevel`
and `session`; `depthLevel` is removed with the Depth question (Q029), and
`influence` remains a legacy alias. `session` mirrors the full text file,
including per-question timing (Q019). The save constraint stands: preview which
fields this session would fill, never edit an existing profile on the fly,
write only after explicit confirmation. Preview format (Q022) and confirmation
wording (Q023) are deferred — neither is invented here.

4.4 **Resolved 2026-11-25** — clear the eight new `flovy-*` keys and the eight
legacy `questy-flove-*` keys (`-apps`, `-influence`, `-answers`, `-batch`,
`-catalog`, `-catalog-at`, `-category-weights`, `-voice`) and delete files
created in this session; never touch pre-existing profile fields (Q018). There
is no resume — every launch is fresh and the `flovy-*` keys are catalog cache
only (Q024).

4.5 **Resolved 2026-11-25** — read `whole/`, `docs/`, `development/standards/`
and `tools/apps/routing.json` locally first, plus the app pages that routing
names; fall back to the URL when a local file or anchor is missing. Keep
`https://flove.org/...` pointers to those paths in the session output. `apps/`
(111M) is not scanned wholesale. This set is read at every level (Q012); the
20/40/60/80/100% figures describe the amount mixed in (Q011/Q014).

4.6 **Resolved 2026-11-25** — in the terminal, intake reply 1 shows the prompt
`Type something here ` and accepts what is typed, then asks to add external or
local folders/documents paths too; those paths are read directly and recorded
as given (Q020).

4.7 **Resolved 2026-11-25** — `questy-flove` is deleted; it is not kept beside
`flovy`, and there is no migration path for `questy-flove-0..5` invocations.

4.8 **Resolved 2026-11-25** — the old influence labels (None · Little · Some ·
Blend · Much · Very much) and the actual web displays remain. Only the flovy
skill and the profile use the 1–5 levels.

4.9 **Resolved 2026-11-25** — the Influence percentage becomes a per-batch
question share rounded to nearest: 1 / 1 / 2 / 2 / 3 flove questions at batch 3
for levels 1–5 (Q017). A pure flove session is Influence 5, so all questions are
flove-sourced (Q026).

4.10 **Resolved 2026-11-25** — the Depth level and question are removed and
all of their content is merged into Influence (Q029). The relatedness effort is
inside the Influence multiplier (Q030). This supersedes the three-question
launch, Q004, the depth-pass reading in Q007/Q009, the two-axis split in Q014,
and the 3/3 default in Q016.

4.11 **Deferred 2026-11-25** — Q022 (preview format) and Q023 (confirmation
wording) were left unanswered. The `whole/` paradigms-per-field upgrade is a
separate, non-blocking task (Q008), not part of flovy.

## 5. Next steps

5.1 The resolved items 4.1–4.10 are settled. Record any further decision here,
without opening a second draft.

5.2 Write the new skill flow in the owning `SKILL.md` — only after 5.1 —
keeping the core `questy` process referenced, not restated.

5.3 Delete the `questy-flove` skill and page, then update only the references
in 3.1 that name the skill; rebuild the projections (`build-questy-flove-data.py`,
routing, vocabulary, skills map). Web labels and displays stay per 4.8.

5.4 Run the gates: `jsony.py`, `skilly.py`, the routing/docs/link checks and
the Work/register checks listed in `development/AGENTS.md` §7.2.

5.5 Promote the draft: move it out of `plans/debates/`, port the settled facts
to `development/plans/data/skills.md` and the owning skill page, and mark this
tray resolved.

## 6. Questy for flovy — 2026-11-25

A three-question-per-batch questy ran over this draft. Q001 set the tuning:
30 total, batch 3, numbered, no focus, six hats, no lens, audio off. The answers
below are folded into §1–§4; entries marked *superseded* no longer hold.

### Batch 1

- **Q002** — flove questions must be tightly related to what the user typed
  about the project. First folded as source breadth; the breadth reading is
  superseded by Q011/Q012/Q014, the relevance constraint stands.
- **Q003** — a pure flove session is about flove itself, with bits of the old
  owner-as-user interview as the default. That interview default is superseded
  by Q006.
- **Q004** — Depth as cumulative rings plus reading depth, starting higher.
  Superseded by Q029, which removes the Depth level.

### Batch 2

- **Q005** — relevance is a knowledge-field match: derive the project's field
  of knowledge and draw flove content from the same or near `whole/` category
  via the app → `fieldPage` anchors in `tools/apps/routing.json`. `whole/` needs
  paradigms per field of knowledge for this to be deep; carried as a
  dependency.
- **Q006** — every session uses flove-itself questions; the owner-as-user
  interview is archived. Supersedes Q003's "bits of 1".
- **Q007** — Depth 1 as the normal research pass, higher levels adding x2,
  x3…, with focus labels getting an extra pass. The pass counting is superseded
  by Q029/Q030; the effort is now inside Influence.

### Batch 3

- **Q008** — use the existing `fieldPage` anchors now; raise the `whole/`
  paradigms-per-field upgrade as a separate task, without blocking flovy.
- **Q009** — the multiplier counts passes over the same source set. Folded into
  the single Influence multiplier by Q029/Q030.
- **Q010** — the session text file holds the full record: intake, flove.org
  pointers, question/answer log and the profile-field preview; timing added.

### Batch 4

- **Q011 / Q012** — all sources are read at every level; the level adds ×n
  research effort and focus, not question share and not source breadth. The
  20/40/60/80/100% ladder describes that effort/focus. Superseded by Q014 and
  Q029; the all-sources-read rule stands.
- **Q013** — per-question timing as well as total and per-batch, shown in the
  survey and saved in the text file.

### Batch 5

- **Q014** — Influence = amount of flove mixed into the session; Depth = how
  deep that flove portion is researched. The two-axis split is superseded by
  Q029, which merges Depth into Influence.
- **Q015** — the focus is the project's knowledge field, matched to the same or
  near flove category via `fieldPage` anchors.
- **Q016** — pressing enter on the intake questions gives project-attached,
  Influence 3, Depth 3. Rewritten for the two-question launch as Influence 3.

### Batch 6

- **Q017** — Influence becomes a per-batch question share rounded to nearest:
  1 / 1 / 2 / 2 / 3 flove questions at batch 3, remainder from project text.
  Resolves the §6 'still loose' item from the first filing.
- **Q018** — exit reply 4 clears both the new `flovy-*` keys and the legacy
  `questy-flove-*` keys. Loss of archived-skill data accepted.
- **Q019** — `flove-profile.session` mirrors the full text file, including
  per-question timing.

### Batch 7

- **Q020** — added folders/documents are read directly and recorded in their
  original form; no rewrite to `flove.org` pointers.
- **Q021** — first text file uses the plain date; a second session the same day
  appends `-HHMM`. No overwrite.
- **Q022** — preview format: ignored for now. Deferred.

### Batch 8

- **Q023** — confirmation wording: unanswered. Deferred.
- **Q024** — no resume; fresh launch, `flovy-*` keys are catalog cache only.
- **Q025** — print a short decision summary, then ask the exit question.

### Batch 9

- **Q026** — a pure flove session is the Influence 5 choice, so there is no
  non-flove remainder.
- **Q027** — the chosen influence level names the focus label. Resolved by
  Q029 removing the Depth level and merging its labels into Influence.
- **Q028** — `exports/` resolves at the repo root, regardless of cwd.

### Batch 10

- **Q029** — remove the Depth level and question; merge everything into
  Influence. The launch is two questions. Supersedes Q004, Q007/Q009 passes,
  Q014's two axes and the three-question launch.
- **Q030** — relatedness effort is carried by the Influence multiplier, not a
  separate focus pass.
- **Q031** — `100 (...)` is only a label for full effort in all declared
  scopes; no extra pass at level 5.

### Final reading

One Influence level sets how much flove is in the session, how hard it is
researched, and which name applies; all sources in 4.5 are read at every level;
question relevance comes from same/near knowledge-field matching; a pure flove
session is Influence 5. Only the preview format and confirmation wording remain
deferred, and the `whole/` paradigms upgrade is a separate task.
