---
status: draft
section: metaphysics/confluentism
created: 2026-12-08
also: [development/plans/debates/2026-12-07-confluentism/LIFESPANS_BANK.md, docs/biology/fity/fity-basic.html]
---

# Banco de parámetros · Fitness Indicators

**Uso:** ficha completa de los parámetros del *wheel* de las diapositivas 366–369, para
sintonizar cada uno **antes** de llevar más de ellos a `docs/biology/fity/fity-basic.html`.
**Estado:** Life y Fertility implementados en la app; Fecundity, LRS, Regularity,
PreNatality, PostNatality y Matrifocality son especificación, no código.
**Regla:** cada valor lleva fuente; lo que no está medido dice `N/A`, `missing` o
`estimación`. No se rellena una celda para completar la tabla.

**Fuente del modelo:** `FloveSlides26-8.pdf`, p. 366 (los tres pares), p. 367 (el wheel),
p. 368 (organismos sobre el wheel), p. 369 (lectura de las diferencias). La app actual
solo implementa el primer par; el banco de lifespans (`LIFESPANS_BANK.md`) sigue siendo
el origen de los valores de Life y Fertility.

---

## 1. Los pares y el anillo

El deck dibuja **Quantity** como un solo radio. Al abrirlo aparecen dos granos distintos
—por evento y por vida—, y ese radio pasa a llevar dos medidas.

| Par | Parámetros | Pregunta que responde |
|---|---|---|
| **SPANS** | Life · Fertility | ¿Cuánto dura la substancia y cuánto dura su ventana reproductiva? |
| **REPRODUCTIVE** | Quantity · Regularity | ¿Cuántos por evento y por vida, y cada cuánto? |
| **SENXUAL** | Signaling · Availability | ¿Cuánto se anuncia y qué fracción del ciclo está disponible? |
| **MATRIFOCAL** | PreNatality · PostNatality | ¿Cuánto se desarrolla antes y después de nacer? |
| **PATRILATERAL** | Patrilineality · Patrilocality | ¿El linaje y la residencia pasan por el padre? |
| *(anillo)* | Matrifocality | ¿La relación madre–cría organiza la reproducción y el desarrollo? |

**Quantity lleva dos granos:** **Fecundity** (descendientes por evento) y **LRS**
(descendientes por vida), con `LRS ≈ Fecundity × Parity`. **Parity** es **derivada**, no un
parámetro: se calcula y se muestra como detalle, no se mide aparte. Son **diez parámetros**
en cinco pares; el anillo de Matrifocality queda fuera del recuento.

Matrifocality no es un parámetro del mismo tipo: es el **anillo** que envuelve al wheel
(p. 367) y en la p. 369 se usa como **condición** (“these organisms don’t experience
matrifocality”), no como cantidad. Aquí se define por la **relación madre–cría**, no por el
hogar ni la residencia. Se queda fuera de las escalas y de la fórmula.

---

## 2. Ficha principal · un parámetro por fila

