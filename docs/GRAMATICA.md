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
`curso` ∈ {nunca_se_afecto, se_normalizo_antes_de_la_medicion} — ver más
abajo, sección "`curso`".

En ambas ramas, además: `generalizacion` (solo rama activa) ∈
{generalizado_a_todas_las_areas, localizado_en_algunas_areas}, y
`actividad_canal_instrumental` ∈ {mantenida, reducida, retirada} — ver
sección anterior.

### recompensa

Rama activa — `VOCAB_RECOMPENSA_ACTIVO`:

| banda | `busqueda` | `valoracion` |
|---|---|---|
| leve | rendimiento_menguante | esfuerzo_por_disfrutar |
| moderada | abandono_progresivo | indiferencia_con_extraneza |
| severa | abandonada | extraneza_tambien_ausente |

Rama sana: `disponibilidad: intacta`, `valoracion: intacta`,
`sostenido_por: el_interes_se_mantiene_sin_necesitar_mas_esfuerzo`, `curso`
∈ {nunca_se_afecto, se_normalizo_antes_de_la_medicion} — ver más abajo.
`disponibilidad: intacta` aparece SIEMPRE (en las dos ramas): el mundo de
este piloto no modela privación de recompensa, solo pérdida de valoración —
distinción central de G2. `actividad_canal_consumatorio` ∈ {mantenida,
reducida, retirada} en ambas ramas.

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

### `curso`: nunca_se_afecto vs. se_normalizo_antes_de_la_medicion

Cuando `control` o `recompensa` leen "ausente" en la medición,
`estructura_experiencia` (bloque sano de esa dimensión) añade `curso` ∈
{nunca_se_afecto, se_normalizo_antes_de_la_medicion}. NO son
intercambiables: "recuperar el disfrute" y "no haberlo perdido nunca" son
experiencias distintas, y colapsarlas en un "ausente" plano borraba esa
diferencia (corrección de vocabulario tras inspección de T1).

Se decide empíricamente, no por mecanismo: ¿esta dimensión, leída con su
banda real (no con el valor crudo de C/R), llegó a cruzar su propia banda
"leve" en ALGÚN bloque de pasos dentro de "periodo_adverso"? Si nunca la
cruzó, `nunca_se_afecto`; si la cruzó y volvió a "ausente" para cuando se
mide, `se_normalizo_antes_de_la_medicion`. Sin periodo adverso (T7),
`nunca_se_afecto` por construcción — no hay nada que haya podido afectarla.

Hallazgo al calcularlo sobre las 8 trayectorias reales (`src/extractor.py::
_curso`): `control` SIEMPRE cruza su banda "leve" durante el periodo adverso
en el mundo bloque, en las 8 — el canal instrumental se resiente en
cualquier mecanismo cuando el mundo deja de responder, locus o no. `recompensa`
en cambio NUNCA la cruza DURANTE el periodo adverso en ninguna trayectoria
donde luego lee "ausente" — no porque R no se mueva (de hecho cae en picado,
`R` mínimo ≈0.07–0.09 en adversidad en las 8), sino porque `anhedonia =
(1−R)·C` exige control relativamente intacto para registrar ("una R baja
arrastrada por la pasividad no cuenta como anhedonia", `measure.py`), y
durante el periodo adverso C TAMBIÉN está cayendo — se enmascaran mutuamente.
Por eso T1 (locus=control puro) lee `la_recompensa_nunca_se_afecto`: no es
que R no se moviera (si se movió, y mucho), es que el fenotipo de recompensa
nunca llegó a hacerse visible en ningún punto de la trayectoria — muy
distinto del "se recuperó" que sugería la redacción anterior.

### `asimetria`

Cuando `control` y `recompensa` tienen bandas distintas de "ausente"/"no
ausente" entre sí, `patron_temporal` añade `asimetria`, construida a partir
de `curso` de la dimensión que SÍ lee "ausente" (para no repetir la lógica
en dos sitios) ∈ {la_recompensa_nunca_se_afecto,
la_recompensa_se_normalizo_antes_que_el_control, el_control_nunca_se_afecto,
el_control_se_normalizo_antes_que_la_recompensa}. El eje central de T8 (ver
`docs/T8_detalle.md`, único caso del set con `el_control_se_normalizo_antes_
que_la_recompensa` — el "convaleciente": recuperó primero lo instrumental,
la capacidad hedónica todavía rezagada), pero el campo puede aparecer en
cualquier trayectoria con esa disociación — p. ej. T1/T3/T5 (mecanismo con
locus en control puro: `la_recompensa_nunca_se_afecto`) o T2 (locus en
recompensa: `el_control_se_normalizo_antes_que_la_recompensa`, porque C SÍ
se resintió durante la adversidad aunque no sea el locus del mecanismo, y
para la medición ya se había normalizado).
