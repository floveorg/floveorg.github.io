# tools/ — build, docs and development lanes

This folder is not one thing. It has three lanes with different lifetimes. Read
this before moving a script: almost every path here is referenced by a gate, a
generator or a plan file.

## Lanes

| Path | Lane | What lives here |
|---|---|---|
| `apps/` | distro v1 | `routing.json`, `routing-index.json` (flat), and `v1/` with every builder, the shared `routing_paths.py` / `fields_manifest.py` helpers used by builders and gates, the `check-distro.sh` gate and the shipped `flove-localhost.zip` and `flove-apk/`. `v2/` is an empty placeholder. |
| `docs/` | docs editor | `docsify-edit/` plugin, `serve_edit.py`, `test_serve_edit.py`, and `vendor/` with the published docsify/turndown assets loaded by `development/standards/index.html` and the `addons/docsify-edit/` demo. Editing UX only — not the wiki register. |
| `dev/` | development | `assets/` (runtime data/icons), `checks/` (app + register gates, harnesses, axe vendor), `build/` (content builders), `puzzy/` (project data + demo builder), `tasks/` (register builders, tracker + tasky), `publish/` (release scripts). Shared helpers (`skilly.py`, `backy.sh`, `narraty.sh`) stay at the root of `dev/`; the music generator lives in `assets/mkmusic.py`. |
| root | cross-cutting | this index and the gitignored `jsony-*.json` / `jsony-state.json` state. The single distro gate lives in `apps/v1/`. |

`apps/` means **builders and the distro gate for the v1 no-DB distro only**. Runtime data that the
site reads is under `dev/assets/`; app QA gates are under `dev/checks/`; content
builders are under `dev/build/`. The register is `development/tasks/`, not `docs/`; its builders live in `dev/tasks/` and its gates in `dev/checks/`.

## Canonical commands

```bash
# apps / distro
python3 tools/apps/v1/extract-fields.py --check
python3 tools/apps/v1/build-routing-index.py --check
node tools/apps/v1/build-sw.mjs --check
node tools/apps/v1/build-aliases.mjs
bash tools/apps/v1/build-flove-zip.sh

# app gates
python3 tools/dev/checks/check-routing.py       # routing + catalogue metadata
python3 tools/dev/checks/jsony.py --no-write
python3 tools/dev/checks/validaty-static.py --quiet
# browser passes, on demand:
python3 tools/dev/checks/validaty-browser.py --axe --md report.md
python3 tools/dev/checks/validaty-browser.py --keyboard

# wiki / register
python3 tools/dev/checks/check-doc-paths.py
python3 tools/dev/checks/page-inventory.py --check
python3 tools/dev/checks/check-archived-paths.py --check
python3 tools/dev/checks/check-links.py --check
python3 tools/dev/checks/check-docs-manifest.py --check

# work block
python3 tools/dev/tasks/build-work-tracker.py --check
python3 tools/dev/tasks/build-common.py --check  # register + narrative counts

# one command for everything (apps + docs + dev)
bash tools/apps/v1/check-distro.sh
```

## Regeneration order

After changing routing or app locations, regenerate in this order:

1. `python3 tools/apps/v1/build-routing-index.py`
2. `node tools/apps/v1/build-sw.mjs`
3. `node tools/apps/v1/build-aliases.mjs`
4. `python3 tools/dev/tasks/build-work-tracker.py --build`
5. `python3 tools/dev/tasks/build-common.py --build`


Never hand-edit the generated outputs: `404.html`, `sw.js`, `routing-index.json`,
`development/index.html`, `development/tasks/common.json`.

## Guardrails

- `tools/apps/v1/flove-apk/android.keystore` is a private key. It stays out of
  every publish and out of the downloadable zip.
- `jsony-pending.*` and `jsony-state.json` are generated and gitignored.
- There are three unrelated `vendor/` dirs. `docs/vendor/` holds the published
  docsify/turndown assets; `dev/checks/vendor/` holds `axe.min.js` for the a11y
  harness; `docs/docsify-edit/vendor/` holds the plugin's source copies. Do not
  merge them.
- To update the built editor plugin, run `tools/docs/docsify-edit/build.sh`. To
  refresh the standalone demo, run `build-demo.sh` in the same folder.
- Provenance: `register-path-inventory*.json` is regenerated from the live
  register since 2026-11-25 (D-09 superseded); `archive/old/` and every
  `owner_origin` field keep historical paths even when
  a live link moves. Migration artifacts moved to
  `~/Documents/backs/Flove-migration-2026-11-25/` on 2026-11-25; no live gate
  reads them.