| id | EN | ES | Par | Unidad | Qué mide | Dirección | Escala | En la app |
|---|---|---|---|---|---|---|---|---|
| `life` | Life span | Vida | SPANS | s (años para organismos) | del mínimo real al máximo real de existencia de una substancia | mayor = más vida | span logarítmico | **sí** |
| `fertility` | Fertility span | Fertilidad | SPANS | s | del mínimo al máximo de la ventana fértil | mayor = más ventana | span logarítmico | **sí** |
| `quantity` | Quantity (fecundity · LRS) | Cantidad (fecundidad · LRS) | REPRODUCTIVE | descendientes / evento y / vida | dos granos: **fecundity** (camada, puesta, parto, fisión) y **LRS** (total vital) | mayor = más por evento y por vida | recuento (log) | **sí** |
| `regularity` | Reproductive regularity | Regularidad reproductiva | REPRODUCTIVE | s entre eventos + variación | cada cuánto se reproduce y cuánto varía ese intervalo | menor intervalo = más regular | periodo + dispersión | **sí** |
| `signaling` | Sexual signaling | Señalización sexual | SENXUAL | índice 0–100 | inversión en anunciarse: ornamento, cortejo, feromona, canto | mayor = más señal | índice (sin `R_max`) | **sí** |
| `availability` | Sexual availability | Disponibilidad sexual | SENXUAL | % del ciclo | fracción del ciclo o del año en que es receptivo | mayor = más disponible | porcentaje (0–100) | **sí** |
| `patrilineality` | Patrilineality | Patrilinealidad | PATRILATERAL | ordinal | si el linaje se traza por el padre | cualitativa | ordinal | **sí** |
| `patrilocality` | Patrilocality | Patrilocalidad | PATRILATERAL | ordinal | si la residencia se establece con el grupo del padre | cualitativa | ordinal | **sí** |
| `prenatal` | PreNatality | PreNatalidad | MATRIFOCAL | s | desarrollo antes del nacimiento (gestación o equivalente) | mayor = más prenatal | span logarítmico | **sí** |
| `postnatal` | PostNatality | PostNatalidad | MATRIFOCAL | s | cuidado/desarrollo después de nacer hasta la independencia | mayor = más postnatal | span logarítmico | **sí** |

**El anillo · Matrifocality.** No es uno de los diez parámetros: es el anillo que envuelve
al wheel (p. 367) y en la p. 369 se usa como **condición**, no como cantidad. Se muestra
como etiqueta (`sí`, `parcial`, `no`, `variable`, `N/A`) y no entra en escalas, `C` ni índice.

**Nota de nombres.** En demografía *fecundity* es la capacidad fisiológica y *fertility* los
nacimientos reales; en ecología *fecundity* es el número de descendientes por evento. Aquí
se usa la acepción ecológica y `fertility` queda reservado para la **ventana** de la app,
que es otra cosa: no confundir `fertility` (span, segundos) con fecundidad (recuento).

**Nota de escala.** `life`, `fertility`, `prenatal`, `postnatal` y `regularity` son
**tiempo**: comparten escala logarítmica y pueden usar el mismo `R_max = 67` décadas
(10^-25 s … 10^42 s). `quantity` **no es tiempo** y necesita su propio rango (1 … 10⁶).
`signaling` y `availability` viven en una escala propia 0–100. `patrilineality` y
`patrilocality` son ordinales. `matrifocal` no entra en ninguna fórmula.

**Demo de los diez:** `docs/biology/fity/fity-medium.html` (fork de la app con los diez parámetros
en escalas de tiempo, recuento, índice y categorías).

---

## 3. Valores por substancia · tabla principal

Las cinco substancias de la app (Partícula … Humano) y las seis de las diapositivas
(Bacteria A, Bacteria B, Planta, Perro, Ballena, Humano). Las celdas de la app llevan su
valor real; las de la p. 368 son **posiciones cualitativas** en el wheel salvo donde hay
un número medido.

