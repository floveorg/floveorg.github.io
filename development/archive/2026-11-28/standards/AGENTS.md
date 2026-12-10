# flove — agent context

**Working directory:** Always `/home/kdeneon/Documents/flove` — never other flove
folders (e.g. `flove-apk`).

<a id="work-style-rules"></a>

## How to work with me

2. Propiedad
   2.1 Buscar el dueño del hecho antes de crear un doc o sección
3. Estándares y skills
   3.1 El estándar lleva el detalle
   3.2 La skill lo referencia
   3.3 Nombres canónicos → [`vocabulary.html#agents`](https://flove.org/development/standards/vocabulary.html#agents): el área de pie de la vista Dev, alimentada por los feeds canónicos de la página; no sinónimos
4. Niveles
   4.1 `<skill>N` = 1 → N, acumulativos, para en N
   4.2 Sin número → el default documentado de cada skill; N corre 1→N
   4.3 Separar mínimo / función / craft
5. Tablas
   5.1 Una tabla vive en su fuente
   5.2 Si otra doc la necesita, exportarla; no reescribirla (contrato: https://flove.org/development/standards/frontend/apps/apps.md#app-types)
   5.3 Archived → the child plan's Sources section.
10. Scripts
   10.1 `tools/` = generalistas
   10.2 `tools/dev/` = específicos + el procedimiento de release (`publish-web.sh`); `check-distro.sh` vive en `tools/apps/v1/`

<a id="procedures"></a>

## Procedures

PROC-04 lives here. PROC-01–03 and PROC-05–10 live in
[`development/AGENTS.md#2-procedures`](https://flove.org/development/AGENTS.md#2-procedures). Index:
[`AGENTS.md#proc-map`](https://flove.org/AGENTS.md#proc-map).

<a id="proc-04"></a>

### PROC-04 — Export
- Checker: jsony
- Standard: https://flove.org/development/standards/frontend/frontend.md#1312-export-share-contract-summary-model-portrait-json
- Definition of done: jsony round-trip returns identical rows from JSON to HTML card to import.
- Advice: Save, share and import must return the same portrait.
- Inputs: flove-portrait/1 JSON and the HTML card
- Outputs: the same portrait after save, share and import
- Gates: jsony: round-trip returns identical rows
