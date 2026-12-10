---
status: draft
section: tasks
created: 2026-12-05
also: [development/plans/debates/2026-12-05-sdd-export-analysis.md]
---

> **External reference — not a flove standard.** Moved from `/home/kdeneon/Desktop/export.md` on 2026-12-05. The portable analysis and the 10% kept for flove live in [2026-12-05-sdd-export-analysis.md](./2026-12-05-sdd-export-analysis.md). The original document follows; the two template placeholder links in §12.5 were rendered as inline code so the local link gate does not treat them as real targets. Its Apache-2.0 licence and attribution are at the end.

# SDD exportable — especificación, prueba y evidencia

> **Versión:** 1.0 · **Fecha:** 2026-12-05
> **Origen:** sistema SDD de `intelHD IA` / `ihengine`.
> **Naturaleza:** documento autónomo y agnóstico. Se copia a otro repositorio y
> se adaptan los parámetros marcados como `«…»`. No depende del código ni de los
> modelos del proyecto de origen.

---

## 0. Qué es esto y cómo usarlo

Este documento empaqueta la forma de trabajar del proyecto de origen: una **SDD
(Spec-Driven Development) basada en evidencia**, con tres pilares inseparables:

| Pilar | Pregunta que responde | Artefactos |
|---|---|---|
| **Documentación** | ¿Qué se va a construir y por qué? | SDD, estado actual, índice, decisiones |
| **Prueba** | ¿Cómo sabemos que es correcto? | Tests, gates, tolerancias, protocolos |
| **Evidencia** | ¿Cómo lo demostramos y lo reproducimos? | Config congelada, JSON, logs, hashes, informes |

La regla que manda sobre todas:

> **La trazabilidad manda sobre la optimización. Un número sin campaña pareada,
> gate de calidad y condiciones declaradas no es un resultado: es una anécdota.**

### Uso en cinco pasos

1. Copia este archivo a la raíz del proyecto destino.
2. Crea la estructura de la §3 (`docs/`, `configs/`, `schemas/`, `workspace/`).
3. Sustituye los `«marcadores»` por el dominio, los comandos y los umbrales.
4. Usa las plantillas de la §12 para la primera iniciativa.
5. Ejecuta el checklist de exportación de la §13 antes de considerar la SDD
   operativa.

### Qué **no** es

- No es un proceso burocrático para escribir documentos antes de programar.
- No es una plantilla de README.
- No es una promesa de rendimiento: es un sistema para **no engañarse**.

---

## 1. Principios rectores (la constitución)

Estos diez principios son normativos. Si una práctica los contradice, la
práctica se cambia, no el principio.

1. **Trazabilidad sobre optimización.** Cada afirmación debe poder rastrearse a
   un artefacto, un comando y un hash.
2. **La calidad bloquea la promoción.** Primero correctitud; después velocidad.
   Un resultado rápido pero incorrecto es un fallo, no un avance.
3. **Una variable por campaña.** Para atribuir una mejora, cambia una sola cosa
   entre control y candidato.
4. **Ratios pareados, no absolutos.** Los tok/s de sesiones distintas no se
   comparan. Se compara el cociente candidato/control **dentro del mismo par**.
5. **Estado ≠ validez.** `completed` no significa `valid`. Un proceso con código
   de salida 0 puede ser inválido si el backend efectivo no era el pedido.
6. **`null` con motivo.** La telemetría ausente se escribe como `null` y su
   causa; nunca como cero.
7. **Los fallos se preservan.** Timeouts, cuelgues y regresiones se archivan como
   resultados. No se borran ni se reintentan en silencio.
8. **Sin reproducibilidad no hay afirmación.** Modelo, binario, entorno,
   configuración y comandos quedan registrados con hashes.
9. **La promoción es explícita y reversible.** Toda mejora entra con un control
   seleccionable en el mismo binario y un criterio de reversión.
10. **Una sola verdad canónica.** El estado actual vive en un documento; el resto
    es histórico fechado y marcado como tal.

### Corolarios operativos

- Un *smoke* de 20 s no es una mejora sostenida.
- Un benchmark con perfilador activo no sirve para promocionar tok/s.
- Un kernel a 38 GFLOPS no vale si el modelo completo no gana.
- Una salida plausible sin PPL, KL y logits no es calidad.
- Elegir GPU y caer a CPU sin registrarlo es un fallo de validez.

---

## 2. Arquitectura documental: la SDD como sistema

La SDD no es un archivo; es una **cadena de artefactos con niveles y gates**.

```mermaid
flowchart TD
    A[L0 Constitución SDD] --> B[L1 SDD de iniciativa]
    B --> C[L2 Plan congelado / campaña]
    C --> D[L3 Ficha de experimento]
    D --> E[L4 Ejecución y evidencia cruda]
    E --> F[L5 Gate de calidad y rendimiento]
    F --> G{¿Promociona?}
    G -- No --> H[Decisión: rechazado / provisional / bloqueado]
    G -- Sí --> I[Decisión: adoptado]
    H --> J[L6 Estado canónico e índice]
    I --> J
    J --> B
```

### 2.1 Niveles y responsabilidades

| Nivel | Artefacto | Responde a | Se crea | Se congela |
|---|---|---|---|---|
| **L0** | `docs/SDD.md` | ¿Cuáles son las reglas del juego? | Una vez, al inicio | Sí (cambios por decisión) |
| **L1** | `docs/sdd/<iniciativa>.md` | ¿Qué vamos a construir y con qué contratos? | Antes de implementar | Sí (versión fechada) |
| **L2** | `configs/<campana>.yaml` | ¿Cómo se ejecuta y qué se mide? | Antes de ejecutar | Sí (hash del plan) |
| **L3** | `experiments/<id>.md` | ¿Cuál es la hipótesis y el gate? | Antes de ejecutar | Sí |
| **L4** | `workspace/` (crudo) | ¿Qué pasó realmente? | Durante la ejecución | Inmutable |
| **L4b** | `docs/evidence/` (publicable) | ¿Qué demostramos? | Al cerrar la campaña | Inmutable |
| **L5** | `docs/DECISIONS.md` | ¿Qué decidimos y por qué? | Al cerrar la campaña | Añadidura, no reescritura |
| **L6** | `docs/ESTADO_ACTUAL.md` + `docs/INDICE_DOCUMENTACION.md` | ¿Cuál es la foto vigente? | Tras cada cambio relevante | Vivo |