| Sustancia | Life | Fertility | Quantity (event · life) | Regularity | Prenatal | Postnatal | Signaling | Availability | Patrilineality | Patrilocality |
|---|---|---|---|---|---|---|---|---|---|---|
| Partícula | 2,2×10⁻⁶ s – 10³⁴ a | `missing` (proxy: decaimiento) | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| Átomo | 8×10⁻¹⁷ s – 4,47×10⁹ a | `missing` (proxy: enlace) | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| Molécula | 10⁻⁹ s – 10⁹ a | `missing` (proxy: reactividad) | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| Célula | 2 h – 80 a (máx contado) | 12 h – 48 h (ciclo) | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| **Humano** | 1 d – 122 a | ♀ 37,4 a / ♂ 50 a | 1 (gemelos ~1,3 %) · ~2,3 (TFR) | 28 ± 7 d · interparto ~2,5–3 a | 266 d (concepción) | ~2 a lactancia · 15–20 a independencia | 55* | 20 %* | variable † | variable † |
| Bacteria (E. coli) | ~20 min por ciclo | fisión ~20 min | 2 por fisión · indefinido (sin senescencia) | continuo, ~20 min | N/A | N/A | 25* | 90 %* | N/A | N/A |
| Bacteria A / B (deck) | `missing` | `missing` | `missing` | `missing` | N/A | N/A | `missing` | `missing` | missing | missing |
| Planta (Quercus robur) | 500–1000 a | floración ~20–40 a → muerte | cientos–miles por año de vecería · ~10⁵–10⁶ semillas (estimación) | anual · vecería 2–5 a | latencia ~meses–1 a (proxy) | ~20–40 a a 1.ª reproducción (proxy) | 50* | 20 %* | N/A | N/A |
| Perro (Canis familiaris) | 10–13 a · máx 29,5 a | ♀ ~0,5–7/8 a · ♂ ~1 a → | 5–6 (rango 1–12) · ~10–30 (estimación) | monoestro ~6–7 meses | 58–68 d (media 63) | destete 6–8 sem · independencia 3–6 meses | 40* | 12 %* | no | parcial |
| Elefante (Loxodonta) | 60–70 a · máx ~86 a | ♀ 10–15 → 50–60 a · ♂ 25–30 → | 1 · ~4–8 crías (estimación) | estro ~16 sem · partos 4–5 a | 640–660 d (~22 meses) | destete 2–5 a · independencia 10–15 a | 65* | 6 %* | no | no |
| Ballena (Balaenoptera musculus) | 70–90 a · máx ~110 a | ♀ madurez 5–10 a · ♂ 5–15 a | 1 · ~5–10 crías (estimación) | intervalo 2–3 a | 10–12 meses | destete 6–8 meses · independencia ~1 a | 75* | 15 %* | no | no |

`†` **Patrilateralidad humana:** 45,7 % patrilineal / 12,4 % matrilineal (EA043, n=1.291) y
71,4 % patrilocal/virilocal / 11,0 % matrilocal/uxorilocal (EA012, n≈1.267), D-PLACE. Son
sociedades preindustriales, no individuos; el valor “variable” es el ordinal, no un censo.

`*` **Índice demo 0–100, no medida.** Señalización y disponibilidad son la primera versión
del par SENXUAL: sirven para probar la geometría y la escala, no como dato. La medida real
está descrita en §4.9 y §4.10 y se ve en `docs/biology/fity-senxual.html` (geometría) y
`docs/biology/fity/fity-medium.html` (las diez fichas).

**Fuentes de la tabla:** app (Life/Fertility) → `LIFESPANS_BANK.md` · humano: UN WPP 2024
(TFR 2,3), AnAge, ACOG (21–35 d), WHO (280 d FUM / 266 d concepción, lactancia 2 a) · perro:
veterinaria estándar, AnAge, Guinness (29,5 a) · elefante: estudios de Amboseli, AnAge,
IUCN · ballena: IUCN, AnAge, NOAA · planta: silvicultura (Quercus robur) · bacteria:
microbiología estándar · patrilateralidad: D-PLACE EA012/EA043 (Murdock et al. 1999),
Surowiec et al. 2019, Wicker 2012 · matrifocalidad: Rendell et al. 2019, Archie et al.
2008, Paul et al. 2018 · maduración y neotenia: Bogin 1999, Leigh 2004. Las cifras sin fuente de detalle son **órdenes de magnitud** y así
se marcan en la app (`~`). Los LRS de perro, elefante, ballena y planta son estimaciones
calculadas como `fecundidad × eventos`, no recuentos publicados: van como `~`.

---

## 4. Información adicional por parámetro

### 4.1 `life` · Life span
- **Qué es:** el intervalo real entre el mínimo y el máximo de existencia de la substancia.
  No es la media ni la esperanza de vida.
- **Cómo entra:** `m`, `M` → `R = log10(M/m)`, `C = 1 − R/67`; media `μ` real cuando existe
  (humano 73,4 a), si no geométrica `√(m·M)`; `índice = μ/N`.
