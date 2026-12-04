---
name: questy
description: >-
  Structured Q&A planning: scan a project's docs for gaps and conflicts, then
  ask typed batches of questions turning what you know into what you haven't
  thought about yet. Use for /questy.
category: planning
---

# questy

what you know  →  what is missing  →  questions  →  answers
   (docs)          (gaps/conflicts)     (the batch)     (decisions)

next steps  (f)inish · (u)pdate · (c)ontinue

```text
data/ai/skills/
├─ README.md · CONFIG.md · skills.md
├─ optimizy/SKILL.md                   level orchestrator
├─ jsony/SKILL.md · jsony/export-surface.md
├─ validaty/SKILL.md · updaty/SKILL.md
└─ optimizy/levels-detail.md      ✗    merged into optimizy/SKILL.md
├─ data/ai/skills/questy/SKILL.md  ★ YOU
See also: ↑ data/content/json.md · → frontend.md#1318 · → ../../../../../../contract.md#the-floor
```

## Category

`planning`. Follow [Category guidance → planning](https://flove.org/development/standards/data/ai/skills/planning.md#planning-decide-before-writing).

## The six perspectives (question hat-type)

```
⬜ white, facts     — data? specs? what's missing?
🟥 red, heart       — feel? fear? gut? trust?
⬛ black, risk      — what could go wrong? threats? blast radius?
🟡 yellow, optimism — benefits? value? user gain?
🟢 green, creative  — alternatives? wild ideas? flipped view?
🔵 blue, make       — flow? connection? contract? A talks to B?
```

Perspectives (question hat-type) are multiselect, weighted (×2 twice-named); one or two per question.

## Knobs

- **Mode** — `simple` (default) or `explained` (reason + con + ★ per option);
  numbering follows Answers, not the mode.
- **Focus** — `easy` (warm-up), `deep` (roots), `hard` (commitment),
  `concise` (no filler), `preferences` (values → decision rules), `technical`
  (choose from [Technical side options](#technical-side-options)).

<a id="technical-side-options"></a>

### Technical side options

`vision`/`arch`/`trust`/`data`/`integration` lean on a hat: `more vision` → 🟨,
`more trust` → ⬛, `more make` → 🟦; `ux`→🟥, `docs`→🟨, `design`→🟩,
`threats`→⬛, `strategy`→🟨, `integration`→🟦, `data`→⬜. Console-mode
perspectives are titles only; they count as `type`.

## More perspectives — extended question hat-types

Name one to activate (×2, combinable).

- **Explainers** — `why`, `what`, `how`, `what-for`, `who`, `where`, `when`: pick
  ONE (`why` → causes, `what-for` → outcome).
- **Formalise** — `axiom`, `evidence`, `prediction`, `proposal`, `challenge`
  (`prediction` for risk spikes).
- **Teleology** — `experimental`, `random`, `fine`, `fatal` (`fatal` → what kills
  the project?).
- **Field** — `metaphysics`, `science`, `biology`, `psychology`, `sociology`:
  borrow analogies to reframe.
- **Time span** — `moment` … `decade`, `century`: tighten or stretch.
- **Technical side of the project** — `vision` · `arch` · `trust` · `data` ·
  `integration`; see [Technical side options](#technical-side-options). It is
  one hat.

## Answers — selector and keyboard, both

Ask with the runtime's structured tool (OpenCode: `question`); the same prompt
accepts a click, A/B/C or free text (“A — a note”). Both always allowed; never
ask which UI — text if absent.

### Question-making focus

Ask for the decision the owner must make, not a fact the docs already answer.
One question, one choice: concrete, mutually exclusive, actionable options. ★
names the owner default with reason and con in one line. When introducing a
question, `Ref:` names the owning section and `Affects:` what changes. Pick the
hat that exposes the gap or risk — the hat is the question's job, not decoration.

- **Batch** — one call with all (3 by default); **single** — one per question.
- **Whole batch before any write** — collect every reply first; no file update,
  state move or projection rebuild until then.
- **★** — first option, labelled “(Recommended)”; state its con beside its reason.
  No downside, no ★. Include Neutral/Other.
- **Conditional** — a question depending on an earlier answer goes next call.

**Terminal text is always numeric.** The continuous 1–N rule is owned by
[AGENTS work-style rule 7](https://flove.org/AGENTS.md#work-style-rules); the ★ marker
and `Q001+` IDs are owned here. A shown selector keeps A/B/C; never mix them.

## First questions

Ask once, never re-ask.

1. **Project + start** — name, root, refs; resume (what changed?) or fresh.
   Show ★ tuning: 30 total · batch 3 · six hats · no extended perspective; or
   **tune it** → ask 2.
2. **Shape + exit** — total, batch, mode, focus (incl. `preferences` and
   `technical`), perspectives (question hat-type), technical side; default as
   above. Exit options: `audio off` (default; narration is offered after the
   survey) or the [questy-html browser form](https://flove.org/development/standards/data/ai/skills/questy-html/SKILL.md)
   — a demo for running the questy through an HTML form, with replies shareable
   afterwards. See [Technical side options](#technical-side-options).

## The loop

1. **Load the ground.** Resuming: ask what changed, read only what matters;
   first run: full scan. With a Context tree: read its files; else keep decisions
   in session. Map decided / open / unknown.
2. **Settle conflicts first.** Plan-vs-plan, plan-vs-standard, scope creep,
   dependency mismatches: write down; they change questions. Never ask around a
   named conflict.
3. **Pick the hat.** Choose question hat-types plus any extended perspective
   (why / formal / experimental / field / time / technical); a name said twice
   is ×2.
4. **Draft inside the hat.** One ask, one hat (max two), `Ref:` the section,
   `Affects:` what it touches. Prefer what docs cannot answer; drop what they do.
   Keep batch size.
5. **Self-check.** (a) Already answered? drop. (b) Two questions? split. (c) Earns
   its hat? re-home or drop. (d) ★ defensible, or Neutral honest? (e) One line?
   tighten. (f) Changes a decision? if not, trivia.
6. **Present one mixed batch.** Hat order ⬛ > 🟩 > 🟦 > 🟨 > 🟥 > ⬜;
   abstract→concrete per hat, ★/Neutral. Selector A/B/C; terminal 1–N. Global
   Q001+; `Ref:`/`Affects:` with doc context.
7. **Fold the answers.** Decisions, resolved items, skips, new conflicts and
   workflow changes → the decision log (Context tree) or session summary.
8. **Regenerate, never repeat.** Build the next batch from docs; carry unresolved
   forward; never re-ask settled. After each batch offer `(c)ontinue`,
   `(u)pdate`, `(f)inish`. One session at a time.
9. **Close.** Print the end-of-survey readout once; carry its open items forward.

## After an update

- **Further possible related updates** — after `(u)` writes, list what the
  decisions unlock or touch: open items, tasks on touched docs, easy follow-ups.
  Prove each, give one ★ with reason **and con**, add `Ref:`/`Affects:` and the
  reply format.
- **Continue the survey?** — `(c)ontinue` offers the next three-question batch on
  a fresh scan; never re-ask a settled question.

## End of survey

One readout when the last batch folds:

1. **Decisions** — Q IDs + chosen option; conflicts settled this run.
2. **Open items** — skips and unresolved with `Ref:`/owner; carry forward, never
   re-ask.
3. **Export** — into the owning doc, never a new file: markdown · JSON · HTML
   (share artifact, not the selector). Then offer one follow-up form:
   `(c)ontinue` · `(u)pdate` · `(f)inish` · `(p)rint readout` · `(a)udio` for an
   `.mp3` narrated version via narraty · `(m)anager` to trigger questy-manager setup.
4. **Close** — end the session; the decision log and open items carry forward.

## Answer grammar

Terminal text: `0` = all ★ · `1 4 7` = one per question · `-` = skip (open) ·
`Q007=20` = override · `0 Q007=20` = all ★ but that. Selector: `A`/`B`/`C`,
`0` = all ★, `-` = skip; notes kept.

`Q001+` global; answers are a separate 1–N survey run. `Ref:`/`Affects:` optional.

## Personal overrides

Personal overrides: [CONFIG.md](https://flove.org/development/standards/data/ai/skills/CONFIG.md) · standing rules: [standing rules](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01).

## Other Questys
`questy-manager` (bundle) · `flovy` (flove session) · `questy-html` (a demo for running the questy as a shareable HTML form; not the terminal selector).