### 2.2 Regla de oro entre niveles

- **L2 no puede contradecir L1.** Si el plan necesita algo que la SDD no
  permite, se actualiza la SDD primero.
- **L4 no se edita a mano.** Si un artefacto crudo es incorrecto, se anota la
  incidencia y se repite la campaña; no se “arregla” el JSON.
- **L5 no se reescribe.** Una decisión nueva se añade con su fecha e ID; si
  invalida una anterior, se enlaza y se marca la anterior como superada.
- **L6 es la única fuente de verdad del estado.** Los README y documentos
  históricos enlazan a L6, no la duplican.

---

## 3. Estructura de repositorio recomendada

```text
«proyecto»/
├── README.md                      # portada: qué es, cómo se ejecuta, enlaces
├── docs/
│   ├── SDD.md                     # L0: constitución y contratos del proyecto
│   ├── ESTADO_ACTUAL.md           # L6: única fuente de verdad vigente
│   ├── INDICE_DOCUMENTACION.md    # L6: mapa y orden de lectura
│   ├── DECISIONS.md               # L5: decisiones D## y desviaciones
│   ├── sdd/
│   │   ├── README.md              # índice de iniciativas
│   │   └── «iniciativa».md        # L1: SDD de una línea de trabajo
│   ├── evidence/
│   │   ├── «campana»-«fecha».md   # resumen publicable
│   │   ├── «campana»-«fecha».json # datos publicables
│   │   └── «campana»-«fecha».html # informe opcional
│   └── archive/                   # documentos históricos con aviso
├── schemas/
│   ├── campaign.schema.json       # validación del plan congelado
│   └── run.schema.json            # validación del resultado por ejecución
├── configs/
│   └── «campana».yaml             # L2: plan declarativo
├── experiments/
│   └── «id».md                    # L3: ficha de hipótesis y gate
├── src/                           # código de producción
├── tests/
│   ├── fixtures/                  # datos congelados de referencia
│   └── ...
├── tools/                         # gates, análisis, adaptadores, empaquetado
├── scripts/                       # automatización de campañas y agregación
├── workspace/                     # datos locales, NO versionado
│   ├── models/                    # GGUF, datasets, etc.
│   ├── corpora/
│   ├── builds/
│   ├── plans/
│   ├── runs/<campaign_id>/<run_id>/
│   └── diagnoses/<campana>/
└── .gitignore                     # ignora workspace/ y artefactos de build
```

### Reglas de la estructura

1. **`workspace/` no se versiona.** Puede pesar cientos de GB. En el repo solo
   vive `.gitkeep`, los esquemas y la evidencia publicable.
2. **Lo publicable se copia a `docs/evidence/`.** Los pesos, binarios y rutas
   privadas no se publican; los hashes y metadatos sí.
3. **Toda campaña tiene un directorio propio.** Nunca se mezclan runs de
   campañas distintas.
4. **Los fixtures son datos versionados.** Permiten ejecutar sin GPU ni modelos.
5. **Cada herramienta es un comando reproducible.** Nada de pasos manuales no
   documentados.

---

## 4. Convenciones de nombres, fechas y unidades

| Elemento | Convención | Ejemplo |
|---|---|---|
| Documento fechado | `TIPO-slug-YYYYMMDD.md` | `baseline-cpu-20261202.md` |
| Evidencia JSON | `<campana>-<YYYYMMDD>.json` | `line2-baseline-1b-20261128.json` |
| Decisión | `D## — Título` | `D60 — Fusión QKV adoptada` |
| Hito | `M#`, `E#-#`, `H#` | `M6`, `E3-5`, `H4c` |
| Experimento | `PREFIJO-##` | `ROOF-01`, `QP-01`, `KVQ-01` |
| Campaña | `cmp-<16 hex>` (hash del plan) | `cmp-f72b3dcfdc8f16e4` |
| Run | UUID o `<campaign>/<case>-<rep>` | — |
| Fecha | ISO 8601 `YYYY-MM-DD` | `2026-12-05` |
| Tokens/s | `tok/s`, una decimal si es absoluto | `12,3 tok/s` |
| Ratio | adimensional, 4 decimales | `1,1933` |
| Memoria | bytes del SI o GiB, indicarlo | `4,82 GB`, `2,07 GiB` |
| Porcentaje | signo explícito y base | `+19,4 %` vs control |

Reglas adicionales:

- Un número absoluto **siempre** lleva condición: modelo, backend, contexto,
  pp/tg, host y fecha.
- Un porcentaje **siempre** dice frente a qué se calcula.
- Los documentos históricos llevan un aviso al inicio y enlazan al estado
  canónico.
- No se publican rutas personales, números de serie, hostnames ni secretos.

---

## 5. Ciclo de vida SDD (fases y gates)

Cada fase tiene entrada, salida y un gate que impide avanzar sin ella.

| Fase | Entrada | Salida | Gate de salida |
|---|---|---|---|
| **F0 · Intención** | Problema, hipótesis, contexto | Ficha de idea (1 página) | El problema es medible y tiene no-objetivos |
| **F1 · SDD** | Ficha de idea | `docs/sdd/<iniciativa>.md` | Contratos, objetivos y criterios de éxito declarados |
| **F2 · Plan** | SDD aprobada | `configs/<campana>.yaml` + plan congelado | Validación de esquema y hash |
| **F3 · Preflight** | Plan congelado | `preflight.json` | Host, GPU, hashes, memoria y sensores OK |
| **F4 · Ejecución** | Preflight OK | Artefactos crudos por run | Runs completos e incluidos según protocolo |
| **F5 · Validación** | Artefactos crudos | Tabla de calidad y rendimiento | Gates aprobados o rechazo explícito |
| **F6 · Evidencia** | Validación | `docs/evidence/*` + resumen | Reproducible desde cero con los comandos |
| **F7 · Decisión** | Evidencia | `D##` en `DECISIONS.md` | Motivo, alcance y reversión declarados |
| **F8 · Promoción** | Decisión | Default nuevo + control | Control seleccionable y sin regresión |
| **F9 · Estado** | Promoción | `ESTADO_ACTUAL.md` + índice | Documento canónico actualizado |