- **Casos límite:** el mínimo humano es patológico (cigoto 1 d) y el máximo es el récord
  (122 a); el Cristalino (~122 a) queda como *Aparte de* para no duplicar el máximo.
- **Cobertura:** 5/5 substancias. Es el parámetro más maduro del banco.

### 4.2 `fertility` · Fertility span
- **Qué es:** la ventana en la que la substancia puede reproducirse, no la vida entera.
- **Cómo entra:** igual que `life`, con su propio `m`, `M` y `μ`.
- **Casos límite:** en Partícula/Átomo/Molécula no hay biología reproductiva: el valor es
  un **proxy** (decaimiento, enlace, reactividad) y así debe presentarse. En humano hay dos
  ventanas (♀ 37,4 a, ♂ 50 a) y la media es la geométrica de ambas.
- **Cobertura:** 5/5, con 3 proxies declarados.

### 4.3 `quantity` · Quantity — primer grano: fecundity (per event)
- **Qué es:** descendientes por **un** evento reproductivo. En mamíferos es el tamaño de
  camada; en aves y peces la puesta; en plantas una temporada de semilla; en bacteria la
  fisión (2). No es la producción anual ni la de por vida.
- **Cómo entra:** recuento por evento → `m`, `M` en descendientes; necesita un `R_max`
  propio (no 67) porque la escala no es de tiempo. El `m` típico es 1, así que la escala
  útil es `1 … 10⁶` (semillas), no una escala negativa de décadas.
- **Casos límite:** bacteria 2 (binaria, constante); ballena y elefante 1; perro 5–6 con
  rango 1–12; planta en años de vecería, no todos los años. Un `m = 1` deja la `C` pegada
  al máximo si el `R_max` no se declara.
- **Cobertura:** 5 organismos con número; 5 niveles físicos = N/A.

### 4.4 `quantity` · Quantity — segundo grano: LRS (per life)
- **Qué es:** descendientes totales a lo largo de una vida. Es la medida que el deck usa
  implícitamente al comparar “cuántos” entre organismos, y la que no premia al que produce
  mucho una vez y poco después.
- **Cómo entra:** recuento total → `m`, `M`; `parity = LRS / fecundity` se muestra como
  detalle (número de eventos). Con bacteria el LRS es **indefinido**: sin senescencia no
  hay “vida” que totalizar, y se marca `indefinido`, no un número inventado.
- **Casos límite:** humano ~2,3 (TFR global, la mejor medida real disponible); planta
  ~10⁵–10⁶ semillas estimadas; elefante ~4–8 crías; ballena ~5–10; perro ~10–30. Los cuatro
  últimos son `estimación` y así se presentan.
- **Decisión abierta:** ¿se cuenta la descendencia **viva al destete** (LRS estándar en
  ecología) o la **producida**? Cambia el humano (TFR cuenta nacidos) y la planta (semillas
  producidas vs plántulas establecidas).
- **Cobertura:** 5 organismos con número o estimación; bacteria `indefinido`; físicos N/A.

### 4.5 `regularity` · Reproductive regularity
- **Qué es:** el intervalo entre eventos reproductivos y su dispersión. Un intervalo corto y
  fijo es “más regular” que uno largo y variable.
- **Cómo entra:** periodo medio + variación (σ o rango). No encaja como span `m–M` sin
  definir qué es el mínimo: ¿el intervalo más corto observado o el mínimo teórico?
- **Casos límite:** bacteria ~20 min continuo (regularidad máxima); perro monoestro (~6–7
  meses); elefante 4–5 a con estro de 16 sem; humano 28 ± 7 d. La planta tiene ciclo anual
  con vecería: la regularidad no es estable entre años.
- **Decisión abierta:** ¿regularidad = periodo, = 1/σ, o ambas columnas?
- **Cobertura:** 4 organismos con número; humano y perro con dispersión; resto N/A.

