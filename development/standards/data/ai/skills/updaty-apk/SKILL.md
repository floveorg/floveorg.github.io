---
name: updaty-apk
description: >-
  Rebuild and publish flove's Android TWA app (APK/AAB) to GitHub Releases. The
  wrapper loads flove.org live, so rebuild only when manifest settings, icons,
  colours or version change. Use for "updaty-apk", "recompile apk", "subir apk".
category: utility
---

# updaty-apk — rebuild & publish the flove TWA

```text
data/ai/skills/
├─ README.md · CONFIG.md · skills.md
├─ optimizy/SKILL.md                   level orchestrator
├─ jsony/SKILL.md · jsony/export-surface.md
├─ validaty/SKILL.md · updaty/SKILL.md
└─ optimizy/levels-detail.md      ✗    merged into optimizy/SKILL.md
├─ data/ai/skills/updaty-apk/SKILL.md  ★ YOU
See also: ↑ data/content/json.md · → frontend.md#1318 · → ../../../../../../contract.md#the-floor
```

The flove Android app is a **TWA (Trusted Web Activity)** wrapping `flove.org`,
at `~/Documents/flove/tools/apps/v1/flove-apk/`. It loads the live site, so content
updates by itself — rebuild only when the **manifest** changes (icons, colours,
start URL, version) or to force a Play Store update. A feature milestone that
bumps the version is such a case.

## Category

`utility`. Follow [Category guidance → utility](https://flove.org/development/standards/data/ai/skills/utility.md#utility-controlled-execution-and-release): gates before build/publish, secrets by location, explicit confirmation for externally visible release steps.

## Preconditions

- `bubblewrap` installed (`which bubblewrap`).
- `~/Documents/flove/tools/apps/v1/flove-apk/` holds `twa-manifest.json` and
  `android.keystore`.
- GitHub token in `~/agents/token-github-flove.md`; `gh` CLI or curl.

## Procedure

1. **Read the token** from `~/agents/token-github-flove.md`. Absent → STOP.

2. **Check the version** in
   `~/Documents/flove/tools/apps/v1/flove-apk/twa/twa-manifest.json`
   (`grep -E "appVersion" …`). Show it and ask whether to increment.

3. **Rebuild** if the manifest changed:
   ```bash
   cd ~/Documents/flove/tools/apps/v1/flove-apk/twa
   bubblewrap update     # bubblewrap build on a first run
   ```
   Build failure → STOP and report.

4. **Create the GitHub release** with the AAB:
   ```bash
   gh release create v<VERSION> ~/Documents/flove/tools/apps/v1/flove-apk/flove.aab \
     --repo floveorg/floveorg.github.io \
     --title "flove v<VERSION>" \
     --notes "TWA app (Android) — wraps flove.org"
   ```
   Without `gh`, POST to
   `https://api.github.com/repos/floveorg/floveorg.github.io/releases` with a
   bearer token and `{"tag_name":"v<VERSION>","name":"…","body":"…"}`, then upload
   the AAB as a release asset.

5. **Report** the release URL, the version, and that users download from GitHub
   Releases.

## Versioning

- Name `FloveAndroidYY-M` (e.g. `FloveAndroid26-7`).
- `appVersionName` matches the `YY-M` part ("26-7").
- `appVersionCode` is an integer that **must increment** for the Play Store.
- Tag format `FloveAndroid<YY-M>`.

## Files

| Path | Role |
|---|---|
| `tools/apps/v1/flove-apk/twa/twa-manifest.json` | TWA config (host, colours, version) |
| `tools/apps/v1/flove-apk/android.keystore` | signing key — **never commit** |
| `tools/apps/v1/flove-apk/flove.aab` | built bundle, uploaded to releases |
| `tools/apps/v1/flove-apk/twa/app-release-signed.apk` | signed APK, alternative distribution |

## Guardrails

- **Never commit** the keystore or the APK/`.aab` to the flove repo.
- **Never print** the GitHub token.
- Play Store distribution takes the `.aab`, not the `.apk`.

## Personal overrides

See [CONFIG.md](https://flove.org/development/standards/skills/CONFIG.md) for the override routes and keys.

Standing rules: [standing rules](https://flove.org/development/standards/data/ai/skills/skills.md#skill-skills-01).