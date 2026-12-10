# Plan · Compresión evolutiva formal

**Estado:** trabajo aparte. El documento `PROPUESTAS_Ontologia_Hipergrafo_v27.odt` solo muestra el concepto introductorio (5 sustancias, triángulo, cuotas relativas). Este plan es para la visión formal, con más categorías de especiación y los parámetros que faltan.

**Objetivo:** convertir la intuición del medioplacismo (la experiencia se comprime hacia el plazo medio a medida que crece la complejidad) en una teoría evolutiva formal, contrastable con datos reales, sin mezclarla todavía con el resto del sistema.

---

## 1. Qué queda dentro y qué queda fuera

**Dentro (fase 1, ya en el ODT):**
- 5 sustancias estándar: partícula, átomo, molécula, célula, organismo humano.
- Cuotas relativas de corto / largo / medio.
- Triángulo de compresión como visualización introductoria.
- Hipótesis: el medio sube, los extremos bajan.

**Fuera (este plan, fase 2):**
- Más categorías de especiación (no solo los 5 niveles).
- Los otros parámetros de compresión evolutiva (los que el autor dará).
- Datos reales por nivel, con intervalos y tamaños de muestra.
- Modelo formal con modos 2/3/4 y la notación `n^(1/n / n)`.
- Contrastación estadística y criterios de falsación.

---

## 2. Definiciones operativas

**Lifespan mínimo:** `(picos totales, media de vida)`. No es solo la duración: es la duración más el número de picos observados en ella.

**Versión fiel (a implementar):** dividir el lifespan en tres espectros por picos (corto, medio, largo) y, para cada espectro, reportar la media de vida respecto de su total. Esto exige:
1. Una serie de picos por individuo o por nivel.
2. Una regla de corte entre espectros (cuantiles o fracciones fijas).
3. Una media por espectro y su denominador (el total de picos del espectro).

**Versión introductoria (la del ODT):** cuotas relativas `medio/extremos` dadas por el autor: partícula 1/9, átomo 2/8, molécula 3/7, célula 4/6, humano 4/5. Los extremos se reparten simétricamente entre corto y largo.

---

## 3. Categorías de especiación (a completar)

La escala no es solo la taxonomía biológica. Cada campo tiene su “partícula” y sus niveles. Propuesta de ejes:

| Eje | Unidad mínima | Niveles | Ejemplo |
|---|---|---|---|
| Física | partícula | partícula → átomo → molécula | PDG |
| Química | molécula | molécula → macromolécula → agregado | cinética |
| Biología | célula | célula → tejido → órgano → organismo | AnAge / PanTHERIA |
| Ecología | población | población → comunidad → ecosistema | COMADRE / COMPADRE |
| Lingüística | fonema | fonema → morfema → palabra → texto | corpus |
| Psicosocial | unicidad | persona → grupo → institución | encuestas / series |

**Pregunta abierta:** ¿la compresión se mide por nivel taxonómico, por especiación, o por ambos? La propuesta es tratar la especiación como un eje aparte, no como un nivel más.

---

## 4. Parámetros (los que faltan)

Además del lifespan, el autor tiene otros parámetros de compresión evolutiva. Este plan los deja como ranuras, para no mezclarlos antes de tiempo:

- `P1` · tasa de mutación / variación.
- `P2` · tiempo generacional.
- `P3` · tasa metabólica.
- `P4` · tiempo de desarrollo (heterocronía).
- `P5` · tamaño corporal / escala.
- `P6` · longevidad máxima.
- `P7` · número de picos por unidad de vida.
- `P8` · … (a definir por el autor).

**Regla:** primero se generaliza el lifespan solo; los demás entran cuando el primero esté bien medido.

---

## 5. Modelo formal

**Modos de perspectivación:**
- Modo 2: `1/0` — el par (observador / desconocido).
- Modo 3: `a + b = c` — memoria + predicción = observación.
- Modo 4: `A + b − c = 0` — dos polos, un centroide, cero.

