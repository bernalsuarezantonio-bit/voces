# Gramática — de sustrato (motor) a narrativa

> Documento normativo. El extractor de capa 1 (`src/extractor.py`) lo
> implementa; nada en este proyecto lo contradice. Copia fiel del documento
> que fijó el usuario, más un apéndice (al final) con los cortes numéricos de
> banda derivados de los umbrales sellados del proyecto madre.

## Principios transversales

**P1 — Se verbalizan creencias, no recuentos.** El sustrato contiene estados
epistémicos, no logs. Un C bajo no se narra como "fracasé doce veces" sino
como la creencia resultante: "da igual lo que haga". El evento concreto puede
aparecer, pero siempre ya interpretado — como evidencia que el sujeto cita
para su creencia, no como hecho neutro. Esto es lo que decidimos en el último
intercambio y es la regla madre.

**P2 — Prohibición de vocabulario clínico y de introspección mecanística.**
La narrativa no puede contener etiquetas diagnósticas ("deprimido",
"anhedonia", "indefensión") ni auto-teoría psicológica ("creo que he
aprendido que no controlo") — los pacientes reales no hablan en constructos;
hablan en contenidos. El mecanismo debe inferirse del habla, nunca leerse en
ella. Si el mecanismo es nombrable desde el texto, la traducción ha
fracasado.

**P3 — Gradación obligatoria.** El sustrato es continuo; la gramática debe
mapear intensidades, no binarios. C=0.5 y C=0.15 tienen que sonar distinto.
Tres bandas por dimensión (leve/moderada/severa) con marcadores distintos por
banda — ver apéndice para los cortes concretos.

**P4 — Lo inventable está acotado.** El LLM puede inventar: dominio
(trabajo/pareja/salud/estudios), circunstancias, nombres, detalle sensorial,
registro sociolingüístico. No puede inventar: la estructura de la
experiencia, el curso temporal, la relación esfuerzo-resultado, qué le
importa al sujeto y cuánto. La ropa es libre; el esqueleto viene dado.

**P5 — Invertibilidad como criterio de validez.** La gramática es buena si el
mapeo es aproximadamente invertible: un juez ciego (humano o el pipeline
LingSign) debería poder recuperar las coordenadas aproximadas del sustrato
desde el texto. Esto convierte la validación en un experimento medible, no en
una impresión.

## Reglas por dimensión

**G1 — Control bajo (C↓, desesperanza).** La narrativa debe contener las tres
piezas de la estructura: (i) esfuerzo real y repetido — el sujeto intentó
cosas, concretas, más de una vez; (ii) desconexión visible entre esfuerzo y
resultado — lo que pasó no varió con lo que hizo; (iii) la generalización
como creencia — "para qué", "da igual", "no depende de mí". Prohibido:
narrar pasividad sin historia de esfuerzo previo (eso sería apatía, no
indefensión — la indefensión es post-esfuerzo por definición); atribuir los
fracasos a causas específicas y externas controlables ("era ese jefe") si C
es bajo — la atribución del sujeto debe ser consistente con la creencia
generalizada. Gradación: leve = duda ("últimamente parece que nada sale");
moderada = expectativa negativa por defecto ("ya sé cómo va a acabar");
severa = renuncia anticipatoria — ni siquiera se plantea intentar, y el "para
qué" ya no es queja sino obviedad dicha sin énfasis.

**G2 — Recompensa baja (R↓, anhedonia).** Estructura obligatoria: (i)
inventario de lo que antes importaba — actividades, personas, placeres
concretos que tenían valor; (ii) disponibilidad intacta — siguen ahí,
accesibles, nadie se los quitó; (iii) valoración caída — están y no dicen
nada. Esta tripleta es la que distingue anhedonia de privación: si la
narrativa cuenta que perdió acceso a lo que le gustaba, está narrando pérdida
ambiental, no R↓. Prohibido: tristeza como sustituto ("me pone triste") — la
anhedonia prototípica es ausencia, no dolor; el marcador es la indiferencia
descrita con extrañeza ("antes esto me encantaba; ahora lo miro y nada").
Gradación: leve = esfuerzo por disfrutar con rendimiento menguante; moderada
= abandono progresivo de actividades sin drama; severa = la extrañeza
desaparece también — ya ni recuerda que aquello importaba, lo menciona solo
si se le pregunta.

**G3 — Sesgo negativo (Beck, negatividad).** Distinto de los dos anteriores
en un punto crucial: no se narra un contenido, se narra un filtro.
Estructura: los eventos de la historia deben incluir resultados
objetivamente mixtos o positivos que el sujeto reinterpreta a la baja — el
éxito descontado ("tuve suerte", "el listón estaba bajo"), el cumplido
desactivado ("lo dicen por decir"), el fallo sobregeneralizado a identidad
("soy así"). La firma es la asimetría de procesamiento, y la narrativa debe
darle al lector la evidencia para verla: tiene que contener los hechos Y su
distorsión, de modo que el desajuste sea visible. Prohibido: un mundo
narrado donde todo es objetivamente malo — eso haría la negatividad
indistinguible de percepción correcta de un mal mundo; se necesita que el
mundo desmienta parcialmente al sujeto. Exigencia técnica para el prompt: al
LLM hay que darle los resultados brutos y el sesgo por separado, para que
construya el desajuste.

**G4 — Rumiación.** La más difícil porque no es un contenido sino una
dinámica del discurso, y por eso la gramática legisla sobre la forma del
habla, no sobre la historia: (i) recursividad — el discurso vuelve a los
mismos puntos sin avanzar, retoma lo ya dicho con variaciones mínimas; (ii)
foco en causas y significados, no en soluciones — "por qué me pasa esto a
mí", "qué dice esto de mí", nunca "qué hago mañana"; (iii) ocurre en el hueco
de la acción — el sujeto describe rumiar precisamente cuando no está
haciendo (noches, domingos, el quedarse en casa), coherente con el gate
"not acted". Propiedad amplificadora con traducción directa: en un perfil
rumiación+iniciador, la rumiación debe aparecer masticando el contenido del
iniciador (dándole vueltas a los fracasos si va con el perfil de control
bajo, a los defectos propios si va con el perfil de sesgo negativo) — no
como tema independiente. Rumiación sola (fenotipo parcial): la dinámica
recursiva presente pero sobre malestar difuso, sin la estructura completa de
G1/G2/G3.

## Reglas de patrón temporal (las cuatro familias)

La biografía debe tener la forma de la adversidad del sustrato.

- **Bloque:** un periodo negro delimitado y nombrable ("desde marzo hasta el
  verano"), con antes y después reconocibles.
- **Distribuida:** golpes sueltos sin patrón, y — marcador clave — la
  imposibilidad de fechar el inicio ("no sabría decirte cuándo empezó").
- **Intermitente:** ciclos con esperanza renovada y recaída — la narrativa
  debe contener los momentos de "parecía que remontaba" seguidos de la
  vuelta, porque esa estructura de esperanza-decepción es lo que distingue la
  intermitencia por dentro.
- **Crónica difusa:** sin eventos citables en absoluto — desgaste sin
  episodios; el sujeto no puede señalar qué le pasó, solo que todo cuesta
  más; prohibido darle un evento precipitante claro.

Y la asimetría C-rápido/R-lento post-adversidad, hallazgo del motor y que
debe oírse: un agente medido tras la ventana limpia con C recuperado y R
rezagado narra en presente funcional y pasado hedónico — "ya estoy otra vez
con todo, hago mis cosas, funciono... pero es como si lo hiciera otro; no me
llega". Ese perfil — capaz otra vez, sin que importe — es la voz de la
asimetría, y si los jueces ciegos lo detectan, se valida la firma dinámica en
lenguaje.

## Regla del sano (control negativo)

El agente sano que atravesó adversidad debe poder contar la misma adversidad
sin fenotipo: el mismo periodo malo narrado con atribuciones específicas y
externas, esfuerzo que retomó, disfrute recuperado. Esto es imprescindible en
el set de prueba: si los jueces no distinguen al sano-que-sufrió del
enfermo, la gramática no separa evento de secuela — el error de medida que ya
se aprendió en el proyecto madre, ahora en versión lingüística.

---

## Apéndice — cortes numéricos de banda

### `off_max` y `on_min` no son el mismo tipo de frontera

Los umbrales están **sellados** en el proyecto madre
(`docs/PREREGISTRO_v2.md` del repo `motor-falsacion`, tag
`v2.0-mechanism-frozen`/`v2.1-prereg-sealed`), globales para las 4 familias de
mundo: `desesperanza on_min=0.28`, `anhedonia on_min=0.55`,
`pasividad off_max=0.45`, `negatividad off_max=0.25 / on_min=0.45`.

Es tentador tratar `off_max` y `on_min` como el mismo punto con dos nombres.
No lo son:

- **`on_min`** es una garantía **POSITIVA**, validada contra la distribución
  del mecanismo cuya dimensión es el locus: por encima, el mecanismo-locus
  ya se separa de `null` (p1(mecanismo) > on_min). Es el punto de entrada
  fiable al fenotipo.
- **`off_max`** es una garantía **NEGATIVA**, validada solo contra `null`:
  por debajo, `null` queda fuera (p99(null) ≤ off_max). No dice nada sobre
  dónde empieza el fenotipo — solo dónde termina, con certeza, la ausencia.

El motor madre publicó **ambos** puntos únicamente para `negatividad`
(off_max=0.25, on_min=0.45): entre los dos hay una **zona muerta**,
[0.25, 0.45), que no está validada ni como sana ni como activa. Para
`desesperanza` y `anhedonia` publicó solo `on_min` (no hizo falta un
`off_max` aparte: el propio `on_min` ya separa a `null`). Para `pasividad`
publicó **solo `off_max`** — y aquí está el punto que motivó esta revisión:
**no hay `on_min` sellado para pasividad**. Todo lo que hay por encima de
0.45 no está validado como "fenotipo positivo" en el sentido en que sí lo
están control/recompensa/sesgo — es simplemente "no descartable como sano".
Las bandas de pasividad por encima de `off_max` son, por tanto,
**exploratorias, de menor confianza que las de control/recompensa/sesgo** —
esto se documenta explícitamente porque cambia cómo debe leerse
`creencias.pasividad` frente a las otras tres dimensiones.

### `on_min` es umbral de DETECCIÓN, no de SEVERIDAD → frontera ausente/leve

Punto conceptual que fija cómo se ancla toda la gradación de este proyecto.
La especificación inicial de `voces` decía "la banda severa arranca en los
umbrales sellados". **Se sustituye por corrección** (no por conveniencia ni
por ajuste a los datos de ninguna trayectoria — la decisión es sobre el
CONCEPTO): aquella redacción confundía dos cosas distintas.

`on_min` es, en el motor madre, el umbral de **DETECCIÓN** del fenotipo: el
punto que separa `null` del mecanismo (p99(null) < on_min < p1(mecanismo)).
Es donde el fenotipo se vuelve *distinguible del sano* — es decir, donde
*aparece*. No es un umbral de **SEVERIDAD**. Algo recién detectable es
**leve**, no grave. Anclar "severa" en on_min habría mapeado la mera
aparición del fenotipo a su banda más grave, que es un error de concepto:
colapsaría toda la gradación (casi todo lo presente sería "severa") y
contradiría P3.

Por tanto `on_min` (o `off_max` donde sea la única cota) es correctamente la
frontera **ausente → leve**, y los tres tramos activos `[on_min, 1]` se
parten en tercios (leve / moderada / severa). Esto preserva a la vez la
regla del sano en las 4 dimensiones (todo lo que el motor madre certifica
como no-distinguible-de-null queda en "ausente") y la gradación de P3.
Consecuencia registrada del caso que motivó la revisión: anhedonia 0.720 →
**moderada** (no severa), y es el resultado correcto bajo este anclaje.

> **Nada de esto toca los umbrales SELLADOS del prereg v2.** Los `on_min` /
> `off_max` del motor madre siguen siendo exactamente lo que sellaron —
> fronteras de detección null/mecanismo— y NO se mueven. `voces` es
> exploratorio y solo añade, por ENCIMA de esas cotas, una gradación
> INTERNA (leve/moderada/severa) para la capa narrativa. Los umbrales
> sellados no se re-anclan: se *interpretan* (on_min = ausente/leve). El
> umbral diagnóstico del motor madre y la gradación narrativa de voces son
> dos capas separadas; esta segunda no tiene ningún estatus preregistrado.

### Fórmula (`src/extractor.py::banda`)

Con ambos puntos sellados y distintos (caso `negatividad`):

- **ausente**: valor < `off_max`
- **leve**: `off_max` ≤ valor < `on_min` (la zona muerta — se trata como su
  propia banda "leve" en vez de forzarla a ausente o a moderada; no hay
  evidencia sellada para ponerla en ninguna de las dos)
- **moderada**: `on_min` ≤ valor < `on_min` + (1 − `on_min`)/2
- **severa**: valor ≥ `on_min` + (1 − `on_min`)/2

Con un solo punto sellado (`control`/`recompensa`, solo `on_min`; o
`pasividad`, solo `off_max` — ese único punto hace de frontera única,
`ancla`, y el resto del rango se parte en TERCIOS):

- **ausente**: valor < `ancla`
- **leve**: `ancla` ≤ valor < `ancla` + (1 − `ancla`)/3
- **moderada**: `ancla` + (1 − `ancla`)/3 ≤ valor < `ancla` + 2·(1 − `ancla`)/3
- **severa**: valor ≥ `ancla` + 2·(1 − `ancla`)/3

(Primer intento descartado, para que quede constancia: partir `on_min` por
la mitad para separar ausente/leve. Se probó y falló la propia regla del
sano — el ruido de fondo de `null`, que fluctúa justo por debajo de
`on_min`, caía en "leve" en vez de "ausente" en T2/T6/T7. Corrección, no
ajuste cosmético: `on_min`/`off_max` (según cuál esté sellado) pasó a marcar
el corte ausente/leve completo, no su mitad.)

Con los valores sellados de este piloto:

| Dimensión         | ausente | leve             | moderada         | severa    |
|-------------------|---------|------------------|-------------------|-----------|
| control (desesp.) | < 0.28  | [0.28, 0.52)     | [0.52, 0.76)      | ≥ 0.76    |
| recompensa (anh.) | < 0.55  | [0.55, 0.70)     | [0.70, 0.85)      | ≥ 0.85    |
| pasividad*        | < 0.45  | [0.45, 0.633)    | [0.633, 0.817)    | ≥ 0.817   |
| sesgo_valorativo  | < 0.25  | [0.25, 0.45)     | [0.45, 0.725)     | ≥ 0.725   |

\* pasividad: bandas por encima de `off_max` exploratorias, sin `on_min`
sellado — ver arriba.

Estos cortes viven en código en `src/extractor.py::UMBRALES`/`banda()` y no
se recalculan por familia de mundo — igual que el umbral madre, son
globales.

La banda de "bucle autofocalizado" (dinámica de rumiación) NO tiene umbral
sellado por el motor madre — no la midió. Este proyecto deriva un corte
propio, EXPLORATORIO, a partir de la magnitud de erosión de control que se
observa específicamente durante los huecos de acción (ni canal instrumental
ni consumatorio actuaron): esa erosión es exactamente 0 en los mecanismos
sin este componente (el control se congela cuando no se actúa) y negativa,
en un rango estrecho y repetible entre semillas (~-0.0006 a -0.0009 en el
piloto), en los que sí lo tienen. Corte: 0 = ausente; < 7e-4 = leve; < 9e-4
= moderada; ≥ 9e-4 = severa. Vive en `src/extractor.py::BUCLE_CORTES`.

### Por qué "control: severa" y "pasividad: leve" pueden coexistir (T1)

No es un bug de anclaje. Son dos causas independientes, ambas reales:

1. **`pasividad` no tiene `on_min` sellado** (ver arriba): su banda "leve"
   por encima de 0.45 es de menor confianza por diseño, no una severidad
   comparable a la de `control`.
2. **`pasividad` mezcla los dos canales; `control` no.** `pasividad` viene
   de `1 − engagement`, y `engagement = 0.5·(intento_instrumental +
   busqueda_de_premio)` — la media de AMBOS canales, promediada además
   sobre los 600 pasos completos de "periodo_posterior" (así lo calcula
   `measure.phenotype` del motor madre, sin tocar). `control` en cambio se
   lee de `C_final`, el promedio del ÚLTIMO TERCIO únicamente. En T1
   (`outputs/T1.json` → `_evidencia_interna`): el canal instrumental cae de
   0.82 (basal) a 0.18 en la ventana de medición — retirada real y fuerte
   (`actividad_canal_instrumental: "retirada"`) — pero el canal
   consumatorio se mantiene en 0.975 frente a un basal de 0.98
   (`actividad_canal_consumatorio: "mantenida"`), porque R nunca fue el
   locus de este mecanismo. Al promediar ambos canales sobre una ventana
   más ancha, el canal intacto diluye al colapsado: pasividad cruda ≈0.54
   (banda "leve"), aunque el canal que sí importa para "control" está casi
   apagado. Es justamente la arquitectura multicanal del motor v2 (pensada
   para que control y recompensa no se contaminen entre sí) la que produce
   este contraste — y es la razón por la que `estructura_experiencia`
   ahora expone `actividad_canal_instrumental`/`actividad_canal_consumatorio`
   por separado en vez de apoyarse solo en la `pasividad` agregada.

---

## Apéndice — vocabulario cerrado de `estructura_experiencia`

P1 dice que se verbalizan creencias, no recuentos. Eso es una restricción de
INTERFAZ, no solo de contenido: `estructura_experiencia` no puede llevar
métricas (recuentos, tasas, deltas) como si fueran ellas la experiencia — la
experiencia es el descriptor cualitativo que esa métrica JUSTIFICA. Por eso
cada campo verbalizable de `estructura_experiencia` toma su valor de un
vocabulario CERRADO (las listas de abajo — nada fuera de esta lista), y el
número que lo produjo se conserva aparte, en el campo hermano
`_evidencia_interna` de cada bloque, con la clave `no_verbalizable: true`.
La capa narrativa lee el vocabulario; el equipo lee `_evidencia_interna`
para auditar. `validar_esqueleto.py` comprueba mecánicamente que ningún
número o booleano se cuela fuera de `_evidencia_interna`.

Toda dimensión — sana o no — tiene bloque en `estructura_experiencia`. La
salud se declara en positivo (regla del sano, ver arriba): no es la ausencia
del bloque, es un bloque con su propio vocabulario.

### control

Rama activa (banda leve/moderada/severa) — `VOCAB_CONTROL_ACTIVO`:

| banda | `creencia` | `esfuerzo` | `conexion_esfuerzo_resultado` |
|---|---|---|---|
| leve | duda_incipiente | persiste_con_vacilacion | parcialmente_desconectada |
| moderada | expectativa_negativa_por_defecto | selectivo_elige_donde_intentar | desconectada |
| severa | renuncia_anticipatoria | retirado_del_intento | desconectada |

Rama sana (banda ausente): `creencia: conexion_esfuerzo_resultado_intacta`,
`sostenido_por: los_reveses_se_atribuyen_a_causas_puntuales_y_externas`,
`curso` ∈ {nunca_se_afecto, se_normalizo_antes_de_la_medicion} — el control
solo se reporta con `curso` en la rama sana, y su arco es binario (nunca / se
normalizó): no hay rasgo de control pre-basal en el piloto ni análogo
ambiental de privación (ver sección "`curso`").

En ambas ramas, además: `generalizacion` (solo rama activa) ∈
{generalizado_a_todas_las_areas, localizado_en_algunas_areas}, y
`actividad_canal_instrumental` ∈ {mantenida, reducida, retirada} — ver
sección "actividad de canal". El canal instrumental NO recibe el descriptor
`deprimida_desde_el_inicio` (es exclusivo del consumatorio; ver allí).

### recompensa

Rama activa — `VOCAB_RECOMPENSA_ACTIVO`:

| banda | `busqueda` | `valoracion` |
|---|---|---|
| leve | rendimiento_menguante | esfuerzo_por_disfrutar |
| moderada | abandono_progresivo | indiferencia_con_extraneza |
| severa | abandonada | extraneza_tambien_ausente |

Rama sana: `disponibilidad: intacta`, `valoracion: intacta`,
`sostenido_por: el_interes_se_mantiene_sin_necesitar_mas_esfuerzo`.

A diferencia de control, **recompensa lleva `curso` en AMBAS ramas** (activa
y sana): el arco (rasgo vs. episodio) es el discriminador del eje de premio
(ver `docs/DISENO_PILOTO.md`), y en la rama activa distingue una anhedonia de
rasgo (T2) de una privación aún no resuelta (T8). `curso` ∈ {nunca_se_afecto,
cayo_durante_la_adversidad_y_se_recupero, cayo_durante_la_adversidad_y_persiste,
deprimida_desde_el_inicio_de_la_ventana}, evaluado sobre la latente R
desenmascarada (regla de latentes, más abajo).

`disponibilidad: intacta` aparece SIEMPRE (en las dos ramas): el mundo de
este piloto no modela privación de recompensa PERMANENTE, solo pérdida de
valoración; la privación TRANSITORIA del bloque la captura `curso`, no
`disponibilidad`. Distinción central de G2. `actividad_canal_consumatorio` ∈
{mantenida, reducida, retirada, **deprimida_desde_el_inicio**} — el cuarto
valor es exclusivo de este canal (ver sección "actividad de canal").

### sesgo_valorativo (`lectura`) — `VOCAB_SESGO`

| banda | `lectura` |
|---|---|
| ausente | acorde_a_los_hechos |
| leve | exitos_minimizados_ocasionalmente |
| moderada | exitos_descontados_sistematicamente |
| severa | exitos_interpretados_como_fracasos |

Presente en las 8 trayectorias (también cuando la banda es "ausente" — se
declara la lectura sana). Solo en T3/T5, además, el par
`hechos_brutos_vs_sesgo` (fuera de `estructura_experiencia`, ver el cuerpo
principal de este documento, regla G3) trae `hechos_brutos.frecuencia_objetiva`
∈ {predominan_los_exitos, resultados_mixtos, predominan_los_fracasos} junto
a la misma `lectura`, para que la capa narrativa construya el desajuste.

### bucle_autofocalizado

| banda | `dinamica` |
|---|---|
| leve | vuelve_ocasionalmente_sobre_lo_mismo |
| moderada | recursividad_marcada_en_los_huecos_de_accion |
| severa | recursividad_dominante_consume_el_hueco_de_accion |

Rama activa añade `foco: afecta_el_control_no_la_recompensa` (coherencia
G4). Rama sana (ausente): `dinamica: sin_bucle_autofocalizado`,
`hueco_de_accion: se_resuelve_sin_rumiar`.

---

## Apéndice — tiempo humano (`patron_temporal`)

P4: la plantilla nunca ve pasos de simulación. `patron_temporal` solo
expone frases de tiempo humano fuera de `_evidencia_interna`; los pasos
crudos (`inicio_periodo_adverso_paso`, `fin_periodo_adverso_paso`,
`paso_de_medicion`) viven exclusivamente en `_evidencia_interna`.
`validar_esqueleto.py` rechaza cualquier fichero que exponga esas claves
fuera de ahí.

**Convención fija:** 1 paso de simulación = 1 día (`DIAS_POR_PASO` en
`src/extractor.py`). Es una convención, no una medida — se elige porque
cada paso es "una ocasión de enfrentarse a algo que importa", que para un
humano ocurre aproximadamente a diario, y porque da duraciones de bloque
(200 pasos ≈ 7 meses) del orden de lo que G1-G4 describen como "bloque" (p.
ej. "de marzo al verano").

**Redondeo** (`_humaniza_dias`), de más a menos preciso:

| días | expresión |
|---|---|
| < 45 | "una semana" / "unas N semanas" (N = redondeo a semanas) |
| 45–329 | "un mes" / "unos N meses" (N = redondeo a meses de 30 días) |
| 330–549 | "aproximadamente un año" |
| ≥ 550 | "aproximadamente N años" o "N años y medio" (redondeo al medio año) |

Dos campos usan esta convención: `duracion_periodo_adverso` (del inicio al
fin del periodo adverso) y `tiempo_desde_fin_de_adversidad_hasta_medicion`
(del fin del periodo adverso al PUNTO MEDIO de la ventana de medición). Con
el mundo bloque estándar del piloto (adverso = 200 pasos, medición =
últimos 200 de 600), el segundo campo da "un año y medio" — refleja que
`measure.phenotype` (motor madre) mide bien entrada la ventana limpia
W_clean=600, no inmediatamente tras el final de la adversidad. T8, que mide
antes (paso 300 de "periodo_posterior" en vez del último tercio), da en
cambio "unos 10 meses" — la diferencia entre ambos campos ES la ventana de
medición distinta, traducida a tiempo humano en vez de a números de paso
(ver `docs/T8_detalle.md`).

### Regla: `curso` se evalúa sobre LATENTES; las bandas sobre el fenotipo

Las **bandas de presentación** (`creencias.*`) se leen de la dimensión
FENOTÍPICA tal como la mide el motor madre (desesperanza, anhedonia,
pasividad, negatividad). El **`curso`** de una dimensión —¿cayó y se
recuperó, o nunca se afectó?— se evalúa en cambio sobre la LATENTE (C para
control, R para recompensa). Dos razones:

1. La voz verbaliza experiencia interna (P1): el curso es una afirmación
   sobre lo que le pasó a la persona por dentro, no sobre lo que un
   instrumento habría puntuado en un momento dado.
2. La anhedonia fenotípica `(1−R)·C` está ENMASCARADA cuando C está hundido
   (ver `docs/HALLAZGOS.md`, H1): un déficit latente real de R se lee como
   cero mientras el control esté colapsado. Evaluar el curso de recompensa
   sobre la anhedonia fenotípica diría "la recompensa nunca se afectó" en
   T1/T3/T5 — falso: R cayó a mínimos ~0.07–0.09 durante el bloque. Para
   desenmascarar, la latente R se evalúa con C sano: `(1−R)·C_basal`.

### Regla: actividad de canal se mide contra REFERENCIA SANA, no contra basal

`actividad_canal_instrumental` y `actividad_canal_consumatorio` NO se comparan
contra el basal del propio agente, sino contra la tasa de uso de ese canal en
un agente SANO (`null`, misma semilla y fases, fase basal). Motivo: en un
mecanismo con locus de premio (lewinsohn/T2) el canal consumatorio ya está
hundido DENTRO del basal (R colapsa al suelo ambiental hacia t≈75–100, antes
de cualquier adversidad; ver `docs/HALLAZGOS.md` H3). Compararse contra el
propio basal daría "mantenida" a un canal que en realidad lleva muerto desde
el inicio de la ventana — el descriptor mentiría. Contra la referencia sana,
el canal consumatorio de T2 (0.09 vs ~0.96 del sano) es correctamente muy
bajo.

Valores: `{mantenida, reducida, retirada, deprimida_desde_el_inicio}` según la
razón medición/referencia-sana (≥0.75 mantenida; ≥0.35 reducida; por debajo:
`deprimida_desde_el_inicio` si la latente ya estaba deprimida en basal — solo
aplica al **canal consumatorio**; `retirada` en otro caso). El canal
instrumental no usa `deprimida_desde_el_inicio`: seligman eroda algo el
control en basal (ver H3), pero su colapso es de episodio (bloque), no de
rasgo, y forzar ese descriptor sería falso positivo.

### Regla: `curso` se evalúa sobre LATENTES; las bandas sobre el fenotipo

Las **bandas de presentación** (`creencias.*`) se leen de la dimensión
FENOTÍPICA tal como la mide el motor madre. El **`curso`** —el arco temporal
de la dimensión— se evalúa sobre la LATENTE (C para control, R para
recompensa). Dos razones:

1. La voz verbaliza experiencia interna (P1): el curso es una afirmación
   sobre lo que le pasó a la persona por dentro, no sobre lo que un
   instrumento habría puntuado en un momento dado.
2. La anhedonia fenotípica `(1−R)·C` está ENMASCARADA cuando C está hundido
   (`docs/HALLAZGOS.md` H1): un déficit latente real de R se lee como cero
   mientras el control esté colapsado. Para desenmascarar, la latente R se
   evalúa con C sano: `(1−R)·C_basal`.

### `curso`: cinco valores (arco temporal de la latente)

`control` reporta `curso` solo en su rama sana (arco binario). `recompensa`
lo reporta en AMBAS ramas (el arco rasgo-vs-episodio es el discriminador del
eje de premio; ver `docs/DISENO_PILOTO.md`). Criterios sobre la latente
desenmascarada: ¿estaba ya sobre `on_min` AL FINAL DEL BASAL? ¿cruzó `on_min`
durante el bloque? ¿está ausente a la medición?

- **nunca_se_afecto** (sano-estable): la latente no cruzó su banda en ningún
  momento. Piloto: T7 (sin adversidad), ambos ejes.
- **cayo_durante_la_adversidad_y_se_recupero** (privación reversible, solo
  recompensa): R sana en basal, cayó en el bloque, recuperada a la medición.
  Semántica **G2**: caída en-bloque = PRIVACIÓN ambiental (no había premio
  que obtener), NO pérdida de valoración. Se narra "entonces no había de qué
  disfrutar", no "se me apagó". Piloto: recompensa de T1/T3/T4/T5/T6.
- **cayo_durante_la_adversidad_y_persiste** (privación aún no resuelta, solo
  recompensa): igual, pero a la medición sigue caída (recuperación en curso).
  Piloto: recompensa de **T8** (el convaleciente; ver `docs/T8_detalle.md`).
- **deprimida_desde_el_inicio_de_la_ventana** (rasgo, sin "antes", solo
  recompensa): R ya estaba en suelo AL FINAL DEL BASAL, antes del bloque. No
  hay episodio. Se vive como "nunca he sido de disfrutar", no como "se me
  apagó". Distinto de `nunca_se_afecto` (esa NO cruzó banda; esta SÍ, pero
  desde antes de cualquier adversidad observable) y de la privación
  reversible (esa tuvo un "antes" sano). Piloto: recompensa de **T2**.
