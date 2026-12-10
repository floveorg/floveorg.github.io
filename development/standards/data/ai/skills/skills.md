<!-- CONTEXT:BEGIN
schema: flove-page/1
id: ai/skills
path: development/standards/data/ai/skills/skills.md
trunk: ai
topic: skills
kind: topic
status: stable
html_place: ["#ai"]
owns: ["Standing rules", "Skill procedures and decisions", "questy decisions"]
updated: 2026-11-26
read_next: ["#skill-skills-01", "#skill-skills-02", "#skill-skills-03", "#skill-skills-05", "#skill-skills-06", "#skill-skills-07", "#skill-skills-08", "#skill-skills-09", "#skill-skills-11", "#skill-skills-14", "#skill-skills-15", "#skill-skills-16", "#skill-skills-17", "#skill-skills-18", "#skill-skills-19", "#skill-skills-20", "#skill-skills-21", "#skill-skills-22", "#skill-skills-23", "#skill-skills-24", "#skill-skills-25", "#skill-skills-26", "#skill-skills-27", "#skill-skills-28", "#skill-skills-29", "#skill-skills-30", "#skill-skills-31"]
CONTEXT:END -->

# Skills

```text
data/ai/skills/
├─ README.md · CONFIG.md · skills.md  ★ YOU
├─ optimizy/SKILL.md                   level orchestrator
├─ jsony/SKILL.md · jsony/export-surface.md
├─ validaty/SKILL.md · updaty/SKILL.md
└─ optimizy/levels-detail.md      ✗    merged into optimizy/SKILL.md
See also: ↑ data/content/json.md · → frontend.md#1318 · → ../../../../../contract.md#the-floor
```

<a id="skill-skills-01"></a>
<a id="01concept"></a>
## Standing rules — every flove skill