**Registro exponencial:** `n^(1/n / n)`, con la barra que separa y no divide. La sombra aritmética es `n^(1/n²)`; la lectura estructural es “n elevado a la observación”.

**Hipótesis de compresión:** el medio sube, los extremos bajan, y la relación se conserva en el paso de un nivel al siguiente.

**Lo que hay que definir formalmente:**
1. El espacio de estados (cuotas `s, l, m` con `s+l+m=1`).
2. La métrica de distancia entre niveles (¿euclídea en el triángulo? ¿divergencia?).
3. El operador de paso (¿una transformación afín? ¿una proyección?).
4. El invariante (¿qué se conserva: el producto, la suma, la ratio?).
5. El criterio de falsación (qué observación refuta la hipótesis).

---

## 6. Datos y método estadístico

**Fuentes:**
- PDG (Review of Particle Physics): vidas medias de partículas.
- NNDC: isótopos estables e inestables.
- AnAge: longevidad y historias de vida de animales.
- PanTHERIA: rasgos de mamíferos.
- COMADRE / COMPADRE: matrices poblacionales.
- Series ecológicas y paleoecológicas para comunidades.

**Método:**
1. Para cada nivel, estimar `(picos totales, media de vida)`.
2. Cortar en tres espectros por picos (regla a fijar).
3. Calcular la media de cada espectro respecto de su total.
4. Comparar distribuciones entre niveles (no individuos).
5. Ajustar la trayectoria en el triángulo.
6. Reportar intervalos y tamaños de muestra.

---

## 7. Visualizaciones

- **Triángulo de compresión** (ya hecho en HTML): 5 sustancias, animación, cuotas.
- **Distribuciones por nivel:** histogramas de picos, con la media marcada.
- **Trayectoria:** el punto de cada nivel en el triángulo, unido por una curva.
- **Comparación de casos:** pequeños múltiplos por campo (física, biología, ecología).

---

## 8. Falsación

La hipótesis se refuta si:
- Un nivel con más complejidad tiene **menos** cuota de medio que uno menos complejo.
- Los extremos **no** bajan al subir la complejidad.
- El invariante no se conserva al pasar de un nivel al siguiente.
- La trayectoria no es monótona en la serie de niveles.

Si se refuta, no se “reinterpreta”: se anota como contraejemplo y se revisa la premisa.

---

## 9. Fases y entregables

**Fase 1 (hecha):** concepto introductorio en el ODT, 5 sustancias, triángulo, HTML.
**Fase 2 (este plan):** datos reales, más categorías de especiación, modelo formal.
**Fase 3:** los otros parámetros (`P1`–`P8`), comparación multivariada.
**Fase 4:** paper o capítulo aparte, con figuras y tablas.

**Entregables:**
- `compresion_datos.csv` — tabla por nivel, con fuente y año.
- `compresion_modelo.md` — definiciones y operador.
- `triangulo_compresion.html` — visualización interactiva (ya hecha).
- `compresion_figuras/` — figuras para el paper.

---

## 10. Preguntas abiertas

1. ¿El lifespan se mide por individuo, por población o por nivel?
2. ¿Los tres espectros se cortan por cuantiles o por fracciones fijas?
3. ¿La compresión es un proceso lineal o tiene umbrales?
4. ¿Qué parámetro de los `P1`–`P8` es el primero que entra?
5. ¿La unidad de comparación es el nivel taxonómico o la especiación?
6. ¿Cómo se trata el caso humano, que es un outlier en casi todas las escalas?

---

## 11. Heterocronía: parámetros

La heterocronía no es solo «más rápido o más lento»: tiene parámetros separables. Propuesta de tabla para definir el lifespan de las especies:

| Parámetro | Qué mide | Efecto en el lifespan |
|---|---|---|
| **Onset** | cuándo empieza un evento del desarrollo | adelanta o atrasa la maduración |
| **Offset** | cuándo termina | acorta o alarga la vida |
| **Rate** | velocidad del cambio | comprime o dilata el desarrollo |
| **Duration** | `offset − onset` | extensión de la fase |
| **Sequence** | orden de los eventos | innovación morfológica |
| **Module** | qué parte del organismo cambia | heterocronía local |
| **Allometry** | relación tamaño/forma | escala del lifespan |

**Tipos (seis):**
- Peramorphosis: aceleración, hiperformosis, predesplazamiento.
- Paedomorphosis: neotenia, progenesis, postdesplazamiento.

**Uso:** cada especie se describe por `(onset, offset, rate, duration, sequence, module)`. El lifespan no es un número: es el resultado de esos parámetros. La compresión de minivisiones se lee como un cambio de `rate` y `duration` en el módulo de la observación.

---

## 12. Fórmula aproximada: logística

El par 1/9, 2/8, 3/7, 4/6, 4/5 es una **estética lineal** para la presentación conceptual. La aproximación formal propuesta es una logística:

```
r(k) = 1 / (1 + exp(-λ (k - k0)))
C(k) = 1 - |2 r(k) - 1|
```

donde:
- `k` es el nivel de complejidad (o el índice de la sustancia),
- `r` es la cuota corta (0 a 1),
- `C` es la compresión (0 en el extremo, 1 en el centro),
- `λ` y `k0` se ajustan con datos reales.

**Por qué la logística:** la compresión no es lineal. Al principio cuesta, luego se acelera, luego se satura. La logística captura las tres fases con dos parámetros. La lineal 1/9, 2/8 es solo el dibujo de la fase media.

**Validación:** ajustar `λ` y `k0` con los datos de las sustancias; reportar `R²`, residuales y intervalos. Si la logística no ajusta, probar Michaelis-Menten o saturación exponencial.

---

## 13. Datos reales: protocolo y fuentes

**Protocolo:**
1. Elegir una sustancia representativa por nivel (no el promedio de todas).
2. Registrar el valor con fuente, fecha de acceso y unidad.
3. Separar `(picos totales, media de vida)`.
4. Reportar el intervalo, no solo el punto.
5. Marcar los datos parciales como parciales.

**Fuentes:**
- **PDG** (Review of Particle Physics): vidas medias de partículas.
- **NNDC**: isótopos estables e inestables.
- **AnAge**: longevidad y rasgos de historia de vida animal.
- **PanTHERIA**: rasgos de mamíferos.
- **COMADRE / COMPADRE**: matrices poblacionales.
- Series ecológicas y paleoecológicas.

**Ejemplos ilustrativos (no el dataset final):**

| Sustancia | Valor de referencia | Fuente |
|---|---|---|
| Muón | 2,2 × 10^-6 s | PDG |
| Neutrón | 879 s | PDG |
| Protón | > 10^34 a | PDG |
| Carbono-14 | 5.730 a | NNDC |
| Uranio-238 | 4,47 × 10^9 a | NNDC |
| Neutrófilo humano | ~1 día | fisiología |
| Neurona humana | décadas | fisiología |
| Efímera | días | AnAge |
| Humano | ~80 a (máx. 122) | AnAge |
| Pino longevo | ~5.000 a | AnAge / dendrocronología |
| Endospora bacteriana | millones de a | microbiología |

Estos valores no validan la hipótesis por sí solos: muestran que el rango es enorme y que el lifespan no es monótono con la complejidad. La validación exige el par `(picos, media)` de cada nivel.

---

## 14. Visión de cinco campos

El app `fity.html` muestra cinco campos y cinco sustancias por campo:

| Campo | Sustancias estándar (propuesta) |
|---|---|
| Ciencia | partícula, átomo, molécula, célula, humano |
| Biología | célula, tejido, órgano, organismo, especie |
| Lengua | fonema, morfema, palabra, frase, texto |
| Psico | unicidad, vínculo, grupo, institución, cultura |
| Social | individuo, familia, comunidad, sociedad, civilización |