### 4.6 `prenatal` · PreNatality
- **Qué es:** el periodo **embrionario y fetal** antes de nacer: la parte del desarrollo que
  ocurre dentro de la madre (o del huevo/semilla). No es “cuánto cerebro se gana después”;
  eso es postnatal.
- **Cómo entra:** tiempo → mismo `R_max` de 67 décadas que `life`.
- **Casos límite:** humano 266 d desde la concepción; elefante 640–660 d (el mayor terrestre);
  ballena 10–12 meses; perro 58–68 d. La p. 369 afirma que elefantes y ballenas tienen
  **más prenatal que el humano**, y lo relaciona con un cerebro y cuerpo mayores: la tabla
  lo confirma (266 d vs 640–660 d y 10–12 meses). El humano no gana en prenatal: gana en
  postnatal.
- **Cobertura:** 4 organismos con número; planta = proxy; bacteria = N/A.

### 4.7 `postnatal` · PostNatality
- **Qué es:** la dependencia y maduración **después** de nacer hasta la independencia. Es el
  parámetro donde el humano es extremo (p. 369: “much longer postnatal”), y el que recoge la
  **neotenia** humana: nacer con un cerebro relativamente inmaduro y completarlo fuera del
  útero.
- **Cómo entra:** tiempo → mismo `R_max` de 67 décadas.
- **Casos límite:** humano ~2 a de lactancia y 15–20 a de independencia; elefante 10–15 a;
  ballena ~1 a; perro 3–6 meses. En bacteria y planta no hay cuidado parental: N/A o proxy
  (plántula hasta la 1.ª reproducción).
- **Lo que refleja en humano:** el cerebro pesa ~25 % de su tamaño adulto al nacer, ~90 % a
  los 5–6 a, y la mielinización prefrontal continúa hasta ~25 a. El **timo** sigue un
  calendario paralelo: máximo relativo en la pubertad e involución después. Esa combinación
  —cerebro que madura fuera del útero y timo que se retira— es la firma de la **altricialidad
  secundaria** y del **paedomorfismo** humano; la obsesión antiaging es su extensión cultural,
  no una medida biológica.
- **Cobertura:** 4 organismos con número; planta = proxy; bacteria = N/A.

### 4.8 `matrifocal` · Matrifocality
- **Qué es:** el grado en que la **relación madre–cría** organiza la reproducción y el
  desarrollo: gestación, lactancia, cuidado postdestete y transmisión de conocimiento. No es
  un tipo de hogar, ni una regla de residencia, ni sinónimo de matrilinealidad. El error
  frecuente es reducirla a “hogares con jefatura femenina” o a “residencia matrilocal”: aquí
  no se usa así.
- **Por qué importa:** una relación madre–cría prolongada permite completar la maduración
  fuera del útero. En humanos coincide con **altricialidad secundaria**, **neotenia** y
  **paedomorfismo**: cerebro ~25 % al nacer, ~90 % a los 5–6 a y mielinización prefrontal
  hasta ~25 a; el **timo** alcanza su máximo relativo en la pubertad y se involuciona después.
  La obsesión antiaging es la extensión cultural de esa arquitectura, no un dato del anillo.
- **Cómo entra:** no entra en `C` ni en el índice. En el wheel es el anillo/etiqueta
  (`sí`, `parcial`, `no`, `variable`, `N/A`); la demo de los diez no lo incluye porque no es
  uno de los diez parámetros.
- **Casos:** elefante `sí` (manada matriarcal, filopatría femenina, cría dependiente durante
  años; Amboseli); orca y cachalote `sí` (unidades matrilineales estables); ballena azul
  `no`/débil (misticeta de sociedad poco modular); perro `parcial` (cuidado comunal y
  aloparentalidad, sin unidad centrada en una matriarca); humano `sí` por la relación
  madre–cría prolongada, con variación cultural; bacteria y planta `N/A`.