### 5.1 F0 → F1: de la idea a la SDD

Una idea solo entra si responde:

1. ¿Qué problema real resuelve?
2. ¿Cómo se mide la mejora y cómo se mide el daño?
3. ¿Qué **no** se va a hacer?
4. ¿Qué evidencia haría abandonar la idea?
5. ¿Qué se puede reutilizar y con qué licencia?

### 5.2 F2: el plan congelado

Un plan congelado es inmutable y determinista. Contiene como mínimo:

- Identificador y versión del esquema.
- Host/dispositivo requerido y precondiciones.
- Variantes (control y candidato) con su build.
- Modelo(s), hash y licencia.
- Carga de trabajo: pp/tg, contexto, hilos, batch, sampling.
- Repeticiones, calentamiento, orden y semilla.
- Gate de calidad y umbral de rendimiento.
- Telemetría requerida y política térmica.

El identificador de campaña deriva del hash del plan: repetir el mismo plan
reanuda la misma evidencia; cambiar un parámetro efectivo genera otra campaña.

### 5.3 F3: preflight que bloquea

El preflight es un **gate duro**, no un aviso. Debe abortar si:

- No hay el dispositivo pedido o no coincide su identificación.
- El hash del modelo o del binario no coincide.
- Falta un sensor requerido o un runtime aislado.
- El presupuesto de memoria no alcanza para el contexto solicitado.
- Hay otra carga usando la GPU o el host no está en reposo.

Un fallback silencioso a CPU con código 0 se considera **run inválido**.

### 5.4 F4: ejecución pareada

- Control y candidato se ejecutan **en el mismo run**, alternando orden (AB/BA).
- La unidad estadística es el **par**, no cada repetición interna.
- Calentamiento fuera de la ventana medida.
- Un solo trabajo de GPU a la vez.
- Se registra temperatura, frecuencia, carga y memoria cuando existan.

### 5.5 F5 → F9: validar, evidenciar, decidir, promover, actualizar

Los detalles están en las §7–§11. La regla es: **ninguna fase se salta** y
**ningún resultado se promociona sin pasar por F5 y F7**.

---

## 6. La SDD de iniciativa: plantilla normativa

Una SDD de iniciativa (L1) debe contener estas secciones. Las que no apliquen se
declaran explícitamente como «no aplica», no se omiten.

```markdown
# SDD — «Título de la iniciativa»

**Versión:** 0.1 · **Fecha:** YYYY-MM-DD · **Estado:** propuesta | en curso | cerrada
**Base:** «versión/commit del proyecto» · **Ámbito:** «carpeta/subsistema»

## 1. Tesis y decisión
Qué se propone, por qué ahora y qué alternativa se descarta.

## 2. Objetivos medibles
Lista numerada. Cada objetivo incluye métrica, condición y umbral.

## 3. Criterios que NO se aceptan como éxito
Lista explícita de atajos que no cuentan (smoke, perfilador, un solo shape,
salida plausible sin gate, etc.).

## 4. Alcance y no-objetivos
Tabla MVP vs más adelante. Qué queda fuera y por qué.

## 5. Contratos
Interfaces, formatos, compatibilidad, errores tipados y semántica de fallback.
Toda extensión es aditiva salvo decisión explícita.

## 6. Arquitectura y módulos
Diagrama y responsabilidad de cada módulo. Entradas, salidas y errores.

## 7. Secuencia de hitos
Tabla: hito | construcción | prueba para continuar.

## 8. Protocolo de calidad
Tolerancias declaradas antes de ejecutar; oráculos; corpus; gates.

## 9. Protocolo de rendimiento
pp/tg separados, pares, sostenido, memoria, térmica, atribución.

## 10. Presupuesto de memoria
Pesos, activaciones, KV, scratch, caché y pico. Abortar antes de asignar.

## 11. Riesgos y respuesta
Tabla riesgo | probabilidad | impacto | mitigación.

## 12. Licencias y procedencia
Por módulo: propio, enlazado o copiado; commit y licencia.

## 13. Fuentes primarias
Enlaces y commit fijado. No se diseña contra `master` móvil.

## 14. Primera tarea concreta
El primer paso ejecutable, con comandos y criterio de cierre.
```

### 6.1 Reglas de calidad de la SDD

- Los objetivos son **medibles**: número, unidad, condición y umbral.
- Los contratos incluyen **qué pasa cuando algo no se soporta**.
- Las tolerancias se declaran **antes** de mirar los resultados.
- Los no-objetivos son tan importantes como los objetivos.
- La SDD se versiona y fecha; los cambios se justifican.

---

## 7. Prueba: los gates como contrato

### 7.1 Pirámide de pruebas adaptada

| Nivel | Qué valida | Dónde vive | Velocidad | Se ejecuta |
|---|---|---|---|---|
| **Unitario** | Funciones puras, parsers, matemáticas | `tests/` | ms | CI siempre |
| **Fixture/oráculo** | De-cuantización, tokenización, formatos | `tests/fixtures/` | ms–s | CI siempre |
| **Operador/kernel** | Cada operador contra referencia independiente | `tools/*_gate.sh` | s | CI con hardware |
| **Modelo** | Logits, top-1, KL, PPL | `tools/` + motor | min | Manual/CI nocturno |
| **Integración** | CLI, paquete, instalación, backend efectivo | `tests/` | s–min | CI y release |
| **Rendimiento** | pp/tg pareados, sostenido, memoria | Campañas | min–h | Manual, host dedicado |
| **Regresión** | Casos históricos que fallaron | `tests/` + gates | variable | CI siempre |