> Owner: [`skilly`](https://flove.org/development/standards/data/ai/skills/skilly/SKILL.md)
> for the gate. Scope: the rules read once by every skill and every agent
> editing the library; a skill restates one only when it deviates from this
> chapter.

1. **No browser, ever.** The owner opens the page. Verify with tooling and by
   reasoning through every interactive path you touched.
2. **No commit, push or deploy** unless the request or the active workflow says
   so. Skills edit the working tree; state what is left dirty.
3. **Inline surveys only.** Risky findings go to the agent's own question
   mechanism, batched into one coherent set. Never render an HTML form for a
   survey unless the owner invokes `/questy-html`.
4. **Headless** (subagent, batch, CI): never block. Write the survey as text,
   apply the navigation-preserving recommendation, and label those edits
   *"applied on recommendation — pending user confirmation"*.
5. **Overrides come from [`CONFIG.md`](https://flove.org/development/standards/data/ai/skills/CONFIG.md)**
   (routes and keys). Each skill's defaults apply when no key is set.
6. **Secrets by location, never by value.** Name the file that holds the token
   (`~/agents/token-*.md`) and never print it. See [Secrets rule](#secrets-rule).
7. **Coverage honesty.** A partial pass stated plainly beats a green claim that
   isn't true.
8. **Tables first.** A table or checklist is the default: one fact per row, no
   repeated prose; one table per fact, a second copy is a defect; link the owner
   instead of restating.
9. **Descriptions are the card.** ≤320 characters: read when / skip / outputs,
   technical trigger + scope; no marketing. Decide from the description, not the
   body.

<a id="skill-skills-26"></a>
## Category guidance

`category` is taxonomy metadata, not prose. Each skill links to its own category
page below; the Tracker · AI → Skills registry and `README.md` mirror the same
value. `skilly.py` checks all three and fails on a broken category anchor. This
chapter is the index/catalog; the detail lives in the flat pages below.

- <a id="skill-skills-27"></a>[Sys — maintenance and checkers](maintenance.md#sys-maintenance-and-checkers) — `analyty · backy · jsony · newappy · optimizy · scripty · skilly · texty · translaty · validaty`
- <a id="skill-skills-28"></a>[Authoring — draft, evidence, confirm](authoring.md#authoring-draft-evidence-confirm) — `blogy · brandy · diagramy · narraty`
- <a id="skill-skills-29"></a>[Planning — decide before writing](planning.md#planning-decide-before-writing) — `flovy · questy · questy-manager · questy-html · questy-tasky-flove`
- <a id="skill-skills-30"></a>[Utility — controlled execution and release](utility.md#utility-controlled-execution-and-release) — `tasky · updaty · updaty-apk`
- <a id="skill-skills-31"></a>[Read-only audit pattern](maintenance.md#read-only-audit-pattern)

## Solo-scoped skills

These skills live in `AI/Skills/` and build, audit or ship the local-first distro:

| Skill | Path | Scope |
|---|---|---|
| **updaty1** | `AI/Skills/updaty/SKILL.md` | advanced release: commit/push pending source, `sw.js`, vocabulary, main-site publish; `updaty2` adds all repos, `updaty3` the zip + APK |
| **updaty-apk** | `AI/Skills/updaty-apk/SKILL.md` | recompile and publish the Android TWA to GitHub Releases |

`updaty` (advanced release only) is **not** Solo-scoped — it ships the whole
web, including this standards book. The heavy artifact release is `updaty1`;
quick publishing and polishing move to separate categories later.

<a id="skill-skills-02"></a>
## Question template with batches and A/B/C options

> Owner: [`questy`](https://flove.org/development/standards/data/ai/skills/questy/SKILL.md).
> Scope: one reusable question shape with a ★ highlight rule, so a session can
> be replayed from its template. Batch size belongs to `questy-manager`.

<a id="skill-skills-03"></a>
## JSON backbone map: routing, APP_ROUTING and envelopes

> Owner: `jsony` for the map itself — one [backbone
> table](https://flove.org/development/standards/data/ai/skills/jsony/SKILL.md#the-backbone)
> (file · role · owner · check); this chapter names its scope and the rule that
> keeps it complete, and copies no row.

**Scope** — `tools/apps/routing.json` (the canonical registry), the `APP_ROUTING`
snapshot in `apps/language/sys/appy/index.html`, each app's `flove-fields` manifest, and the
`flove-portrait/1` / `flove-profile` envelopes. `jsony.py` is the backbone
gate; `jsony --app` audits one app's export surface; `json.md` owns the data
semantics ([routing](https://flove.org/development/standards/data/content/json.md#routing),
[envelopes](https://flove.org/development/standards/data/content/json.md#envelopes)).

**Rule** — a JSON file or envelope enters the backbone only with a row naming
its owner and its check; `jsony` marks that check `critical` (blocking) or
advisory in its [severity
table](https://flove.org/development/standards/data/ai/skills/jsony/SKILL.md#what-it-checks).
The `APP_ROUTING` snapshot follows `routing.json`; after any envelope change run
`jsony.py --strict`.

**Worked case — Goddy.** `routing.json` maps `goddy` → `apps/metaphysics/goddy.html`
(category `inside`) and the file resolves; the `APP_ROUTING` snapshot carries the
same id and category; the page declares `flove-fields` `app: goddy`; its envelope
is `flove-portrait/1`. Proof: `python3 tools/dev/checks/jsony.py --app goddy` → 0
critical, 0 advisory.

<a id="skill-skills-05"></a>
## Override precedence

> Owner: [`CONFIG.md`](https://flove.org/development/standards/data/ai/skills/CONFIG.md).
> Scope: `~/.config/flove/skills-config.yml` → `<skill>/settings.yml` →
> `<skill>/.settings` → built-in defaults, with one failure message per source;
> a missing file never fails silently. A key in a file the skill never reads is
> ignored, not an error.

<a id="skill-skills-06"></a>
## questy-manager default bundle

> Owner: [`questy-manager`](https://flove.org/development/standards/data/ai/skills/questy-manager/SKILL.md).
> Scope: the default bundle — 30 questions in batches of 3, A/B/C with ★ — so a
> session starts without re-deciding the perspective set. Stopping early is the
> owner's call, stated in its batch rule.

<a id="skill-skills-07"></a>
## Flove profile of an app

> Owner: [`flovy`](https://flove.org/development/standards/data/ai/skills/flovy/SKILL.md).
> Scope: the `flove-profile` envelope and its Influence level 1–5 (20–100%), read
> back into the session. Which flove sources are in scope is decided in the owner.

<a id="skill-skills-08"></a>
## Skill-library gate

> Owner: [`skilly`](https://flove.org/development/standards/data/ai/skills/skilly/SKILL.md).
> Scope: the gate — frontmatter, `category`, `checker_of`, secrets, dead paths,
> dead links and the size cap — with its failure output; a broken skill cannot
> be published. `tools/apps/v1/check-distro.sh` runs the same script, so the gate
> also blocks a distro build.

The body budget is part of that gate: aim for **700–900 words** in `SKILL.md`;
the hard cap is **1,000 words / 150 non-blank lines**. The description carries
**exactly one `Use for` trigger clause** and is capped at **320 characters** —
it is paid on every session. Over the cap means split detail into a flat
companion file, never delete content the skill still needs.
`tools/dev/skilly.py` enforces the caps and the single trigger clause.

<a id="skill-skills-09"></a>
## skilly gate

> Owner: [`AI/Skills/README.md`](https://flove.org/development/standards/data/ai/skills/README.md)
> for the library's spec, [`skilly`](https://flove.org/development/standards/data/ai/skills/skilly/SKILL.md)
> for the gate itself. Scope: one folder per skill, required frontmatter, the
> category map and the published list; green means `skilly.py` exits 0
> with every warning resolved or explained.

**Registration rule.** A new skill is entered in both public tables in the same
change: one row in `development/index.html` → Apps → Types → Skills with
`data-type="skill"` and `data-cat` / `data-skillcat` equal to the `category` in
its `SKILL.md`, and its name in the matching category row of
`data/ai/skills/README.md`. The Tracker table is the canonical registry; the README
table is its mirror, never a third copy. `skilly.py` fails when a skill is
missing from either table or the category differs across `SKILL.md`, the README
row and the Tracker row.

<a id="skill-skills-11"></a>
## First-match override

> Owner: [`CONFIG.md`](https://flove.org/development/standards/data/ai/skills/CONFIG.md).
> Scope: the first match wins rule — once an earlier route exists it shadows
> every later one — with one test per source. A key in a shadowed file has no
> effect and is not an error.

<a id="skill-skills-14"></a>
## Verifiable local backup

> Owner: [`backy`](https://flove.org/development/standards/data/ai/skills/backy/SKILL.md).
> Scope: what is copied — bare repo mirrors plus the R2 buckets — with the
> manifest, checksums and restore notes; a restore is rehearsed without the
> original machine. Retention is decided in the owner.

<a id="skill-skills-15"></a>
## Development-log entry

> Owner: [`blogy`](https://flove.org/development/standards/data/ai/skills/blogy/SKILL.md).
> Scope: draft → preview → publish with a source list, so every claim points at
> a real change. Publication waits for the owner's OK.

<a id="skill-skills-16"></a>
## Identity and section icons

> Owner: [`brandy`](https://flove.org/development/standards/data/ai/skills/brandy/SKILL.md).
> Scope: the sketch set, the mark placed in the product and the section icons,
> with the study as the one page; the mark works at card and favicon size. Which
> candidates are discarded is recorded in that study.

<a id="skill-skills-17"></a>
## Mini-diagram and Mermaid thread

> Owner: [`diagramy`](https://flove.org/development/standards/data/ai/skills/diagramy/SKILL.md).
> Scope: one self-contained page with two zoom levels — an Excalidraw mini that
> opens a ×3 Mermaid thread without losing the mini view. Diagram scope is the
> owner's call.

<a id="skill-skills-18"></a>
## JSON ↔ HTML card parity

> Owner: [`jsony` → export-surface](https://flove.org/development/standards/data/ai/skills/jsony/export-surface.md).
> Scope: the runtime parity check and one shared renderer, so any `flove-portrait/1`
> JSON reproduces its card exactly. Which fields are optional is decided by the
> envelope, not here.

<a id="skill-skills-19"></a>
## Narrated MP3

> Owner: [`narraty`](https://flove.org/development/standards/data/ai/skills/narraty/SKILL.md).
> Scope: text → MP3 with local tools — a short music opener, then the chosen
> voice, starting without a gap. Voice and speed are chosen per run.

<a id="skill-skills-20"></a>
## Publish and release

> Owner: [`updaty`](https://flove.org/development/standards/data/ai/skills/updaty/SKILL.md).
> Scope: the ordered release — gate, source commit, rebuilt packages and
> `sw.js`, then the publish targets — so a release repeats from the same input.
> Which level a change needs is the owner's call.

<a id="skill-skills-21"></a>
## Heavy release

> Owner: [`updaty`](https://flove.org/development/standards/data/ai/skills/updaty/SKILL.md)
> (heavy detail merged into the SKILL.md body). Scope: the extra steps of a heavy
> release — packages, `sw.js`, vocabulary and all-repo checks — each named and
> runnable. Escalating to it is the owner's call.

<a id="skill-skills-22"></a>
## TWA APK/AAB

> Owner: [`updaty-apk`](https://flove.org/development/standards/data/ai/skills/updaty-apk/SKILL.md).
> Scope: the trigger rule — rebuild only when manifest settings, icons, colours
> or version change — and the GitHub Releases path; a wrapper-only change does
> not rebuild.

<a id="skill-skills-23"></a>
## Skills library

> Owner: [`AI/Skills/README.md`](https://flove.org/development/standards/data/ai/skills/README.md).
> Scope: every `SKILL.md` and its levels; done when each carries the required
> frontmatter and `skilly.py` is green. One accepted implementation per
> section; an exception goes to Tracker.

<a id="skill-skills-24"></a>
## Wizy skill plan

> Owner: [`apps.md`](https://flove.org/development/standards/frontend/apps/apps.md). Scope: the
> Wizy operating areas and prompts, enumerated without duplicating app copy. One
> accepted implementation per section; an exception goes to Tracker.

<a id="skill-skills-25"></a>
## Script quality gate

> Owner: [`scripty`](https://flove.org/development/standards/data/ai/skills/scripty/SKILL.md).
> Scope: read-only script checks at two cumulative levels, with severity and a
> report contract. The gate itself is owned by
> [`scripts.md#script-quality-gate`](https://flove.org/development/standards/backend/scripts/scripts.md#script-quality-gate);
> this chapter only places the skill in the library.

## Choosing a skill

| Need | Skill |
|---|---|
| Polish display copy only | `texty` |
| Align internal names / vocabulary / matrix | `texty` (level 3) |
| Add languages + the worldball | `translaty` |
| Polish one file or page | `optimizy` |
| Full app / cluster | run `/optimizyN` on each in-scope page |
| Structured Q&A / project review | `questy` (recommended) or `questy-manager` |
| Run a flove session: intake → read sources → questy → exit | `flovy` |
| Render a Q&A as an HTML form | `questy-html` |
| Full logo pipeline: sketch → study → placement → tour | `brandy` |
| Compact Excalidraw mini → ×3 Mermaid thread | `diagramy` |
| Advanced workflow release | `updaty` (1 heavy · 2 all repos · 3 packages) |
| Heavy release: sw.js, vocabulary, main publish | `updaty1` |
| Backup media + repositories | `backy` |
| Android APK | `updaty-apk` |
| Export audit: JSON + HTML card + renderer | `jsony --app` |
| JSON backbone after apps/ commits | `jsony --strict` |
| Validity / a11y / mobile / i18n / JSON + UX | `validaty` |
| Narrate a text to MP3 | `narraty` |
| Blog article | `blogy` |
| Skills library health check | `skilly` |
| Check shell/Python/Node script quality | `scripty` |

Questy sublinks: [`questy`](https://flove.org/development/standards/data/ai/skills/questy/SKILL.md) · [`questy-manager`](https://flove.org/development/standards/data/ai/skills/questy-manager/SKILL.md) · [`questy-html`](https://flove.org/development/standards/data/ai/skills/questy-html/SKILL.md) · [`flovy`](https://flove.org/development/standards/data/ai/skills/flovy/SKILL.md) — the three subskills use the core `questy` skill for the main process and add their own catalogue.

## Secrets rule

Skills reference secret **locations**, never values:

- Tokens: `~/agents/token-github-flove.md` (never inline, never printed).
- Android signing key: `~/flove-apk/android.keystore` (never committed).
- Remote URLs stay credential-free; auth comes from the git credential helper.

Never embed a token, password, key or cookie in a skill or its assets; keep
`*-workspace/`, `*.skill` and scratch files out of git; grep for
`github_pat_`, `ghp_`, `gho_`, `ghs_`, `glpat-` and private-key blocks before a
push; `git push` pushes refs only, never `--mirror`.

## Publishing split

- **`updaty1`** — advanced heavy release: commit/push pending source, `sw.js`,
  vocabulary and the main-site publish.
- **`updaty2`** — level 1 + risa, ama, liberada and lowai.
- **`updaty3`** — levels 1–2 + the distro packages: `flove-localhost.zip` and the
  APK/AAB (the latter via `updaty-apk`).
- Quick publish and polishing are separate categories, not `updaty` levels.

## Sources

Source history is owned by `development/plans/`; this page holds the accepted facts.

