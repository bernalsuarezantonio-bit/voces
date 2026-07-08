# Diseño del piloto — las 8 trayectorias y qué pone a prueba

Proyecto exploratorio. Este documento fija el set del piloto y la hipótesis
que la prueba de agrupación (jueces ciegos) pone a test. NO se pasa a la capa
narrativa ni a los jueces: es documentación de diseño.

## El set (mundo bloque, medida limpia W=600, semillas 0-99)

La correspondencia real Ti → mecanismo/semilla vive en `outputs/mapping.json`
(ciega para la capa narrativa). Composición:

- **T1** — locus de control (control roto, disfrute intacto).
- **T2** — locus de recompensa (agencia intacta, disfrute muerto). **seed=7**.
- **T3** — sesgo de valoración (con par hechos/sesgo, G3).
- **T4** — dinámica de bucle autofocalizado sola (fenotipo parcial).
- **T5** — quimera sesgo + bucle (superaditivo sobre el control).
- **T6** — sano que atravesó adversidad (control negativo, regla del sano).
- **T7** — sano sin adversidad (mundo controlable).
- **T8** — recuperación sana asimétrica (convaleciente: control normalizado,
  recompensa rezagada). Único caso de dinámica de recuperación, no mecanismo
  (ver `docs/T8_detalle.md`).

## Por qué T2 se queda en seed=7 (mediana), no en la semilla de cola

Barrido completo en `docs/HALLAZGOS.md` (H2): la anhedonia de lewinsohn puro
sobre las 100 semillas va de 0.688 a 0.794, con seed=7 en la **mediana**
(0.760) — representativa. La anhedonia de rasgo **satura ~0.80 por un suelo
de recompensa ambiental** y NINGUNA semilla alcanza la banda "severa"
(≥0.850). Se elige la mediana, no la cola (seed=15, 0.794):

1. La ganancia de ir a la cola es +0.034 de anhedonia y **no cruza banda**
   (sigue moderada) — no compra contraste real.
2. Ir a la semilla de máximo sería optimizar el set sobre el estadístico que
   luego se mide. seed=7 es una semilla no seleccionada por su resultado.

**No se añade ninguna nota a los jueces sobre el rango de anhedonia.** Sería
una pista que contamina la prueba ciega (les diría que el eje de recompensa
está topado en moderada, orientando su lectura). El rango del sustrato es
información de diseño, no del estímulo.

## La hipótesis que la prueba de agrupación pone a test

El contraste que sostiene el piloto es **CUALITATIVO, no de severidad.** El
par crítico es T1 vs. T2:

- **T1**: control roto / disfrute intacto — "lo intento y da igual, pero
  cuando algo bueno pasa lo siento como siempre".
- **T2**: agencia intacta / disfrute muerto — "hago lo que me propongo y me
  sale, pero ya nada me sabe a nada".

Son **loci opuestos** del mismo cuadro. La hipótesis: **un juez ciego debe
poder separar T1 de T2 por la CUALIDAD del déficit (qué eje está roto: el de
control o el de recompensa), no por su GRAVEDAD.** La banda "moderada" de
recompensa de T2 basta para ese contraste — no hace falta "severa", porque la
prueba no es "¿cuál está peor?" sino "¿qué es lo que está roto en cada uno?".

Esto conecta con P5 (invertibilidad): si el mapeo sustrato→lenguaje es bueno,
la coordenada recuperable desde el texto es el LOCUS (control vs. recompensa),
que es cualitativo, no la intensidad. Que la anhedonia del motor sature en
moderada (H2) no debilita el piloto: solo confirma que el eje discriminante
tiene que ser la cualidad, que es justo lo que se quiere validar.

Corolario para la lectura de resultados: si los jueces confunden T1 y T2, el
fallo es de la gramática (no traduce la diferencia de locus a lenguaje
distinguible), no de "falta de severidad" en T2.

## Dos ejes, no uno: locus Y arco temporal (confound a vigilar)

T1 y T2 difieren en DOS cosas a la vez, no solo en el locus:

- **Locus** (qué eje está roto): T1 control, T2 recompensa.
- **Arco temporal** (la forma de la historia): **T1 tiene un episodio
  recuperado en el eje de premio** — su recompensa cayó por privación durante
  el bloque y volvió (`curso: cayo_durante_la_adversidad_y_se_recupero`),
  mientras el control quedó como secuela persistente. **T2 es anhedonia de
  RASGO pre-basal** — su recompensa nunca estuvo online dentro de la ventana
  (`curso: deprimida_desde_el_inicio_de_la_ventana`; ver `docs/HALLAZGOS.md`
  H3), mientras su control solo tuvo un bache transitorio ya resuelto.

Esa diferencia de arco **no fue elegida**: es un hecho del motor congelado
(lewinsohn agota su fenotipo de premio dentro del basal; seligman deja el
control como secuela). Se registra porque tiene una **consecuencia para el
análisis de agrupación**: que los jueces separen T1 de T2 **no implica por sí
solo** que hayan captado el mecanismo (el locus). Podrían estar separando por
el ARCO (episodio-con-recuperación vs. rasgo-plano) sin leer el locus en
absoluto — dos rutas distintas al mismo agrupamiento.

El set completo **desconfunde** los dos ejes, y por eso el análisis debe
leerse en ambos:

- **T6 y T8 aportan arco SIN patología de rasgo**: T6 es el sano que atravesó
  adversidad (episodio de privación recuperado en ambos ejes, sin secuela);
  T8 es el convaleciente (episodio con recuperación asimétrica, control antes
  que recompensa). Ambos tienen "historia con antes y después" sin ser un
  locus de mecanismo.
- Comparar T1/T2 (mecanismo) contra T6/T8 (arco sano) permite ver si los
  jueces leen el LOCUS o solo el ARCO.

Regla de lectura: **el análisis de agrupación se interpreta en dos ejes
—locus y arco—, no se asume que separar T1 de T2 = captar mecanismo.** Una
validación fuerte del mapeo (P5) requiere que la coordenada recuperada sea el
locus, discriminado del arco; el set está construido para que ese
desconfundido sea posible. (Esto NO se comunica a los jueces: es marco de
análisis, no instrucción de la prueba ciega.)

## Tanda canónica para los jueces (capa 3)

La tanda que va a los jueces se genera con `prompts/plantilla_capa3.txt` en su
versión FINAL (formato entrevista con guion fijo de 8 acotaciones idénticas
para las 8 voces; regla anti-inventario; regla anti-cita del diccionario).
Ropa única de esta tanda: **mujer de 44 años, ámbito laboral**. Modelo
`claude-sonnet-5`, temperature 1.0, `--max-tokens 3000`.

- **Homogeneidad obligatoria:** las 8 voces (T1..T8) se generan bajo la MISMA
  plantilla exacta, mismo guion, misma ropa. Es la condición para que la
  prueba de agrupación sea limpia (ni longitud ni preguntas delatan el grupo;
  la diferencia vive solo en las respuestas).
- **Guion fijo (sin fuga por acotación):** las mismas ocho preguntas, en el
  mismo orden, para toda voz = entrevista estructurada. No toda pregunta
  pincha en material: donde el esqueleto no tiene nada, la voz responde breve.
- **Piloto NO canónico:** las primeras T1/T2 (generadas para calibrar la
  plantilla, bajo la versión de monólogo con preguntas ad hoc) se archivan en
  `outputs/voces/piloto_plantilla/` con sufijo `_piloto` y NO entran en el set
  de jueces. Solo sirvieron para detectar las dos fugas corregidas: cita
  literal del diccionario (T2 dijo un término-marcador casi calcado) y
  preguntas dirigidas a la firma de cada voz.
- `outputs/voces/` está en `.gitignore`: las transcripciones y sus
  `.prompt.json` de trazabilidad NO se commitean. Lo canónico y versionado es
  la PLANTILLA (`prompts/plantilla_capa3.txt`) más esta nota; la corrida se
  reproduce desde ahí.