### 7.2 Dos oráculos, no uno

Para kernels y operadores se exige:

1. Una **referencia independiente simple** (p. ej. NumPy, `long double`, scalar).
2. Un **oráculo externo fijado** (p. ej. una implementación de referencia con
   commit congelado).

Si los dos oráculos no coinciden, se investiga **antes** de evaluar rendimiento.
No se asume igualdad bit a bit entre reducciones en distinto orden.

### 7.3 Matriz de gates

| Gate | Qué compara | Criterio típico | Evidencia |
|---|---|---|---|
| **Tokenización** | IDs de tokens vs referencia | 10/10 secuencias idénticas | JSON de comparación |
| **Operador** | Salida vs oráculo independiente | `max_abs` ≤ tolerancia declarada | Gate por operador |
| **Logits** | Top-1, top-k y KL vs referencia | top-1 alto, KL ≤ umbral | `compare-logits` |
| **Perplejidad** | PPL mismo corpus/chunks | ≤ +1 % frente a control | PPL JSON |
| **Determinismo** | Misma entrada ⇒ misma salida | Hashes idénticos | SHA-256 |
| **Memoria** | RSS/PSS/VRAM | ≤ +5 % o dentro de presupuesto | Telemetría |
| **Rendimiento** | Ratio pareado pp/tg | ≥ +5 % y IC95 > 1,0 | Benchmark |
| **Sostenido** | Ventana de 120/180/300 s | Sin colapso térmico | Serie temporal |
| **Compatibilidad** | Hosts/backend declarados | Todos los centinelas pasan | Matriz |

### 7.4 Reglas de tolerancia

- Las tolerancias se **declaran antes** de ejecutar.
- Se distingue **correctitud exacta** (copias, determinismo) de **correctitud
  aproximada** (cambios de aritmética).
- Para cambios de aritmética: PPL + KL + top-1 + divergencias greedy.
- Un token greedy puede divergir si los dos logits mayores están casi empatados:
  se registra el margen top-1/top-2 como diagnóstico, no se exige igualdad
  exacta como gate único.
- Los valores cercanos a cero tienen tolerancia absoluta declarada.

### 7.5 Códigos de salida (contrato de CLI)

| Código | Significado | Regla |
|---:|---|---|
| `0` | Éxito | Solo si el backend efectivo fue el pedido |
| `1` | Fallo de ejecución | Error real |
| `2` | Configuración inválida | No se ejecutó nada |
| `3` | No soportado | Modelo/tipo/shape no soportado, explícito |
| `4` | Dispositivo no disponible | Sin GPU/ICD/sensor requerido |

Un fallo de GPU **nunca** se convierte en un `0` correcto.

### 7.6 Plantilla de script de gate

```bash
#!/usr/bin/env bash
# tools/gate_<area>.sh — gate reproducible de «área»
set -euo pipefail

: "${MODEL:?define MODEL}"
: "${BUILD:=./build}"
: "${TOLERANCE:=5e-3}"
OUT="${OUT:-/tmp/gate-<area>}"
mkdir -p "$OUT"

echo "[1/4] Tests unitarios"
ctest --test-dir "$BUILD" --output-on-failure

echo "[2/4] Referencia independiente"
"$BUILD"/app check-fixtures --output "$OUT/fixtures.json"

echo "[3/4] Operador contra oráculo"
"$BUILD"/app operator --model "$MODEL" --tolerance "$TOLERANCE" \
  --output "$OUT/operator.json"

echo "[4/4] Determinismo"
"$BUILD"/app run --model "$MODEL" --prompt "deterministic probe" \
  --output "$OUT/run-a.json"
"$BUILD"/app run --model "$MODEL" --prompt "deterministic probe" \
  --output "$OUT/run-b.json"
cmp "$OUT/run-a.json" "$OUT/run-b.json"

echo "GATE OK — evidencia en $OUT"
```

---

## 8. Documentación: cómo mantenerla viva

### 8.1 Tipos de documento

| Tipo | Dueño | Se actualiza | Nunca |
|---|---|---|---|
| **Canónico** (`ESTADO_ACTUAL`) | Mantenedor | En cada cambio relevante | Se duplica en README |
| **Índice** (`INDICE_DOCUMENTACION`) | Mantenedor | Al añadir/mover docs | Se deja obsoleto |
| **SDD** (`docs/sdd/`) | Autor de la iniciativa | Por versión fechada | Se reescribe sin historial |
| **Decisión** (`DECISIONS`) | Quien decide | Añadiendo `D##` | Se borra una decisión |
| **Experimento** (`experiments/`) | Quien experimenta | Al cerrar | Se “arregla” el resultado |
| **Evidencia** (`docs/evidence/`) | Quien ejecuta | Al publicar | Se edita el crudo |
| **Histórico** (`archive/`) | Mantenedor | Nunca | Se enlaza como actual |

### 8.2 Jerarquía de lectura

1. `README.md` — portada, instalación, uso rápido, enlaces.
2. `docs/ESTADO_ACTUAL.md` — qué funciona, qué no, límites y gates.
3. `docs/INDICE_DOCUMENTACION.md` — mapa y orden recomendado.
4. SDD de la iniciativa — diseño y contratos.
5. Evidencia y decisiones — por qué se cree lo que se cree.

### 8.3 Reglas de mantenimiento

| Si cambia… | Actualiza… |
|---|---|
| Host o rendimiento | `ESTADO_ACTUAL.md` + informe de rendimiento |
| Modelo o tipo soportado | matriz de compatibilidad + evidencia |
| Paquete o dependencias | documento de empaquetado + `debian/`/CI |
| Capacidad o límite | README + `ESTADO_ACTUAL.md` |
| Contrato o API | SDD + tests + decisiones |
| Gate o tolerancia | SDD + script + decisión |

### 8.4 Reglas de escritura

- Una afirmación, una fuente. Si no hay evidencia, se dice «no medido».
- Fechas absolutas, no «ayer» ni «recientemente».
- Enlaces relativos y rutas reproducibles.
- Los documentos históricos llevan aviso y enlace al canónico.
- No se copian tablas enteras entre documentos: se enlazan.
- Los fallos se documentan con la misma calidad que los éxitos.