- **Distinciones:** matrifocal ≠ matrilineal (descendencia) ≠ matrilocal (residencia) ≠
  matriarcado (poder). Un mismo caso puede combinar varias o ninguna.
- **Decisión abierta:** si se queda como anillo cualitativo o se convierte en un par medible
  (p. ej. duración de la dependencia materna vs paterna), fuera de los diez.

### 4.9 `signaling` · Sexual signaling
- **Qué es:** la inversión en **anunciarse** sexualmente: ornamento, cortejo, canto,
  feromona, despliegue. No es “atractivo” subjetivo; es un coste observable.
- **Cómo entra:** índice 0–100 con escala propia (no `R_max` de tiempo). Se puede medir
  como porcentaje del presupuesto energético, tiempo de cortejo o intensidad de la señal
  (p. ej. tasa de marcaje, amplitud del canto). Falta fijar cuál.
- **Casos límite:** bacteria 25 (autoinductores, difícil de separar de la densidad);
  ballena 75 (canto, sobre todo odontocetos); planta 50 (despliegue floral, medido por
  biomasa/color); humano 55 (cultura y duración de cortejo, muy variable entre culturas).
- **Cobertura:** 6 organismos con índice demo; 5 niveles físicos = N/A.
- **Decisión abierta:** ¿se mide el **coste** de la señal (energía/tiempo) o su
  **intensidad** percibida? Sin una unidad común el índice no es comparable entre reinos.

### 4.10 `availability` · Sexual availability
- **Qué es:** la fracción del ciclo (o del año) en la que el individuo es receptivo. Es la
  ventana reproductiva **instantánea**, no el span de `fertility`.
- **Cómo entra:** porcentaje 0–100; no necesita normalización porque ya está acotado. No
  confundir con `fertility` (span en segundos): una ventana puede durar 37 años y ocupar el
  20 % de cada ciclo.
- **Casos límite:** bacteria 90 % (ADN disponible casi siempre); humano 20 % (ventana fértil
  ~6 d por ciclo de 28 d, con ovulación oculta); elefante 6 % (2–4 d de estro cada 4–5 a);
  perro 12 % (monoestro, dos celos al año); ballena 15 %; planta 20 % (floración).
- **Cobertura:** 6 organismos con índice demo; 5 niveles físicos = N/A.
- **Decisión abierta:** ¿se mide sobre el ciclo individual o sobre el año? En especies con
  ciclos largos (elefante) el porcentaje anual es más informativo.

### 4.11 `patrilineality` · Patrilineality
- **Qué es:** si la descendencia —el apellido, la herencia, el linaje— se traza por el padre.
  Es una regla social, no una cantidad biológica.
- **Cómo entra:** ordinal (`N/A` · `no` · `parcial` · `sí` · `variable`) en la escala de
  categorías. No entra en `C` ni en el índice.
- **Humano:** **variable**, con una base real muy sesgada. En el Ethnographic Atlas
  (D-PLACE, EA043) 590 de 1.291 sociedades son patrilineales (45,7 %), 160 matrilineales
  (12,4 %), 362 bilaterales (28,0 %) y el resto duolaterales, ambilineales o mixtas
  (Surowiec et al. 2019). Murdock (1967) daba 47 % sobre 857 sociedades. Son sociedades
  preindustriales, no individuos, y la muestra no es aleatoria (cf. Bahrami-Rad et al.
  2021): úsese como orden de magnitud, no como censo.
- **Otros organismos:** no hay descendencia patrilineal codificada como regla. Elefante y
  ballena son matrilineales (`no`); el perro no tiene linaje formal (`no`); plantas y
  bacterias `N/A` (p. 5917: “plants don’t develop patrilaterality”).
- **Cobertura:** 1 organismo con “variable”, 3 con `no`; físicos y plantas `N/A`.

### 4.12 `patrilocality` · Patrilocality
- **Qué es:** si tras el emparejamiento la residencia se establece con el grupo del padre
  (en biología, filopatría masculina). Es la cara de residencia del mismo par.
