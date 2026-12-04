<!-- Sidebar links use explicit #/ routes so docsify does not resolve them
     against the current page: with relativePath: true a raw sidebar link
     plans/plans.md became #/plans/plans/plans while already on that page. -->
- <a href="#/../AGENTS">Design contract (agents)</a>
- <a href="#/../INDEX">Wiki index</a>

- **Topic pages**
  - <a href="#/plans/plans">Plan</a>
  - <a href="#/tasks/tasks">Work</a>
  - <a href="#/backend/scripts/scripts">Scripts</a>
  - <a href="#/backend/systems/systems">Systems</a>
  - <a href="#/backend/mynet/mynet">MyNet</a>
  - <a href="#/backend/storage/storage">Storage</a>
  - <a href="#/frontend/apps/apps">Apps</a>
  - <a href="#/frontend/accessibility/accessibility">Accessibility</a>
  - <a href="#/frontend/experience/experience">Experience</a>
  - <a href="#/data/ai/models/models">Models</a>
  - <a href="#/data/ai/skills/skills">Skills</a>
    - <a href="#/data/ai/skills/maintenance">Sys / maintenance</a>
    - <a href="#/data/ai/skills/authoring">Authoring</a>
    - <a href="#/data/ai/skills/planning">Planning</a>
    - <a href="#/data/ai/skills/utility">Utility</a>
  - <a href="#/data/ai/flows/flows">Flows</a>
  - <a href="#/frontend/frontend?id=1320-data-depth-levels">MDS</a>
  - <a href="#/data/content/json">JSON</a>
  - <a href="#/data/schemas/schemas">Schemas</a>
  - <a href="#/community/community">Community</a>
  - <a href="#/community/guide/guide">Docs</a>
  - <a href="#/community/feedback/feedback">Feedback</a>
  - <a href="#/community/language/language">Language</a>
  - <a href="#/community/channels/channels">Channels</a>

- **Standing books**
  - <a href="#/../../README">Standards — readme</a>
  - <a href="#/../../contract">The contract</a>
  - <a href="#/data/schemas/puzzy">Puzzy</a>
  - <a href="#/frontend/frontend">Frontend</a>
  - <a href="#/frontend/frontend?id=138-counters">· Counters</a>
  - <a href="#/frontend/frontend?id=flove-publish-to-appy-1315">· Publish</a>
  - <a href="#/frontend/summary">· Summary</a>
  - <a href="#/frontend/frontend?id=1312-export-share-contract-summary-model-portrait-json">· Export (§13.12)</a>
  - <a href="#/frontend/frontend?id=routing-colours-optimisation-and-future-databases">· Routing colours / DB</a>
  - <a href="#/data/ai/skills/README">Skills library</a>
  - <a href="#/data/ai/skills/skills?id=skill-skills-01">Standing rules</a>
  - <a href="#/backend/database/risaliberada/risaliberada">Risa / Liberada</a>
  - <a href="#/vocabulary">Vocabulary</a>
  - <a href="vocabulary.html">Vocabulary matrix · interactive tool</a>

- **Plans**
  - <a href="#/../INDEX?id=4-plans-19">Plans map</a>
  - <a href="#/../plans/conflicts">Conflicts</a>

- **Archive**
  - <a href="#/../archive/README">Opaque pre-cutover archive</a>

<a id="link-validation"></a>
## Relative-link validation

`python3 tools/dev/checks/check-links.py --check` fails broken relative links and
dead anchors in live docs; external URLs are skipped. This is the only link
policy for the standards book.
