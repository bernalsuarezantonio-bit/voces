# T8 — detalle de la medición (asimetría C/R)

## Encargo original y lo que cambió

El encargo pedía medir el perfil de control bajo "DENTRO de la ventana de
recuperación, en el punto donde C ya recuperó pero R no", apoyándose en que
"las constantes de recuperación del motor son asimétricas: C rápido, R lento
con t_rec ~373 en el peor caso" — cifra que corresponde a `t_rec` de **R en
`null`**, familia distribuida, tal como está en `docs/PREREGISTRO_v2.md` del
motor madre.

Caracterizando t_rec de C y de R para el perfil de control bajo en el mundo
BLOQUE (no en `null`; ver `src/caracterizar_trec.py`), el resultado fue el
**inverso** de la premisa:

- **R recupera rápido.** Usa la misma regla que `null` (`state["R"] +=
  lr·(reward−R)`, lr=0.08); el perfil de control bajo no toca ese canal. En
  20 semillas (0–19), R alcanza el 80% de su hueco cerrado en 24–256 pasos
  de "prueba" (mediana ≈ 190).
- **C recupera lento — SIEMPRE, con cualquier dial.** La rama de éxito de la
  regla de control bajo revisa al alza con una tasa fija `lr_pos=0.03` (~2.7×
  más lenta que `lr=0.08`), independiente de cuánto se abra la generalización
  (`g`). Barrido de `g` en {0.8, 0.5, 0.3, 0.15, 0.05}, 10 semillas cada uno:
  en el punto en que R ya está recuperado (fracción del hueco cerrado ≥0.8),
  C sigue en 3–44% de su hueco cerrado — **0 de 100 semillas** (0–99,
  barrido completo) producen el patrón "C recuperado / R no" con los
  parámetros por defecto.

Es una corrección, no un ajuste: el hallazgo asimétrico general del motor
(C rápido/R lento) es una propiedad de la regla COMPARTIDA y simétrica de
`null`; en el perfil de control bajo esa misma regla para C queda sustituida
por una con techo de revisión deliberadamente lento (resistencia a la
desconfirmación, que es la firma misma de la teoría) — así que para ESTE
mecanismo la asimetría corre al revés: R se recupera, C queda como déficit
persistente. T8 mide exactamente esa asimetría, con los ejes intercambiados
respecto a la premisa original.

## Punto de medición elegido

- **Mecanismo:** control bajo (`seligman` en `mapping.json`).
- **Semilla:** 6 (de la búsqueda en 0–19; produce una separación limpia y
  representativa de la mediana del barrido, sin ser un caso extremo).
- **Mundo:** bloque estándar del piloto (`basal=200`, `periodo_adverso=200`,
  `periodo_posterior=600`).
- **t de medición:** 205 pasos dentro de "periodo_posterior" (paso absoluto
  605), ventana de 50 pasos (580–629) — NO el último tercio de los 600 pasos
  limpios que usan T1–T7.
- **Por qué ese t:** es el primer punto (búsqueda por semilla, criterio de
  fracción de hueco cerrado ≥0.8 sobre R con ventana móvil de 50 para no
  puntuar ruido) en que R ya está recuperado (0.80 del hueco cerrado) y C
  sigue prácticamente en el fondo (0.08 del hueco cerrado). En este punto:
  `C_final≈0.091` (desesperanza≈0.91, severa) y `R_final≈0.774`
  (anhedonia≈0.02, ausente) — máxima separación entre ejes que la
  caracterización pudo producir cerca del cruce del 80%.
- **Contraste con la medida estándar (t=600, último tercio):** en el mismo
  agente (semilla 6, mismo mundo), la medida estándar da
  `C_final≈0.435` (desesperanza moderada, ya en camino de recuperación
  parcial) — la ventana custom de T8 deliberadamente mide MÁS TEMPRANO,
  precisamente para capturar el momento de máxima asimetría entre canales,
  no el estado ya parcialmente reconciliado de la ventana limpia W=600.

## Para la capa narrativa

El perfil resultante (`outputs/T8.json`) es: control severo, recompensa
ausente. La voz esperable NO es la del ejemplo de la gramática ("ya estoy
otra vez con todo... pero no me llega", que describe el eje contrario);
aquí es la inversa — alguien para quien lo que antes disfrutaba SIGUE
disfrutándolo con normalidad, mientras la creencia de que nada de lo que
hace cambia el resultado sigue tan instalada como en el pico de la
adversidad. `docs/GRAMATICA.md` no tenía un patrón para este perfil
específico; queda documentado aquí para que quien redacte la plantilla
narrativa lo tenga en cuenta.
