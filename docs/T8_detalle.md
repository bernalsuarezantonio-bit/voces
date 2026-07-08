# T8 — detalle de la medición (asimetría C/R)

## Historial (dos especificaciones, una corrección de diseño)

**Primera especificación** (descartada): medir el perfil de control bajo
(seligman) "en el punto donde C ya recuperó pero R no". Caracterizando t_rec
de C y R para ese mecanismo en el mundo bloque, el resultado fue el
**inverso**: R (canal no-locus, regla simétrica de `null`) recupera en
24–256 pasos; C (el locus del mecanismo) tiene una tasa de revisión fija y
lenta en su rama de éxito — 0 de 100 semillas (0–99) dan "C recuperado / R
no" con parámetros por defecto. Detalle de esa caracterización conservado
más abajo, porque explica POR QUÉ había que cambiar de mecanismo, no solo
de parámetros.

**Corrección de diseño** (la que implementa el código): el error no estaba
en la búsqueda, estaba en la premisa — pedirle a un perfil de control bajo
que muestre "control recuperado antes que recompensa" es estructuralmente
imposible, porque control ES el locus persistente de ese mecanismo por
definición (su rama de éxito revisa lento a propósito: esa lentitud ES la
teoría, no un parámetro ajustable). La asimetría "control rápido /
recompensa lenta" que motivó T8 es una propiedad de la regla COMPARTIDA y
simétrica que gobierna control y recompensa en `null` — ningún mecanismo
con locus en control puede exhibirla, por construcción. El vehículo
correcto es `null` con adversidad: mismo mundo que T6, pero medido a mitad
de camino de su propia recuperación, antes de que el canal lento (R) la
alcance. **T8 pasa a ser el único caso del set cuyo perfil es dinámica de
recuperación SANA — no un mecanismo** (anotado también en
`outputs/mapping.json`, campo `nota` de T8).

## Caracterización de t_rec para la semilla elegida

Mundo bloque estándar (`basal=200`, `periodo_adverso=200`), `null`, semilla
18, ventana de prueba extendida a 1200 pasos para observar la asíntota.
Criterio: primer punto a partir del cual la media móvil (ventana 100 pasos)
se mantiene sobre el 95% del nivel basal.

| variable | basal | t_rec (dentro de "periodo_posterior") |
|---|---|---|
| control (C) | 0.854 | 165 pasos |
| recompensa (R) | 0.811 | 408 pasos |

La brecha (165 → 408) es amplia y limpia para esta semilla — coherente con
el "peor caso ~373" citado en el encargo original para R en la familia
bloque/control del motor madre. Se buscó además, sobre 50 semillas (0–49),
qué combinaciones (semilla, t) daban simultáneamente `control` en banda
"ausente" (desesperanza < 0.28) y `recompensa` en banda activa (anhedonia ≥
0.55): la semilla 18 fue la que dio la ventana más ancha y estable
(35 puntos de `t` válidos entre 215 y 385, con ventana de medición de 50
pasos), no un extremo aislado.

## Punto de medición elegido

- **Mecanismo:** ninguno — `null` con adversidad (`mapping.json`).
- **Semilla:** 18.
- **Mundo:** bloque estándar del piloto (mismo que T6: `basal=200`,
  `periodo_adverso=200`, `periodo_posterior=600`).
- **t de medición:** 300 pasos dentro de "periodo_posterior" (paso absoluto
  700), ventana de 50 pasos (675–724) — bien dentro del intervalo
  [165, 408] de t_rec de esta semilla, con margen a ambos lados.
- **Verificación empírica en ese punto exacto** (`outputs/mapping.json`,
  `dimensiones_crudas`, y `outputs/T8.json` → `_evidencia_interna`):
  `C≈0.88` (dentro del rango sano: desesperanza≈0.12, banda **ausente**,
  bien por debajo de `on_min=0.28`) y `R≈0.18` (anhedonia≈0.72, banda
  **moderada**, por encima de `on_min=0.55`). Confirmado también a nivel de
  actividad por canal: `actividad_canal_instrumental: "mantenida"`
  (0.98 en la ventana de medición vs. 0.955 basal) y
  `actividad_canal_consumatorio: "retirada"` (0.12 vs. 0.955 basal).

## Para la capa narrativa

El perfil resultante es el de un **convaleciente**: funcionalidad
recuperada (retoma sus intentos con normalidad, `curso: se_normalizo_antes_
de_la_medicion` en el bloque de control), capacidad hedónica todavía
rezagada (`busqueda: abandono_progresivo`, `valoracion:
indiferencia_con_extraneza`). `patron_temporal.asimetria` lee
`"el_control_se_normalizo_antes_que_la_recompensa"` — exactamente el
ejemplo que ya traía `docs/GRAMATICA.md` ("ya estoy otra vez con todo, hago
mis cosas, funciono... pero es como si lo hiciera otro; no me llega"), que
en la primera especificación de T8 no encajaba y ahora sí.