Solo Ciencia tiene datos en la versión actual; los otros campos son ranuras. La lista completa de sustancias está en `docs/index`; el app se extiende agregando filas a `FIELDS`.

**Nota:** la visión de cinco campos es la simple. La visión de todos los campos exige una tabla por campo, con su unidad mínima y sus niveles. Eso es la fase 3.

---

## 15. Plan v2 para fity.html

**Estado actual (v1.1):** cinco sustancias (partícula, átomo, molécula, célula, humano), espectro corto/largo, medidor de compresión, botón «Recorrido». Sin selector de campos.

**v2:**
1. Dos conjuntos de datos: `conceptual` (1/9, 2/8, 3/7, 4/6, 4/5) y `real` (casos de la sección 17).
2. Un interruptor «Conceptual / Real».
3. En modo real, usar **escala logarítmica** y ratios normalizados; los ratios crudos son extremos (10^-40).
4. Cada punto con fuente y nota (tooltip o leyenda).
5. Animación: el marcador se mueve; el medidor sube; el readout muestra el par y la compresión.
6. Aceptación: 5 botones, animación, medidor, toggle, procedencia visible.

**Estructura de datos propuesta:**
```js
const DATA = [
  { name:"Partícula", s:1, l:9, source:"PDG", note:"conceptual" },
  ...
];
```

---

## 16. Fuentes y resúmenes

| Fuente | Enlace | Resumen |
|---|---|---|
| AnAge | https://genomics.senescence.info/species/index.html | Base curada de envejecimiento y longevidad animal; miles de especies; longevidad máxima y rasgos de historia de vida. |
| PDG | https://pdg.lbl.gov | Review of Particle Physics; masas, vidas medias, anchuras; pdgLive para consultas. |
| NNDC | https://www.nndc.bnl.gov | Datos nucleares; isótopos, vidas medias, decaimientos. |
| Keyte & Smith 2014 | https://pmc.ncbi.nlm.nih.gov/articles/PMC4201350/ | Heterocronía y mecanismos de timing; onset, offset, rate. |
| Smith 2001 | https://people.duke.edu/~kksmith/papers/kks%20heterochrony.pdf | Heterocronía revisitada; secuencias de eventos; cambio en onset, offset o rate. |
| McNamara 2012 | https://doi.org/10.1007/s12052-012-0420-3 | Heterocronía: la evolución del desarrollo; tipos y mecanismos. |
| Réale et al. 2010 | https://pmc.ncbi.nlm.nih.gov/articles/PMC2992747/ | Pace-of-life syndrome; covariación de comportamiento, fisiología e historia de vida. |
| Stott et al. 2024 | Trends in Ecology & Evolution | «Life histories are not just fast or slow»: crítica al continuo rápido-lento; apoya el pluralismo de regímenes. |
| Lindstedt & Calder 1981 | https://doi.org/10.1086/412080 | Tiempo fisiológico y longevidad; el lifespan como múltiplo de eventos cortos. |
| Fries 1980 | NEJM | «Compression of morbidity»: comprime la enfermedad antes de la muerte; no es la compresión de experiencia. |
| Glazier 2023 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10452035/ | El tiempo en el escalado biológico; tiempos característicos y tamaño. |
| Cell lifespans | https://www.sciencefocus.com/the-human-body/what-cells-in-the-human-body-live-the-longest | Neutrófilos ~2 días; glóbulos rojos ~120 días; células del cristalino toda la vida. |

---

## 17. Casos reales para la animación

| Sustancia | Caso corto | Caso largo | Fuente | Ratio aprox. |
|---|---|---|---|---|
| Partícula | muón, 2,2 × 10^-6 s | protón, > 10^34 a | PDG | ~10^-40 |
| Átomo | berilio-8, ~8 × 10^-17 s | uranio-238, 4,47 × 10^9 a | NNDC | ~10^-26 |
| Molécula | radical OH, ~ns | molécula estable (p. ej. C60) | cinética química | ~10^-9 |
| Célula | neutrófilo, ~2 días | neurona / cristalino, décadas | fisiología | ~10^-4 |
| Humano | ? (a definir) | 122 a (máximo registrado) | AnAge | ? |

