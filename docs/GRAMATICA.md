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

Los umbrales ON/OFF están **sellados** en el proyecto madre
(`docs/PREREGISTRO_v2.md` del repo `motor-falsacion`, tag
`v2.0-mechanism-frozen`/`v2.1-prereg-sealed`), globales para las 4 familias de
mundo: `desesperanza on_min=0.28`, `anhedonia on_min=0.55`,
`pasividad off_max=0.45`, `negatividad off_max=0.25 / on_min=0.45`. Ese
documento publica un único punto de corte fiable por dimensión — el punto
donde el mecanismo con esa dimensión como locus ya se separa de `null` — no
dos. Para no inventar un segundo corte sellado que no existe, este proyecto
define sus tres bandas partiendo el eje en dos mitades sucesivas a partir de
ese único punto publicado (llamado `on_min` de aquí en adelante; para
pasividad, cuyo único valor publicado es `off_max`, se usa ese mismo valor en
el rol de `on_min`):

### Cortes que implementa el código (los que mandan)

Primer intento descartado: partir `on_min` por la mitad para separar
ausente/leve. Se probó y falló la propia regla del sano — con ese corte, el
ruido de fondo de `null` (que fluctúa justo por debajo de `on_min`, que es
precisamente donde el motor madre validó que cae su p99) caía en la banda
"leve" en vez de "ausente" en varias trayectorias de control (T6/T7/T2),
contradiciendo el propio criterio del motor madre: por debajo de `on_min`
la distribución de `null` YA SEPARA de la del mecanismo, así que no hay
razón para reservar un tramo "leve" ahí — es literalmente el rango donde el
sano vive. Corrección (no ajuste cosmético; cambia el resultado de T2/T6/T7
de "leve" a "ausente", que es lo correcto): `on_min` marca el corte
ausente/leve, y el tramo restante `[on_min, 1]` se parte en TERCIOS para
leve/moderada/severa:

- **ausente**: valor < `on_min`
- **leve**: `on_min` ≤ valor < `on_min` + (1 − `on_min`)/3
- **moderada**: `on_min` + (1 − `on_min`)/3 ≤ valor < `on_min` + 2·(1 − `on_min`)/3
- **severa**: valor ≥ `on_min` + 2·(1 − `on_min`)/3

Con los umbrales sellados de este piloto (`desesperanza on_min=0.28`,
`anhedonia on_min=0.55`, `pasividad off_max=0.45` — se usa como `on_min` de
pasividad por ser la única cota publicada —, `negatividad on_min=0.45`):

| Dimensión     | ausente     | leve            | moderada        | severa    |
|---------------|-------------|-----------------|------------------|-----------|
| desesperanza  | < 0.28      | [0.28, 0.52)    | [0.52, 0.76)     | ≥ 0.76    |
| anhedonia     | < 0.55      | [0.55, 0.70)    | [0.70, 0.85)     | ≥ 0.85    |
| pasividad     | < 0.45      | [0.45, 0.633)   | [0.633, 0.817)   | ≥ 0.817   |
| negatividad   | < 0.45      | [0.45, 0.633)   | [0.633, 0.817)   | ≥ 0.817   |

Estos cortes viven en código en `src/extractor.py::ON_MIN`/`banda()` y no se
recalculan por familia de mundo — igual que el umbral madre, son globales.

La banda de "bucle autofocalizado" (dinámica de rumiación) NO tiene umbral
sellado por el motor madre — no la midió. Este proyecto deriva un corte
propio, EXPLORATORIO, a partir de la magnitud de erosión de control que se
observa específicamente durante los huecos de acción (ni canal instrumental
ni consumatorio actuaron): esa erosión es exactamente 0 en los mecanismos
sin este componente (el control se congela cuando no se actúa) y negativa,
en un rango estrecho y repetible entre semillas (~-0.0006 a -0.0009 en el
piloto), en los que sí lo tienen. Corte: 0 = ausente; < 7e-4 = leve; < 9e-4
= moderada; ≥ 9e-4 = severa. Vive en `src/extractor.py::BUCLE_CORTES`.
