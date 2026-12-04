# Archive — frozen historical evidence

This directory is the **restore and evidence copy** for files retired from the
live docs. It has two partitions, each with its own `manifest.json` and
`SHA256SUMS` (schema `flove-archive/1`):

- `old/` — byte-identical to the pre-cutover sources (2026-11-21). Frozen.
- `YYYY-MM-DD/` — dated partitions for material retired later: `2026-11-23/`
  (historical plan blocks), `2026-11-28/` (`standards/AGENTS.md`), `2026-12-03/`
  (apps catalogue working notes).

- Every manifest entry is `status: archived`, `live: false`, `owner: null`.
- Nothing here is an owner. No task, hito, page or gate may use an archived path
  as its live destination.
- The archive is excluded from `wiki.json`, the docs manifest and every content
  gate. Links to it are historical citations only.
- Do not edit files under `old/`. To change a fact, edit its live owner under
  `development/standards/` or `development/wiki/`; the archive stays frozen.
- `check-archive.py --check` verifies every partition. A new dated partition
  needs its own `manifest.json` and `SHA256SUMS` to be verified.

The live owners are the 19 topic pages, the standing books, `wiki/INDEX.md` and
the register under `wiki/work/`.