---

## 9. Evidencia: qué guardar y cómo

### 9.1 Dos capas

| Capa | Ubicación | Versionada | Contenido |
|---|---|---|---|
| **Cruda** | `workspace/` | No | Modelos, builds, runs completos, logs, telemetría |
| **Publicable** | `docs/evidence/` | Sí | Resúmenes, JSON agregados, informes HTML, hashes |

La capa cruda es la fuente de verdad técnica; la publicable es la prueba
auditable que viaja con el repositorio.

### 9.2 Conjunto mínimo por ejecución

```text
workspace/runs/<campaign_id>/<run_id>/
├── manifest.json          # identidad, host, build, modelo, variante
├── config.resolved.json   # configuración efectiva (no la solicitada)
├── environment.json       # SO, kernel, driver, runtime, variables
├── argv.json              # comando exacto
├── stdout.log             # salida cruda
├── stderr.log             # errores crudos
├── engine.raw.json        # salida nativa del motor
├── events.jsonl           # timeline / eventos
├── telemetry.csv          # temperatura, frecuencia, memoria, carga
├── result.json            # métricas normalizadas + validez
└── artifact_hashes.json   # SHA-256 de todo lo anterior
```

### 9.3 Campos obligatorios del manifiesto

| Bloque | Campos |
|---|---|
| **Identidad** | `campaign_id`, `run_id`, `case_id`, `variant_id`, `timestamp` |
| **Fuente** | `source_sha256`, `binary_sha256`, `build_id`, `compiler`, `flags` |
| **Modelo** | ruta lógica, SHA-256, arquitectura, tipos de tensor, licencia |
| **Entorno** | SO, kernel, CPU, GPU, driver, runtime, variables relevantes |
| **Carga** | pp, tg, contexto, batch, hilos, sampling, KV, semilla |
| **Validez** | `state`, `validity`, `reason`, `backend_effective`, `fallback_operations` |
| **Calidad** | oráculo, tolerancias, PPL/KL/top-1, corpus |
| **Rendimiento** | pp/tg, mediana, dispersión, ratio, IC95 |
| **Decisión** | veredicto, motivo, alcance, reversión |

### 9.4 Estados y validez (no confundir)

**Estado de ejecución:** `planned`, `preparing`, `warming`, `measuring`,
`completed`, `failed`, `timeout`, `cancelled`, `blocked`, `interrupted`.

**Validez del resultado:** `valid`, `invalid`, `inconclusive`, `not_evaluated`.

Reglas:

- `completed` + `invalid` es un resultado normal y se archiva.
- Un run con fallback no declarado es `invalid`.
- Un run con menos pares de los exigidos es `inconclusive`.
- Un run sin telemetría requerida es `invalid` o `inconclusive` según el gate.

### 9.5 Plantilla de resumen de evidencia

```markdown
# «Campaña» (YYYY-MM-DD)

Hipótesis, host, modelo/hash, backend, carga y protocolo en una frase.
Declarar nivel: `exploratorio` | `provisional` | `confirmado`.

| Variante | Prefill tok/s | Decode tok/s | Ratio pareado | IC95 | Calidad | Memoria |
|---|---:|---:|---:|---|---:|---:|
| control | … | … | — | — | pass | … |
| candidato | … | … | … | … | pass/fail | … |

## Hallazgos
- Qué se observó y qué **no** se puede concluir.

## Decisión
`adoptado` | `provisional` | `rechazado` | `bloqueado`, con motivo y alcance.

## Evidencia
- `docs/evidence/«campana»-«fecha».json`
- `workspace/diagnoses/«campana»/`
- Comandos reproducibles.
```

### 9.6 Reglas de la evidencia

- **Inmutable:** no se edita un artefacto crudo; se añade una nota y se repite.
- **Atómica:** cada archivo se escribe de forma atómica (temporal + rename).
- **Autocontenida:** un tercero debe poder reproducir con los comandos.
- **Sin secretos:** rutas privadas, hostnames y números de serie se sanean.
- **Con motivo:** todo `null` lleva explicación.
- **Con hashes:** modelo, binario, fuente y artefactos.
- **Con fallos:** los runs inválidos también se conservan.

---

## 10. Protocolo de calidad y rendimiento

### 10.1 Calidad

| Dimensión | Qué se mide | Criterio de ejemplo |
|---|---|---|
| Tokenización | IDs vs referencia | 10/10 idénticos |
| Operadores | `max_abs` vs oráculo | ≤ tolerancia declarada |
| Logits | top-1, top-k, KL | top-1 alto, KL ≤ umbral |
| Perplejidad | PPL mismo corpus/chunks | ≤ +1 % frente a control |
| Salida | hashes greedy | idénticos cuando el cambio es exacto |
| Memoria | RSS/PSS/VRAM | ≤ +5 % o presupuesto |
| Determinismo | dos ejecuciones | hashes idénticos |

### 10.2 Rendimiento

1. **Separa prefill (pp) y decode (tg).** Un cambio que mejora uno puede
   degradar el otro.
2. **Calentamiento fuera de la ventana.** Registra carga fría y caliente.
3. **Pares alternados AB/BA.** La unidad estadística es el par.
4. **Tres repeticiones internas por brazo.** No se cuentan como pares.
5. **Mediana, dispersión e IC95 del ratio pareado.** Bootstrap con semilla fija.
6. **Umbral de exploración y confirmación.** ≥5 pares exploratorios; ≥10
   independientes para confirmar.
7. **Ventana sostenida.** 120/180/300 s según el objetivo, con política térmica.
8. **Atribución.** Si mejora, demuestra de dónde viene (menos lanzamientos,
   kernel, memoria, atención); el perfilador no mide tok/s finales.
9. **Un solo trabajo de GPU.** Dos jobs concurrentes invalidan la comparación.
10. **Informa también lo que empeora.** La caída de un centinela bloquea.

