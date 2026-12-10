---
name: questy-html
description: >-
  Render a Q&A session as an interactive HTML form with live preview: batches of
  click-to-answer questions, ★ highlights, a compiled summary and markdown export.
  Use for /questy-html or when a session should become a browser form.
category: planning
---

# questy-html

```text
data/ai/skills/
├─ README.md · CONFIG.md · skills.md
├─ optimizy/SKILL.md                   level orchestrator
├─ jsony/SKILL.md · jsony/export-surface.md
├─ validaty/SKILL.md · updaty/SKILL.md
└─ optimizy/levels-detail.md      ✗    merged into optimizy/SKILL.md
├─ data/ai/skills/questy-html/SKILL.md  ★ YOU
See also: ↑ data/content/json.md · → frontend.md#1318 · → ../../../../../../contract.md#the-floor
```

Turns any Q&A session into an interactive HTML form with live preview. Reuses
[`questy/SKILL.md`](https://flove.org/development/standards/skills/questy/SKILL.md) and adds the form.

## Category

`planning`. Follow [Category guidance → planning](https://flove.org/development/standards/data/ai/skills/planning.md#planning-decide-before-writing): render decisions only after content is gathered; owner-triggered form, no silent state writes.

## What the form does

- Questions in batches, click to answer; ★ recommendations highlighted.
- A summary panel compiling answers in real time.
- Markdown export on completion.
- An **"Import questy"** button in the exported form: it loads any questy
  markdown (a `pendings.md`, an answers `.md`, a pasted survey) and re-renders it
  as clickable question blocks. Imported content joins the count and travels in the
  copied prompt.

## How questy uses it

When questy-html is present, questy offers to render the session as a form at
session start. Without it, questy can generate a static HTML file with the Q&A, or
link to the standalone [form](https://flove.org/development/standards/skills/questy/index.html).

## Personal overrides

See [CONFIG.md](https://flove.org/development/standards/skills/CONFIG.md) for the override routes and keys.

Standing rules: [standing rules](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01).