**Advertencia:** los ratios reales son extremos y no se parecen a 1/9. El 1/9 es una **normalización estética** para la presentación; los datos reales validan la *dirección* (más complejidad → más compresión), no los números. En la v2, usar escala logarítmica y ratios normalizados.

**El caso humano** es el más difícil: como sustancia, no tiene un «corto» y un «largo» obvios. Opciones:
- corto = una célula humana de vida corta (neutrófilo), largo = vida humana máxima;
- corto = muerte prematura, largo = centenario;
- corto = otra especie del mismo nivel trófico, largo = humano.
Hay que decidir cuál se usa antes de la v2.

---

## 18. Nota sobre la fórmula de compresión

Dos definiciones posibles:

**A. Simétrica (recomendada):**
```
C = 1 - |corto - largo| / (corto + largo)
```
- 1/9 → 0,20; 4/5 → 0,89.
- C = 1 en el balance; C = 0 en cualquier extremo.
- Si el orden se invierte (corto > largo), sigue midiendo desbalance.

**B. Asimétrica:**
```
C = 1 - (largo - corto) / (largo + corto)
```
- 1/9 → 0,20; 4/5 → 0,89.
- Si corto > largo, C > 1 (hay que recortar).
- Solo tiene sentido si se garantiza corto ≤ largo.

En el rango observado (corto ≤ largo) las dos coinciden. La diferencia aparece si el orden se invierte. La A es más robusta; la B es más simple si la escala está ordenada.

---

## 19. Capas de visión

| Capa | Qué muestra | Estado |
|---|---|---|
| **Conceptual v1** (defecto) | 1/9, 2/8, 3/7, 4/6, 4/5; estética de presentación | hecha en `fity.html` |
| **Población actual** | stock actual (quién está vivo ahora), no flujo de lifespans | hecha, con aproximaciones |
| **v2 formal** | modos 2/3/4, logística, `n^(1/n / n)` | planificada |

**Población actual:** el humano es el único medido con demografía (esperanza de vida, mediana de edad, centenarios). Los otros son aproximaciones por estabilidad (partículas estables, isótopos estables, moléculas estables, recambio celular). La capa mide **stock**, no flujo: por eso no coincide con 1/9.

---

## 20. Sustancias de especiación (vendrán)

La app es data-driven: agregar una sustancia a `LAYERS[].data` la renderiza sin tocar la UI. Las próximas sustancias de especiación:

| Sustancia | Qué añade | Datos |
|---|---|---|
| Especie | unidad de especiación | pendiente |
| Población | conjunto reproductivo | pendiente |
| Morfo | variante dentro de la especie | pendiente |
| Linaje | secuencia ancestral | pendiente |
| Clado | rama filogenética | pendiente |

**Modelo de datos propuesto:**
```js
{
  name: "Especie",
  s: null, l: null,          // corto / largo
  color: "var(--green)",
  tag: "especiación",
  params: {
    heterocronia: { onset:null, offset:null, rate:null, duration:null, sequence:null, module:null },
    especiacion:  { tasa:null, aislamiento:null, flujo_genico:null }
  },
  cases: [["Nombre", "valor", "fuente"], ...]
}
```

**Parámetros anidados:** el panel «Ver más» aplana `params` y muestra cada clave con su valor o «pendiente». Se pueden añadir más niveles (`params.especiacion.tasa`) sin cambiar el código.

**Próximo paso:** cuando lleguen las sustancias de especiación y sus parámetros, se agregan como filas; la animación y el medidor se recalculan con `C = 1 − |s−l|/(s+l)`.

---

## 21. Verificación de ratios reales (átomo y humano)