### 10.3 Estados de promoción

| Estado | Requisito | Efecto |
|---|---|---|
| `proposed` | Hipótesis y ficha | Solo diseño |
| `exploratory` | < 5 pares | No se promociona |
| `provisional` | ≥5 pares + calidad | Opt-in, no default |
| `confirmed` | ≥10 pares + calidad + sostenido | Puede ser default |
| `rejected` | Sin ganancia o regresión | Se archiva, no se borra |
| `blocked` | Falta hardware/sensor | Se documenta la brecha |
| `closed` | Objetivo agotado | No se invierte más |

### 10.4 Criterio de promoción (ejemplo adaptable)

Promociona un candidato solo si:

- Gate de calidad **pass** en el modelo y corpus fijados.
- Mediana del ratio pareado **≥ 1,05** en la métrica objetivo.
- Límite inferior del IC95 del ratio **> 1,00**.
- Sin caída **> 3 %** en cargas centinela.
- Memoria pico **≤ +5 %** o dentro de presupuesto.
- Ventana sostenida **sin colapso** y con política térmica declarada.
- Reversión posible seleccionando el control del **mismo binario**.

---

## 11. Decisiones, promoción y reversión

### 11.1 Plantilla de decisión

```markdown
## D«##» — «Título»

**Fecha:** YYYY-MM-DD · **Estado:** propuesta | aceptada | rechazada | superada
**SDD:** enlace a la iniciativa · **Evidencia:** enlaces

**Decisión:** una frase imperativa.

**Motivo:** qué evidencia la sostiene y qué alternativa se descartó.

**Alcance:** modelos, backends, hosts y cargas donde aplica. Fuera de ese
alcance no se extrapola.

**Impacto:** defaults, CLI, memoria, compatibilidad, mantenimiento.

**Reversión:** cómo volver al control (flag, variable, build) y qué se repite.

**Superada por:** D## (si aplica).
```

### 11.2 Reglas de promoción

- El candidato entra **desactivado** y con control en el mismo binario.
- La promoción cambia el default solo con evidencia del alcance declarado.
- Los valores por defecto de rendimiento no se cambian por una sola máquina si
  la SDD exige dos.
- Un cambio de default se documenta en `ESTADO_ACTUAL.md` y `DECISIONS.md`.
- La reversión se prueba antes de promover.

### 11.3 Cierre de una línea

Una línea se cierra cuando:

- El objetivo se alcanzó y está confirmado, **o**
- Se demuestra que no compensa y se archiva con motivo, **o**
- Está bloqueada por una dependencia externa declarada.

En los tres casos, la evidencia y la decisión quedan enlazadas.

---

## 12. Plantillas copiables

### 12.1 SDD mínima (L1)

```markdown
# SDD — «Título»

**Versión:** 0.1 · **Fecha:** YYYY-MM-DD · **Estado:** propuesta
**Base:** «commit/versión» · **Ámbito:** «subsistema»

## 1. Tesis
«Problema → hipótesis → decisión de arquitectura».

## 2. Objetivos medibles
1. «Métrica» en «condición» debe «umbral».

## 3. Criterios que no se aceptan como éxito
- «Atajo que no cuenta».

## 4. Alcance
| Área | MVP | Más adelante |
|---|---|---|
| «…» | «…» | «…» |

## 5. Contratos
- Entrada/salida, errores tipados, fallback explícito, compatibilidad.

## 6. Arquitectura
«Diagrama y módulos».

## 7. Hitos
| Hito | Construcción | Prueba para continuar |
|---|---|---|
| «M0» | «…» | «…» |

## 8. Calidad
«Oráculos, tolerancias, corpus y gates».

## 9. Rendimiento
«pp/tg, pares, sostenido, memoria y térmica».

## 10. Riesgos
| Riesgo | Respuesta |
|---|---|
| «…» | «…» |

## 11. Licencias
«Propio/enlazado/copiado, commit y licencia».

## 12. Primera tarea
«Comando y criterio de cierre».
```

### 12.2 Ficha de experimento (L3)

```yaml
id: «PREFIJO-01»
status: proposed          # proposed | exploratory | provisional | confirmed | rejected | blocked
hypothesis: >
  «Si cambio X, entonces Y mejora Z sin degradar W.»
scope:
  models: [«modelo@sha256»]
  backend: «cpu | gpu | …»
  load: «pp/tg/contexto»
variables:
  control: «variante A»
  candidate: «variante B»
  changed: «la única variable»
quality_gate:
  oracle: «referencia independiente»
  tolerance: «declarada antes»
  ppl_max_increase_percent: 1.0
  required: true
performance_gate:
  metric: «decode_tokens_s»
  min_paired_ratio: 1.05
  ci_lower_gt: 1.0
  exploratory_pairs: 5
  confirmation_pairs: 10
  sustained_s: 120
  max_regression_percent: 3.0
evidence:
  - «ruta»
decision: «pendiente»
```

### 12.3 Plan de campaña (L2)

```yaml
schema_version: 1
campaign:
  name: «nombre»
  protocol: controlled        # controlled | sustained | smoke | tuning | confirmation
  seed: 20261205
  repetitions: 3
  warmup_runs: 1
  schedule: randomized_blocks
  comparison_class: A
  primary_metric: «decode_tokens_s»
hardware:
  device_id: «pci:8086:3ea0»
  execution: native_linux
  require_gpu: true
  require_sensors: [«cpu_temp»]
variants:
  - id: control
    build_id: «build-a»
    backend: «…»
    adapter: external
  - id: candidate
    build_id: «build-b»
    backend: «…»
    adapter: external
models: [«modelo@sha256»]
workload:
  kind: native_bench
  tests: [pp, tg]
  prompt_tokens: [128, 512]
  generation_tokens: [128]
  context_depth: [256]
  threads: [4, 8, 12]
  sampling: not_applicable
quality:
  required_for_promotion: true
  max_perplexity_increase_percent: 1.0
preconditions:
  idle_cpu_percent_max: 5
  thermal_abort_c: 92
  cooldown_timeout_s: 300
  min_available_mem_bytes: 2000000000
```