- **Cómo entra:** ordinal, misma escala que `patrilineality`; fuera de las fórmulas.
- **Humano:** **variable**, pero con un patrón claro. En EA012 (D-PLACE, n≈1.267):
  patrilocal 638 + virilocal 266 = **904 (71,4 %)**; matrilocal 58 + uxorilocal 82 =
  **140 (11,0 %)**; avunculocal 54 (4,3 %); ambilocal 83 (6,6 %); neolocal 62 (4,9 %).
  HRAF resume que las reglas patrilocal y matrilocal cubren ~85 % de los casos, con
  patrilocalidad dominante. Entre sociedades matrilineales, 18,3 % son virilocales,
  32,3 % uxorilocales/matrilocales y 37,8 % avunculocales (Wicker 2012, a partir del EA).
- **Perro:** `parcial` y **variable por población**. En perros libres de Ucrania se observó
  dispersión femenina de media distancia (PNAS 2025); en Bengala Occidental los juveniles
  machos eran los dispersores predominantes (Pal et al. 1998). No hay residencia
  patrilocal estable como regla.
- **Elefante y ballena:** `no`; son matrilocales (filopatría femenina, dispersión masculina
  en elefante; cachalote/orca con unidades matrilineales). La ballena azul, misticeta, no
  muestra residencia matrilocal estable.
- **Plantas y bacterias:** `N/A`.
- **Cobertura:** 1 organismo con “variable”, 3 con `no`/`parcial`; físicos y plantas `N/A`.

## 5. Lo que queda para cerrar los diez

1. **Conjunto de substancias:** la app usa 5 niveles físicos; el deck usa 6 organismos y la
   demo `fity/fity-medium.html` sigue esos 6. Decidir si la app crece a organismo/planta o si los
   parámetros orgánicos solo aparecen en la capa orgánica.
2. **`R_max` propio:** `quantity` y `regularity` no heredan las 67 décadas de tiempo.
   `signaling` y `availability` ya nacen acotados (0–100) y no lo necesitan.
3. **Envelope y tabla:** el resumen y `flove-portrait/1` ya llevan los diez; cualquier
   parámetro nuevo cambia las columnas y el `items[]` de cada fila.
4. **Pares ordinales:** `patrilineality` y `patrilocality` no son ejes de 90° (no tienen
   dos polos en la misma unidad); se leen en la escala de categorías. `matrifocal` es el
   anillo, no un cuarto par.
5. **El anillo:** decidir si Matrifocality se queda como etiqueta cualitativa del wheel o
   se convierte en un par medible (cuidado materno vs paterno), fuera de los diez.

---

## 6. Pendiente

- **Bacteria A / Bacteria B** (p. 368): la diapositiva no dice qué las distingue. `missing`
  hasta que el original lo aclare; no se inventa una diferencia.
- **`quantity` en plantas:** el grano por evento (semillas por temporada) se multiplica en
  años de vecería; sin una definición por unidad la `C` no es estable.
- **`quantity` en humano:** el grano vital usa TFR (nacidos, no supervivientes al destete);
  decidir cuál de los dos criterios se usa en todas las especies.
- **`regularity` del humano:** 28 ± 7 d es un ciclo, pero el intervalo reproductivo real
  (interparto) es de años; decidir cuál de los dos es el parámetro.
- **Matrifocalidad del humano:** “variable” no es una categoría del anillo; el deck no la
  resuelve y la demo no la muestra.
- **Patrilateralidad:** el deck la sitúa como par propio pero no da valores por especie;
  `patrilocality` se aproxima con filopatría masculina y eso hay que declararlo.
- **`signaling` y `availability`:** primera versión demo en
  `docs/biology/fity-senxual.html` (cuadrado y cubo). Falta decidir la unidad
  de la señal (coste vs intensidad) y si la disponibilidad se mide por ciclo o por año;
  hasta entonces los dos índices no son comparables entre reinos.