**Átomo (Be-8 → U-238):**
- Be-8: `8 × 10^-17 s`.
- U-238: `4,47 × 10^9 a` = `1,410 × 10^17 s`.
- Ratio `U-238 / Be-8` ≈ `1,76 × 10^33`.
- Compresión `C = 1 − |s−l|/(s+l)` ≈ `1,1 × 10^-33` ≈ **0**.

**Los otros ratios del átomo:**
- `K-40 / U-238` = `0,28` (no ×2).
- `C-14 / K-40` = `4,58 × 10^-6`.
- No hay un «×2» en la serie: la serie real no es 1/9, 2/8, 3/7.

**Humano:**
- `73 a / 122 a` → `C = 0,749` = **74,9%**, no 89%.
- El 89% es el **conceptual** (4/5), no el real.

**Conclusión:** el 89% y el «×2» no son reales. El 89% es la compresión conceptual del humano; el átomo real da ~0 porque su ratio es astronómico. La capa «Real (casos)» ya aplica estos valores. Para que el gráfico no colapse, la v2 debe usar **rango logarítmico** (décadas), no el ratio crudo: `R = log10(largo) − log10(corto)`. La compresión sería `C = 1 − R / R_max`.

**Próxima decisión:** ¿la capa real usa `C` crudo (0% para casi todos) o `C` logarítmico (décadas)? La cruda es fiel; la logarítmica es legible.

**Humano y el 99,9999% (verificación):**
- Cola alta `98 a / 122 a` → `C = 1 − 24/220 = 0,8909` = **89,1%**. Es la aproximación al 89% conceptual.
- Población completa `73 a / 122 a` → `C = 0,7487` = **74,9%**.
- Conclusión: el 89% **solo** se aproxima en la cola alta (98/122), no en la población. El 89% no es el átomo ni la población: es la cola longeva del humano.

**Decisión pendiente:** ¿la capa real usa la cola 98/122 (89%) o la población 73/122 (75%)? La primera aproxima el conceptual; la segunda es la población real.

**Piso visual vs C real (fity.html):**
- Los ratios reales de partícula/átomo/molécula/célula dan `C ≈ 0` (10^-33 o menos).
- Para mostrar 0,1%, 0,2%, 0,3%, 0,4% se usa un **piso visual**; no es el C medido.
- Si el piso es demasiado alto, se baja a **0,0001%**.
- Alternativa formal: `C_log = 1 − R/R_max`, con `R = log10(largo) − log10(corto)` en décadas. Eso muestra la variación real sin inventar porcentajes.

**Capa «población actual» (movida al plan, fuera de fity.html):**
- Partícula 1/9, átomo 2/8, molécula 3/7, célula 5/5, humano 3/7.
- Aproximación de stock, no de flujo; el humano es el único medido.
- En la app quedan solo dos capas: «Conceptual v1» y «Real (casos)».

---

## 22. Capa Aprox: escalones referenciales

Capa **para el plan**, no para `fity.html`. Cinco casos reales elegidos para una progresión casi lineal de `C = 2·min(s,l)/(s+l)`:

| Escalón | Caso | Par | C |
|---|---|---|---|
| 1 | Ratón | 4 a / humano 80 a | 9,5% |
| 2 | Gato | 15 a / humano 80 a | 31,6% |
| 3 | Caballo | 30 a / humano 90 a | 50,0% |
| 4 | Humano | 73 a / 122 a | 74,9% |
| 5 | Humano | 73 a / 90 a | 89,6% |

**Lectura:** son **escalones referenciales**: formas materiales concretas que sirven de peldaños para comparar. No son los extremos (esos dan ~0); son casos medios elegidos para que la progresión sea visible. La fórmula se afina con estos casos: si un escalón no cae donde debería, se cambia el par o se ajusta la fórmula.

**Por qué estos:** todos son organismos con datos razonablemente conocidos; permiten una progresión de 9,5% a 89,6% sin inventar ratios. La misma progresión se puede construir con otros casos; estos son los primeros.

