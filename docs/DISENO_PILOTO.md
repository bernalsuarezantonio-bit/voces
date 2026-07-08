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
