> Moved verbatim from `development/wiki/work/pendings.md` on 2026-11-23.
> Live owner: [`work/pendings.md`](../../../work/pendings.md).

## Resolved (archived)

### Sesión 2026-11-14/15 — campos, retrato, autosuficiencia (cerrados)
- **FIELDS01** ~~Extracción completa del modelo de campos~~ → ✅ Hecho: 51 manifests `flove-fields/1` embebidos + `routing.json` regenerado (`extract-fields.py --check`); Puzzy launcher cerrado (44 campos, era el último `partial`).
- **PORTRAIT01** ~~Protocolo `flove-portrait/1` solo en Souls~~ → ✅ Hecho: adaptadores en Souls, Goddy, Realy, Inventary, MyFamily, PracSys, Keys, Crafty, Worthing, Lovy y Puzzy; `tools/dev/checks/check-portrait-protocol.py` pasa en los 48.
- **SELF01** ~~Decidir si el código compartido rompe la autosuficiencia~~ → ✅ Hecho: el bloque común (`floveStore`/`floveFields`/`flovePort`) va inline en cada app; `addons/` es copia de referencia, nunca se carga.
- **TIER01** ~~Tiers en el trunk~~ → ✅ Decidido: fuera del trunk; los variantes mini→super quedan como demo en `apps/blogy/`, `apps/economy/dealy/`, `apps/language/puzzy/keys/` y `apps/appy/` (ver `plans/2026-11-14-app-tier-planned.md`).
- **DEADCss01** ~~CSS muerto acumulado~~ → ✅ Hecho: poda en Fivy, Raty y Socy, y datos en Dealy/Raty/Blogy/Fivy/Souls.
- **A11Y01** ~~Auditoría de accesibilidad~~ → ✅ Hecho (2026-11-15): `lang` en 986 spans, `<main>` en 16 apps, 37 `<h1>` ocultos, `prefers-reduced-motion` en las 7 que faltaban, 60 enlaces `href="#"` → botones accesibles, 151 controles con nombre invisible, foco/teclado en widgets, targets de 40 px en táctil. Puerta estática: `tools/dev/checks/check-a11y.py`.
- **FONTS01** ~~Fuentes e iconos externos~~ → ✅ Hecho (2026-11-15): **todas** las páginas (31) con `@font-face` + woff2 latin inline (+3,5 MB) y **FontAwesome subdividido por app** (4,5–63,6 KB; 146 KB en total, antes 335 KB por app). Se borró `addons/vendor/` completo (4,6 MB) y la línea que lo listaba en `build-flove-zip.sh` — el zip abortaba porque la carpeta no estaba en git. De paso: el `fa-solid-900.woff2` estaba corrupto (brotli inválido) y el navegador caía al TTF de 298 KB; los subsets se generan desde los TTF. El kit reutilizable vive en `tools/dev/assets/fa/` (104 KB: mapa de 2116 iconos + unión de los usados) con `tools/dev/build/fa-subset.py` (`--check` sin dependencias, `--apply` con fonttools, auto-extend: un icono nuevo = una descarga y queda en caché).
- **EXPORTY01** ~~Contrato de export sin capa de protocolo~~ → ✅ Hecho: `skills/exporty/SKILL.md` + `references/export-contract.md` definen el contrato extractivo Solo ↔ Appy ↔ `routing.json`.

> Merged 2026-08-01 from `pending-questions.md` (deleted). All resolved
> questions live in the plans that made them; next milestone is the JSON distro
> (routing.json + metadata + trusty cleanup + app links).

**Where resolved questions are documented:**
- `browsy/spec.md` (BSP requirements and current decisions)
- `plans/central-backend.md` (CB01-CB40, CB_S01-CB_S10, CA01-CA03)
- `plans/2026-11-17-appy-authy-mynet.md` (Authy/MyNet)
- `plans/conflicts.md` (conflict resolutions)
- `backend.md` §10 (CC01)

**Standardisation candidates (2026-06-12 spec §6 — "still open") → all resolved:**

Portado desde `~/Documents/context` (eliminado 2026-07-31). Los cuatro
candidatos que quedaban "open" ya están estandarizados en `standards/`:

- **Color · tokens · theming** → `standards/contract.md` §2 (token discipline,
  surface palette light/dark) + `standards/frontend.md` §13.14 (contrast · theme
  switcher `flove:theme`) + §13.16 (CSS pattern catalog, tiered CSS imports,
  stacking/panel tokens).
- **Surfaces axis (2D → 3D/AR/VR)** → `standards/frontend.md` §13.11.
- **Onboarding paso-a-paso per tier** → `standards/frontend.md` §13.6.
- **Forms-in-iframe (newlabeler · newwizard · newlanguage · newsound)** →
  `standards/frontend.md` §13.3.