- **se_normalizo_antes_de_la_medicion** (solo control): C cayó en el bloque y
  se recuperó. No es privación (el control no es recurso ambiental); es un
  déficit de expectativa de control que se resolvió. Piloto: control de
  T2/T4/T6/T8.

La diferencia semántica clave (pedida explícitamente): un R en suelo desde el
basal se vive como **"nunca he sido de disfrutar"** (rasgo), no como **"se me
apagó"** (privación/episodio). La razón por la que control y recompensa
reciben valores distintos ante una caída-en-bloque es principiada: G2 trata la
pérdida de acceso al premio como ambiental por definición; el control no tiene
análogo ambiental.

### `asimetria`

Cuando `control` y `recompensa` difieren (una activa, otra ausente),
`patron_temporal` añade `asimetria`. Distingue una CARRERA DE RECUPERACIÓN
(ambos ejes tuvieron episodio; uno se recuperó antes) de un contraste
EPISODIO-vs-RASGO (que no es una carrera). Valores ∈
{la_recompensa_nunca_se_afecto, la_recompensa_se_recupero_antes_que_el_control,
el_control_nunca_se_afecto, el_control_se_normalizo_antes_que_la_recompensa,
recompensa_de_rasgo_con_control_solo_transitorio}:

- **T1/T3/T5** (locus control): recompensa ausente con curso privación-
  recuperada, control aún activo → `la_recompensa_se_recupero_antes_que_el_
  control`. La privación de premio se levantó al volver el mundo; el control
  persiste (es el locus).
- **T8** (recuperación sana): control ausente (se_normalizó), recompensa aún
  activa con curso `cayo_...persiste` → `el_control_se_normalizo_antes_que_la_
  recompensa`. Carrera de recuperación real: ambos ejes cayeron en el bloque,
  el control se recuperó primero, la capacidad hedónica va rezagada (el
  convaleciente).
- **T2** (locus recompensa, RASGO): control ausente (episodio transitorio
  resuelto), recompensa activa con curso `deprimida_desde_el_inicio` →
  `recompensa_de_rasgo_con_control_solo_transitorio`. **NO** es una carrera de
  recuperación: la recompensa nunca estuvo "arriba" dentro de la ventana, no
  hay recuperación pendiente. Por eso NO se usa aquí
  `el_control_se_normalizo_antes_que_la_recompensa` (que implicaría que la
  recompensa está recuperándose, como en T8) — la distinción T2/T8 es
  justamente el punto del eje de arco (ver `docs/DISENO_PILOTO.md`).

(Las variantes `..._nunca_se_afecto` quedan para trayectorias sin adversidad
previa del eje ausente; no se dan en el piloto salvo T7, que no entra aquí
porque no tiene disociación entre ejes.)
