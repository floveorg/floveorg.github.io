---
name: updaty
description: >-
  Run flove's advanced release workflow only: heavy commit/push and main-site
  publish, all repos, and distro packages (zip + APK). Use for /updaty,
  /updaty1–/updaty3, "heavy release", "all repos", "full release", "rebuild
  zip", "rebuild apk".
category: utility
---

# updaty — advanced release workflow

```text
data/ai/skills/
├─ README.md · CONFIG.md · skills.md
├─ optimizy/SKILL.md                   level orchestrator
├─ jsony/SKILL.md · jsony/export-surface.md
├─ validaty/SKILL.md · updaty/SKILL.md  ★ YOU
└─ updaty/heavy.md                ✗    merged into updaty/SKILL.md
See also: ↑ data/content/json.md · → frontend.md#1318 · → ../../../../../../contract.md#the-floor
```

Only advanced updating: heavy source publication, all repositories and distro
packages. The former gate / commit-only / publish-main steps are archived here;
polishing and quick publishing move to separate categories later.

## Category

`utility`. Follow [Category guidance → utility](https://flove.org/development/standards/data/ai/skills/utility.md#utility-controlled-execution-and-release):
gates before mutation, secrets by location, explicit scope/confirmation, report
outcome and next level.

## Depth

`/updatyN` runs levels 1 → N and stops; default `/updaty` = 1. Levels are
cumulative across 1–3.

1. **Heavy publish** — commit and push every pending source path, sync
   vocabulary and `sw.js`, local/Gitea GC, then publish the changed paths on
   the main site.
2. **All repos** — level 1 + risa, ama, liberada and lowai.
3. **Distro packages** — levels 1–2 + rebuild and publish `flove-localhost.zip`
   and the Android APK/AAB.

Auto-pick: no qualifier → 1; "all repos" or "full release" → 2; "zip", "apk",
"packages" or "distro" → 3. A dirty tree is handled at level 1, which commits
the pending paths; a *moving* tree or an unclear source set → STOP. Report the
level used and the next one; after a stop, "sigue" means the next level.
Next-level proposal: bullet **Pros**, **Cons**, **Redundancy**, **Effort vs
result**; show cons even when they outnumber pros.

## Actions by level

### 1. Heavy publish
- Read the PAT from `~/agents/token-github-flove.md`; absent or placeholder →
  STOP. Never print it.
- Show `git log --oneline -3` and `git status -sb`. Dirty
  `projects/liberada/ama`, `liberada.net` and `risa` are expected — their
  scripts publish the working tree; any other dirty submodule → decision.
  Verify the level-2 tokens and the level-3 `bubblewrap`/keystore now.
- Run the read-only gates: `bash tools/apps/v1/check-distro.sh` (hard errors →
  STOP); if `apps/` or manifests changed, `python3 tools/dev/checks/jsony.py`;
  if `milestones.json` or the Work block changed,
  `python3 tools/dev/tasks/build-common.py --build` then `--check`;
  `tasks-moves.json` present → STOP, apply the reviewed moves first with
  `python3 tools/dev/tasks/build-work-tracker.py --apply-moves`; if
  vocabulary/routing changed, `python3 tools/dev/checks/texty-drift.py`; if
  HTML changed, `python3 tools/dev/checks/validaty-static.py`.
- **Pending source:** list every pending path and ask for the owner's go-ahead
  (AGENTS 9.3). On a yes, stage only those named paths (never `-A`; no keystore
  or package artifacts in this commit) and commit. Then `git fetch origin`;
  if `origin/main` has commits local `main` lacks, `merge --ff-only`; a
  non-fast-forward → STOP; `git push origin main`.
- **Vocabulary.** Refresh `development/standards/vocabulary.html` from the
  latest slot texts (titles, taglines, entry labels, about bodies); commit
  `Sync vocabulary index (updaty1)`. No Whole/Data-depth sync: those generators
  and their `worldview.md` / `backend.md` chapters were archived (N16,
  2026-11-21). `python3 tools/dev/skilly.py` runs on demand; sync the skills map
  in `README.md` when it does.
- **Service worker.** `node tools/apps/v1/build-sw.mjs` — the only place `sw.js`
  is refreshed; commit it if changed.
- **GC.** `git gc --prune=now` locally before the push; report
  `git count-objects -vH`. Gitea Admin → Repositories → `marc/flove` → Git GC
  (or wait for `cron.git_gc_repos`) after the push; never raw `git gc` on the
  live bare repo (`/data/git/repositories/marc/flove.git`) while Gitea serves.
  GC drops prune-packable objects, not reachable zip blobs; report
  before/after.
- **Publish main.** `tools/dev/publish/publish-web-files.sh` once with the
  changed paths (source since the last `Flove-Source`, `sw.js`, vocabulary
  index); never the full tree. `publish-web.sh` is only for a full resync.
  Report the GitHub SHA/subject; Pages takes ~1 min.

### 2. All repos
- Complete level 1.
- `bash tools/dev/publish/publish.sh risa`, `publish.sh ama`,
  `publish.sh liberada`, `bash projects/lowai/publish-lowai.sh`. Each clones
  its target, rsyncs the working tree and force-pushes; idempotent, prints
  "sin cambios que publicar" when unchanged. Never commit inside the three
  submodules. A missing target token → STOP. No APK here.

### 3. Distro packages
- Complete levels 1–2, so the zip builds from committed HEAD.
- **Zip.** `bash tools/apps/v1/build-flove-zip.sh`; a build failure → STOP.
  Package: a path-preserving subset under `flove-localhost/` — `index.html`,
  `apps/`, shared images, `tools/` (`start.html`, `manifest.webmanifest`, icon,
  `routing.json`, `devices.json`), `docs/` (without `docs/docs-files/`),
  `community/`, root `sw.js`; no audio, no `flove-apk/`, no rewritten hrefs.
  Anything else or a flattened tree → STOP. Confirm the `git archive` pathspec
  includes `community/` and
  `unzip -Z1 tools/apps/v1/flove-localhost.zip | grep -q community/index.html`
  before publishing. The zip is untracked (`.gitignore` + `git rm --cached`);
  `publish-web-files.sh` copies the latest local build so the site holds one
  zip, not a 12 MB blob per release — old zips stay in history (only a rewrite
  removes them). Optionally upload it as a Gitea release asset or R2.
  Verify `sw.js` still precaches what the zip ships.
- **APK.** Follow [`updaty-apk`](https://flove.org/development/standards/data/ai/skills/updaty-apk/SKILL.md):
  read the token, show the TWA version and ask before incrementing, rebuild
  with `bubblewrap update`, create the GitHub Release with the AAB (or the API
  fallback), report the URL and version. The wrapper loads flove.org live, so
  content updates need no new APK.
- Never commit the keystore, the `.apk`, the `.aab` or the zip.

## Preconditions

- Repo `~/Documents/flove`, branch `main`, remote `github` →
  `https://github.com/floveorg/floveorg.github.io.git`.
- Tokens by target — name the file, never the value: main
  `~/agents/token-github-flove.md`; risa `…-risa.md`; ama `…-ama.md`;
  liberada `…-liberada.md`; lowai `…-lowai.md`; APK reuses the main token.
  A missing token for a requested target → STOP, not a skip.
- Level 3 also needs `bubblewrap` and
  `tools/apps/v1/flove-apk/android.keystore`. The pending work is listed for
  the owner's go-ahead at level 1.

## Guardrails

- **Never print a PAT**; mask it in echoed commands and URLs.
- **No commit or push without the owner's go-ahead** (AGENTS 9.3): list the
  paths first; stage no more than those paths, never `-A`.
- `sw.js` is refreshed **only at updaty1** (AGENTS 9.2); heavy artifacts are
  committed only after their level-1 rebuild. The zip, `.apk`, `.aab` and
  keystore are never committed.
- Never publish on a hard gate failure; the main site goes through
  `publish-web-files.sh` (incremental) or `publish-web.sh` (full resync),
  never a whole-tree push to GitHub.
- Subdomains only at level 2; distro packages only at level 3.
- This publishes to the open internet: flag secrets or private data first.

## Personal overrides

See [CONFIG.md](https://flove.org/development/standards/skills/CONFIG.md) for overrides.

Standing rules: [standing rules](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01).