### 12.4 Resultado por ejecución (L4)

```json
{
  "run_id": "«uuid»",
  "campaign_id": "cmp-«16hex»",
  "case_id": "«modelo»-«variante»-pp128",
  "variant_id": "candidate",
  "state": "completed",
  "validity": "valid",
  "reason": "backend efectivo verificado",
  "synthetic": false,
  "evidence_level": "real",
  "verification": {
    "requested_backend": "opencl",
    "backend_effective": "opencl",
    "backend_verified": true,
    "fallback_operations": []
  },
  "metrics": [
    {
      "name": "decode_tokens_s",
      "value": 13.16,
      "unit": "tok/s",
      "scope": "tg32",
      "source": "engine",
      "status": "ok"
    }
  ],
  "quality": [
    {
      "gate": "perplexity",
      "value": 37.91,
      "reference": 37.91,
      "delta_percent": -0.01,
      "status": "pass"
    }
  ],
  "provenance": {
    "source_sha256": "«…»",
    "binary_sha256": "«…»",
    "build_id": "«…»",
    "model_sha256": "«…»",
    "host": "«cpu/gpu/kernel/driver»"
  }
}
```

### 12.5 Registro de decisión (L5)

```markdown
## D«##» — «Título»

**Fecha:** YYYY-MM-DD
**Estado:** aceptada | rechazada | provisional | superada
**SDD:** `docs/sdd/«…».md`
**Evidencia:** `docs/evidence/«…»`

**Decisión:** «una frase».

**Motivo:** «evidencia y alternativa descartada».

**Alcance:** «modelos/backends/hosts».

**Impacto:** «defaults/CLI/memoria».

**Reversión:** «flag/variable/build y qué se repite».

**Superada por:** «D## o —».
```

### 12.6 Estado actual (L6)

````markdown
# Estado actual del proyecto (YYYY-MM-DD)

Documento canónico y breve. Los históricos enlazan aquí.

## Host
| Elemento | Valor |
|---|---|
| CPU | «…» |
| RAM | «…» |
| GPU | «…» |
| Driver | «…» |
| SO | «…» |
| Build | «…» |
| Tests | «N/N» |

## Qué funciona
| Ruta | Estado |
|---|---|
| «…» | «…» |

## Rendimiento
| Modelo | Ruta | Prefill | Decode | Memoria |
|---|---|---:|---:|---:|

## Gates
| Modelo | Gate | Resultado |
|---|---|---|

## Límites
1. «…»

## Uso
```bash
«comando»
```

## Documentos de detalle
- «enlaces»
````

### 12.7 CI mínimo

```yaml
name: sdd-gates
on: [push, pull_request]
jobs:
  unit:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Build
        run: cmake -S . -B build -DCMAKE_BUILD_TYPE=Release && cmake --build build -j
      - name: Unit tests
        run: ctest --test-dir build --output-on-failure
      - name: Schemas
        run: python3 tools/validate_schemas.py
  # Los gates de hardware (GPU, PPL, rendimiento) se ejecutan en un runner
  # etiquetado y solo cuando el plan congelado lo declara.
```

---

## 13. Checklist para exportar la SDD a otro proyecto

### Fase A — Preparar

- [ ] Decidir el ámbito: ¿todo el repo o un subsistema?
- [ ] Nombrar la iniciativa y su dueño.
- [ ] Elegir el comando de build, test y gate.
- [ ] Definir el host/dispositivo de referencia.
- [ ] Listar modelos/datos y sus hashes y licencias.

### Fase B — Crear la estructura

- [ ] Crear `docs/`, `docs/sdd/`, `docs/evidence/`, `configs/`,
      `experiments/`, `schemas/`, `tests/fixtures/`, `tools/`, `workspace/`.
- [ ] Añadir `workspace/` a `.gitignore`.
- [ ] Copiar `campaign.schema.json` y `run.schema.json` y adaptarlos.
- [ ] Crear `ESTADO_ACTUAL.md`, `INDICE_DOCUMENTACION.md` y `DECISIONS.md`.

### Fase C — Definir la constitución

- [ ] Escribir `docs/SDD.md` con los 10 principios y los gates.
- [ ] Declarar los criterios de promoción y los estados.
- [ ] Declarar qué **no** se acepta como éxito.
- [ ] Fijar las tolerancias por defecto.

### Fase D — Cablear la automatización

- [ ] Un comando de tests unitarios en CI.
- [ ] Un comando por gate de operador/modelo.
- [ ] Un script de campaña que congele el plan y valide el esquema.
- [ ] Un verificador de preflight (host, hashes, memoria, sensores).
- [ ] Un agregador que produzca el resumen y la evidencia publicable.

### Fase E — Piloto

- [ ] Elegir una mejora pequeña y medible.
- [ ] Escribir su SDD (L1), ficha (L3) y plan (L2).
- [ ] Ejecutar preflight → pares → gate → evidencia.
- [ ] Escribir la decisión (L5) y actualizar el estado (L6).
- [ ] Revisar qué plantilla faltó o sobró y ajustar el kit.

### Fase F — Revisión de adopción

- [ ] ¿Un tercero puede reproducir la evidencia con los comandos?
- [ ] ¿Un fallo se archiva en vez de ocultarse?
- [ ] ¿La promoción es reversible?
- [ ] ¿El estado canónico está actualizado?
- [ ] ¿Los documentos históricos están marcados?

---

## 14. Antipatrones (lo que este sistema prohíbe)

