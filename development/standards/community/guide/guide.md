<!-- CONTEXT:BEGIN
schema: flove-page/1
id: community/guide
path: development/standards/community/guide/guide.md
trunk: community
topic: docs
kind: topic
status: stable
html_place: ["#md-sources"]
owns: ["Docs navigation", "privacy-first docs"]
updated: 2026-11-21
read_next: ["#access-convention","#onboarding-copy","#wiki-review","#community-framework","#community-doc-plan"]
CONTEXT:END -->

# Docs

```text
community/
├─ guide/guide.md · language/language.md  ★ YOU
└─ channels/channels.md · feedback/feedback.md
See also: ↑ ../../../../README.md · → frontend/experience/experience.md
```


<a id="access-convention"></a>
## ACCESS / COM / IDEA convention

> Owner: docs. A prefix names the destination and owner; a new proposal can be
> filed without asking, and promotion to a decision is explicit.

<a id="onboarding-copy"></a>
## Onboarding copy

> Owner: docs/experience. The 30-app onboarding copy is published once in
> `plans/frontend/experience.md#app-blocks`; this page links, never duplicates.

<a id="wiki-review"></a>
## Wiki review

> Owner: docs. Every live MD names an owner and a last-reviewed date; archived
> pages are explicit.

<a id="community-framework"></a>
## Community and channels framework

> Owner: docs. Every community doc is marked live or historical with one
> navigation home.

<a id="community-doc-plan"></a>
## Community documentation plan

> Owner: docs. Every live debate doc has one authority line in the community
> index.

## Questy-generated documentation

Questy can create the documentation skeleton for another project:

- `docs/`, `plans/`, `standards/` folders;
- `pendings.md`, `conflicts.md`, `proposals.md`, `archive.md`;
- `agents.md`, `.gitignore`, `.github/`, `docs/adr/` and `scripts/` when the
  matching addon is selected.

Rules: `SKILL.md` is the single source of truth and the HTML form must match it;
presets override doc-roots and extra files, never the reverse; extra files are
not read unless the addon that creates them is selected; missing doc-roots are
skipped with one warning, not an error.

## Sources

Source history is owned by `development/plans/`; this page holds the accepted facts.

