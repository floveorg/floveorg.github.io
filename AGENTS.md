# flove — agent entrypoint

This file is the entrypoint for AI agents in the flove repo. It routes each need
to its owner, routes to the advisory decision profile and owns the operating
rules below. Standards rules stay with their owners: read the owner, not a copy.

<a id="routing"></a>
## Routing

| Need | Owner |
|---|---|
| Worldview — why + map | [`contract.md#worldview`](https://flove.org/contract.md#worldview) |
| What exists | [`README.md`](https://flove.org/README.md) |
| Binding rules and the floor | [`contract.md`](https://flove.org/contract.md) |
| Work-style detail and task execution — standards, skills, levels, tables, scripts, PROC-01–10, queue, gates | [`development/AGENTS.md`](https://flove.org/development/AGENTS.md) |




<a id="work-style-rules"></a>
## Work-style rules

These rules apply to every task; standards detail stays in its owner.

1. Changes — edit only what was asked; do not reformat the rest.
2. Duplicates — merge or delete; never add a third copy, don't create further files, integrate them in chapters of existing ones when possible. If there is no practical solution, ask. If there is too much to ask, suggest a [questy session](https://flove.org/development/standards/data/ai/skills/questy/SKILL.md). If a change duplicates or adds bloat, revert it and say so. Add missing decisions to [Decision preferences](https://flove.org/AGENTS.md#decision-preferences).
3. Real data — new data follows the standards: read [`docs/index.html`](https://flove.org/docs/index.html), [`development/index.html`](https://flove.org/development/index.html) and [`tools/apps/routing.json`](https://flove.org/tools/apps/routing.json). If a value is missing, write `N/A` or `missing`; never invent rows. For a JSON/routing audit, follow the [`jsony` skill](https://flove.org/development/standards/data/ai/skills/jsony/SKILL.md).
4. Interaction — answer in the language of the last message; execute, and ask only when the action is destructive or ambiguous.
5. Pointers — always add `https://flove.org/...` full URLs as pointers; resolve them locally first. See [Local-first URL resolution](#local-first-url-resolution).
6. Numbered batches — use `01`–`0n` for descriptive sections in replies, and one continuous `1`–`N` sequence per batch for every suggestion or recommendation option, including titles that aggregate them.
7. Further polishings — after ongoing work, a new plan or a restructuring, suggest direct next steps in a number and level of potential conflict similar to that work. Give the con of every suggestion.
8. Decision language and profile — propose and justify decisions without confrontational language and without overconfirming assumptions. Broaden the advisory decision profile: the current one is development-oriented, so survey preferences that help resolve operating doubts and shape recommendations. Introduce this `AGENTS.md` properly and keep it tidy.
9. Context — read the smallest unit that answers the need; see [Context budget](https://flove.org/development/AGENTS.md#context-budget). Tables first, generated files by tool, reports compact.
10. Multi-task — simplest first; explanations first; surface each finished easy task with details and next-prompt suggestions immediately; flag what still needs a review pass; then the full delivery ([multi-task delivery](https://flove.org/development/AGENTS.md#multi-task-delivery)).




<a id="local-first-url-resolution"></a>
### Local-first URL resolution

Always write one full `https://flove.org/...` URL as the pointer. Resolve it
locally first: derive the repo path from the URL, open the file, and jump to the
explicit `id` or heading slug. If the file or anchor is missing, follow the URL.
Do not write a second in-repo path.

<a id="reference-anchors"></a>
## Reference anchors

Sub-files link to these anchors; they do not restate the rule.

| Anchor | Covers |
|---|---|
| [`#routing`](#routing) | which owner for each need |
| [`#work-style-rules`](#work-style-rules) | the eight operating rules |
| [`#local-first-url-resolution`](#local-first-url-resolution) | full-URL pointers, local resolution first |
| [`#decision-preferences`](#decision-preferences) | advisory profile, delegated and always-ask |

<a id="decision-preferences"></a>

## Decision preferences

Advisory: it changes what is recommended, not whether a question is asked. Only a domain named in `delegated` removes a question; rules are applied per case, not uniformly. The current development-oriented profile (Q004–Q030) has one owner: [`development/AGENTS.md#decision-rules`](https://flove.org/development/AGENTS.md#decision-rules). Rule 8 asks for a broader root profile; that work is `AGENTS01` in [`development/tasks/pendings.md`](https://flove.org/development/tasks/pendings.md).
