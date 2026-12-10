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

next steps  (c)ontinue · (u)pdate · (f)inish · (p)rint · (a)udio · (m)anager

```text
data/ai/skills/
├─ README · CONFIG · skills
├─ optimizy · jsony · validaty · updaty
└─ questy  ★ YOU
See also: ↑ data/content/json.md · → frontend.md#1318 · → ../../../../../../contract.md#the-floor
```

## Category

`planning`. Follow [Category guidance → planning](https://flove.org/development/standards/data/ai/skills/planning.md#planning-decide-before-writing).

## The six perspectives (question hat-type)

```
⬜ white — facts, data, specs
🟥 red — feel, fear, gut, trust
⬛ black — risks, threats, blast radius
🟡 yellow — benefits, value, gain
🟢 green — alternatives, wild ideas, flip
🔵 blue — flow, contract, A talks to B
```

Multiselect, weighted (×2 when named twice); one or two per question.

## Knobs

- **Mode** — `simple` (default) or `explained` (reason + con + ★ per option);
  numbering follows the [answer grammar](#answer-grammar), not the mode.
- **Focus** — `easy` (warm-up), `deep` (roots), `hard` (commitment),
  `concise` (no filler), `preferences` (values → decision rules), `technical`
  (choose from [Technical side options](#technical-side-options)).

<a id="technical-side-options"></a>

### Technical side options

Hat map: vision🟨 trust⬛ make🟦 ux🟥 docs🟨 design🟩 threats⬛ strategy🟨
integration🟦 data⬜.

## More perspectives — extended question hat-types

Name an extended perspective (×2, combinable).

- **Explainers** — `why`, `what-for`, `how`: pick ONE (`why` → causes,
  `what-for` → outcome).
- **Formalise** — `axiom`, `evidence`, `prediction`, `proposal`, `challenge`
  (`prediction` for risk spikes).
- **Teleology** — `experimental`, `random`, `fine`, `fatal` (`fatal` → what kills
  the project?).
- **Time span** — `moment` … `decade`, `century`: tighten or stretch.
- **Technical side** — `vision` · `arch` · `trust` · `data` · `integration`;
  see [Technical side options](#technical-side-options). One hat.

## Question-making focus

Decide, not document: one question, one mutually exclusive choice; ★ with
reason and con; `Ref:`/`Affects:` for context.

- **Batch** — one call carries the batch (3 by default); **single** — one per question.
- **Whole batch before any write** — collect every reply first; no write or
  projection rebuild before then.
- **★** — first option “(Recommended)” with its con; no downside, no ★. Include
  Neutral/Other.
- **Conditional** — a question depending on an earlier answer goes next call.
- **Terminal text is always numeric.** The continuous 1–N rule is owned by
  [AGENTS work-style rule 6](https://flove.org/AGENTS.md#work-style-rules); ★ and
  `Q001+` IDs are owned here. A shown selector keeps A/B/C; never mix them.

## Questions delivery

Ask once, never re-ask.

1. **Project + start** — name, root, refs; ★ tuning: 30 total · batch 3 · six
   hats · no extended perspective; or **tune it** → ask 2.
2. **Shape + exit** — total, batch, mode, focus (incl. `preferences` and
   `technical`), hat-types, more perspectives. Output: file, audio, HTML
   ([questy-html browser form](https://flove.org/development/standards/data/ai/skills/questy-html/SKILL.md)).
   Manager: [questy-manager](https://flove.org/development/standards/data/ai/skills/questy-manager/SKILL.md)
   levels 1–5.

## The loop

1. **Load the ground.** Fresh run scans; resume reads what changed. Context tree
   or session notes. Map decided/open/unknown.
2. **Settle conflicts first.** Plan-vs-plan, plan-vs-standard, scope creep,
   dependency mismatches: write down; they change questions. Never ask around a
   named conflict.
3. **Pick the hat.** Hat-types plus any extended perspective; a name said twice
   is ×2.
4. **Draft inside the hat.** One ask, max two hats, `Ref:`/`Affects:`; drop what
   docs answer.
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

**Further possible related updates** — after `(u)` writes, list what the
decisions unlock or touch: open items, tasks on touched docs, easy follow-ups.
Prove each, give one ★ with reason **and con**, add `Ref:`/`Affects:` and the
reply format.

## End of survey

One readout when the last batch folds:

1. **Decisions** — Q IDs + chosen option; conflicts settled this run.
2. **Open items** — skips and unresolved with `Ref:`/owner; carry forward, never
   re-ask.
3. **Export** — into the owning doc (markdown · JSON · HTML), then offer the
   follow-up form above.

## Answer grammar

Terminal text: `0` = all ★ · `1 4 7` = one per question · `-` = skip (open) ·
`Q007=20` = override · `0 Q007=20` = all ★ but that. Selector: `A`/`B`/`C`,
`0` = all ★, `-` = skip; notes kept.

`Q001+` IDs are global; `Ref:`/`Affects:` optional.

## Personal overrides

Personal overrides: [CONFIG.md](https://flove.org/development/standards/data/ai/skills/CONFIG.md) · standing rules: [standing rules](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01).