| Antipatrón | Por qué falla | Práctica correcta |
|---|---|---|
| Promocionar por tok/s absolutos | No compara condiciones | Ratio pareado mismo run |
| Mezclar dos cambios | No se puede atribuir | Una variable por campaña |
| Benchmark con perfilador | Mide otra cosa | Perfil aparte del bench |
| Smoke de 20 s como mejora | No es sostenido | Ventana 120–300 s |
| Ignorar fallos de calidad | Optimiza lo incorrecto | Gate de calidad bloqueante |
| Fallback silencioso a CPU | Falsa velocidad | Backend efectivo verificado |
| Editar el JSON crudo | Destruye la trazabilidad | Nota + repetición |
| Borrar resultados negativos | Se repite el error | Archivar con motivo |
| `null` como cero | Sesga las medias | `null` + motivo |
| Documento canónico duplicado | Divergencia | Una sola verdad + índice |
| Comparar modelos/corpus distintos | No es comparable | Mismo hash y corpus |
| Confundir `completed` con `valid` | Acepta runs inválidos | Estados separados |
| Copiar código sin licencia | Riesgo legal | Registrar procedencia |
| Reescribir la SDD sin historial | Pierde decisiones | Versionar y fechar |

---

## 15. Anexo A — Mapa del proyecto de origen

Este anexo muestra de dónde se extrajo cada pieza. Sirve para auditar el export y
para que el proyecto destino vea un ejemplo real.

| Pieza del kit | Archivo de origen |
|---|---|
| Principios y regla de trazabilidad | `README.md` raíz, sección «Metodología» |
| Constitución y contratos | `intelHD_IA_SDD_Motor_Propio_Gen9_v0.2.md`, `docs/SDD.md` |
| SDD de iniciativa | `SDD_RENDIMIENTO_PORTABLE.md`, `docs/SDD_OPTIMIZACION_DECODE_GEN9.md` |
| Plan de extensión e hitos | `inference engine/docs/PLAN_EXTENSIONES.md`, `PLAN_MOTOR3_PEQUENOS.md` |
| Ficha de experimento | `EXPERIMENTS.md`, `experiments/six-lines/` |
| Plan congelado y esquema | `schemas/campaign.schema.json`, `configs/*.yaml` |
| Resultado por ejecución | `schemas/run.schema.json` |
| Evidencia publicable | `docs/evidence/*.md/json/html` |
| Evidencia cruda | `workspace/diagnoses/`, `workspace/runs/` |
| Decisiones | `docs/DECISIONS.md` |
| Estado canónico | `docs/ESTADO_ACTUAL.md` |
| Índice y mantenimiento | `docs/INDICE_DOCUMENTACION.md` |
| Gates de operadores | `tools/m2_gate.sh` … `tools/m5_*`, `tools/*_gate.sh` |
| Oráculos independientes | `tools/reference/numpy_reference.py`, `numpy_forward.py` |
| Verificación de modelos | `inference engine/docs/MODEL_COMPATIBILITY.md` |
| Empaquetado y dependencias | `docs/ANALISIS_Y_EMPAQUETADO_20261203.md` |

### Lecciones concretas del origen

1. **Los gates por hardware se separan de CI.** `ctest` corre en cualquier host;
   los gates OpenCL se ejecutan aparte para no fallar sin GPU.
2. **La evidencia cruda y la publicable son distintas.** El repo versiona
   resúmenes y hashes, no modelos ni binarios.
3. **El estado del host invalida comparaciones.** Cambiar de GPU (UHD 620 a
   K2200) obliga a reetiquetar los resultados como históricos.
4. **El fallo también es evidencia.** Un candidato rechazado se documenta con la
   misma calidad que uno adoptado.
5. **La reversión vive en el mismo binario.** Un flag de control permite repetir
   la campaña sin reconstruir.

---

## 16. Anexo B — Esqueleto mínimo listo para copiar

```bash
# Desde la raíz del proyecto destino
mkdir -p docs/sdd docs/evidence docs/archive \
         configs experiments schemas \
         tests/fixtures tools scripts workspace

touch docs/SDD.md docs/ESTADO_ACTUAL.md docs/INDICE_DOCUMENTACION.md \
      docs/DECISIONS.md docs/sdd/README.md
touch schemas/campaign.schema.json schemas/run.schema.json

# Ignorar datos locales
printf '\nworkspace/*\n!workspace/.gitkeep\n' >> .gitignore
touch workspace/.gitkeep

# Primera campaña
cp /ruta/a/este/export.md docs/SDD_EXPORT.md
# Añade configs/<campana>.yaml, experiments/<id>.md y ejecuta el piloto.
```

---

## 17. Glosario

| Término | Definición |
|---|---|
| **SDD** | Spec-Driven Development: la especificación gobierna el diseño, la prueba y la evidencia. |
| **Gate** | Condición objetiva que bloquea el avance si no se cumple. |
| **Plan congelado** | Configuración inmutable y validada que define una campaña. |
| **Campaña** | Conjunto de ejecuciones pareadas bajo un mismo plan. |
| **Par** | Unidad estadística: control y candidato medidos en el mismo bloque. |
| **Ratio pareado** | Cociente candidato/control calculado dentro de cada par. |
| **IC95** | Intervalo de confianza al 95 %, típicamente por bootstrap con semilla fija. |
| **PPL** | Perplejidad; gate de calidad de modelo. |
| **KL** | Divergencia entre distribuciones de logits; gate de calidad. |
| **top-1** | Coincidencia del token más probable; gate de calidad. |
| **pp / tg** | Prefill (procesar prompt) / decode (generar token a token). |
| **TTFT** | Tiempo hasta el primer token. |
| **Preflight** | Comprobación previa que bloquea la ejecución si falta algo. |
| **Evidencia cruda** | Artefactos originales de la ejecución, inmutables. |
| **Evidencia publicable** | Resumen y datos saneados que viajan con el repo. |
| **Promoción** | Convertir un candidato en comportamiento por defecto. |
| **Reversión** | Volver al control sin reconstruir ni perder la evidencia. |

---

## 18. Licencia y atribución

Este documento se distribuye bajo **Apache-2.0**, igual que el proyecto de
origen. Puedes copiarlo, adaptarlo y redistribuirlo conservando esta nota.

> **Atribución sugerida:** «SDD exportable v1.0, derivado del sistema SDD de
> intelHD IA / ihengine (Apache-2.0)».

El kit no incluye pesos de modelos, binarios ni datos privados. Cada proyecto
destino conserva las licencias de sus propios modelos, dependencias y datos.