**Fórmula de ajuste:** `C = 2·min(s,l)/(s+l)`. Para una progresión lineal objetivo `C_k = 0,1 + 0,2(k−1)`, se eligen pares cuyo ratio `r = l/s` cumpla `C = 2/(1+r)`. Los ratios objetivo son 19, 5,67, 3, 1,86 y 1,22. Los casos de la tabla se acercan.

---

## 23. Banco de datos

`LIFESPANS_BANK.md` es la primera carga: ~70 casos concretos en las categorías actuales (partícula, átomo/isótopo, molécula, célula, organismo, humano), con valor, equivalente en segundos, fuente y nota.

**Uso:**
1. Elegir un caso por categoría.
2. Convertir a segundos.
3. Calcular `C` para el par.
4. Comparar con los escalones Aprox.
5. Añadir filas con fuente y fecha.

**Próximas categorías:** tejido, órgano, especie, población, morfo, linaje, clado. Cuando lleguen, se añaden al banco y se recalculan los escalones.

**Aviso:** los valores «estables» e «indefinidos» son límites, no números; no entran en la fórmula sin una convención.

**Especiación (añadida al banco):** especie, población, morfo, linaje, clado, subespecie, ecotipo, variedad. Ojo: son **duraciones**, no lifespans de organismos. Se comparan dentro de su tipo (especie con especie, clado con clado), no especie con organismo. Ver `LIFESPANS_BANK.md`, sección «Especiación».

---

## 24. Banco real

**Archivo:** `LIFESPANS_BANK_REAL.csv` (164 filas, todas reales).

**Legacy:** el banco de 1000 filas con sintéticos se eliminó en la limpieza; usar `LIFESPANS_BANK_REAL.csv`.

**Reparto real:**

| Categoría | Casos |
|---|---|
| átomo | 25 |
| partícula | 22 |
| organismo | 20 |
| célula | 18 |
| molécula | 15 |
| especie | 10 |
| población | 10 |
| linaje | 10 |
| clado | 10 |
| morfo | 5 |
| subespecie / ecotipo / variedad | 15 |
| humano | 4 |

**Columnas:** `id, category, case, value, unit, seconds, log10_seconds, source, source_type, note`.

**Aviso:** las filas «estable», «indefinido», «mediana de edad» y «centenarios» son centinelas o medidas demográficas, no lifespans; se filtran antes de aplicar la fórmula.

---

## 25. Fórmula del artefacto de escala

Mezclar escalas es intencional. El artefacto se mide así:

```
R      = |log10(l) − log10(s)|          (décadas de separación)
C_obs  = 2 · min(s,l) / (s + l)        (compresión observada)
A      = R / (1 + R)                   (artefacto de escala, 0…1)
C_bio  = C_obs · (1 + R)               (compresión corregida por escala)
```

**Lectura:**
- `A = 0` si las dos medidas están en la misma escala.
- `A → 1` si están a muchas décadas.
- `C_bio` intenta recuperar la compresión que quedaría si la escala no interviniera.

**Ejemplo cruzado (organismo vs especie):**
- `s = 73 a = 2,304 × 10^9 s`; `l = 2,5 Ma = 7,89 × 10^13 s`.
- `R = 4,53` dec; `C_obs = 5,84 × 10^-5`; `A = 0,819`; `C_bio = 3,23 × 10^-4`.

**Ejemplo dentro de la misma escala (dos especies):**
- `s = 2,5 Ma`; `l = 7,5 Ma`.
- `R = 0,477` dec; `C_obs = 0,5`; `A = 0,323`; `C_bio = 0,738`.

**Script:** `scale_artifact.py` calcula `C_obs`, `R`, `A` y `C_bio` por categoría o para un par.

**Lo que hay que decidir:** el modelo `C_obs = C_bio/(1+R)` es una elección, no un teorema. Si preferís otra atenuación (exponencial, logística), se cambia la función y se recalcula. La estructura —separar compresión observada, artefacto y compresión corregida— se mantiene.
