# Hallazgos del proyecto voces

Notas de cosas aprendidas al construir la capa 1. Exploratorio; sin acción
asociada salvo que se diga.

## H1 — La anhedonia es inobservable bajo colapso de control

La medida de anhedonia del motor madre es `anhedonia = (1 − R)·C`
(`measure.py`): el déficit de premio ponderado por el control retenido. Ese
factor `C` está ahí por diseño, para que "la pasividad starva R" no infle la
anhedonia de cualquier mecanismo severo (un agente que dejó de actuar tiene
R baja por no buscar premio, no por perder la capacidad de disfrutarlo).

Efecto secundario, detectado al derivar el `curso` de las latentes: **cuando
C está hundido, C actúa como una compuerta de observabilidad que apaga la
anhedonia aunque R esté por los suelos.** Un déficit latente REAL de R queda
invisible en el fenotipo mientras el control esté colapsado.

Evidencia concreta (mundo bloque, durante el periodo adverso, semilla 7):
en T1/T3/T5 la R latente cae a mínimos de ~0.07–0.09 (privación ambiental:
el mundo no entrega premio en el bloque incontrolable), pero la anhedonia
fenotípica `(1−R)·C` NUNCA cruza su banda en ningún punto de la trayectoria,
porque C también está caído y multiplica el déficit de R hacia cero. Al
desenmascarar (evaluar `(1−R)·C_basal`, es decir con C sano) el cruce
aparece limpiamente (pico ~0.55–0.83 durante la adversidad en las 8
trayectorias de bloque).

Consecuencia práctica ya aplicada: el `curso` de una dimensión (¿cayó y se
recuperó, o nunca se afectó?) se evalúa sobre la LATENTE desenmascarada, no
sobre la dimensión fenotípica de presentación — si no, T1/T3/T5 reportarían
"la recompensa nunca se afectó", que es falso (cayó por privación y se
recuperó). Las BANDAS de presentación (creencias.*) sí se leen del fenotipo
tal cual, porque ahí la compuerta es deseable (no queremos narrar anhedonia
en alguien cuyo problema es de control). La regla queda:
**curso → latentes; bandas de presentación → dimensiones fenotípicas.**

Sin acción adicional: es una propiedad de la medida madre (congelada), no un
bug a arreglar. Anotado por si informa una futura discusión sobre qué mide
`(1−R)·C` cuando C y R se mueven juntos.

## H2 — La anhedonia de rasgo satura (~0.80) por un suelo de recompensa ambiental

Esto NO es una limitación de la gradación de `voces` ni de la elección de
semilla: es una **predicción del motor**, y se registra como tal.

Barrido de lewinsohn puro (locus = recompensa) sobre las 100 semillas
exploratorias (0–99), mundo bloque, medida limpia W=600 (último tercio):

| estadístico | anhedonia `(1−R)·C` |
|---|---|
| min | 0.688 |
| mediana | 0.753 |
| máx (seeds 15, 69) | **0.794** |

Distribución de banda (anclaje vigente, severa ≥ 0.850): **98/100 moderada,
2/100 leve, 0/100 severa**. Ninguna semilla alcanza "severa", y no por
azar: hay un **techo estructural**.

Mecanismo del techo: `anhedonia = (1−R)·C`, y **R tiene un suelo en 0.10** —
es `AMBIENTE_PREMIO` en `loop.py`, el premio ambiental basal que el agente
cobra *pase lo que pase*, sin necesidad de buscarlo. R relaja hacia ese
suelo pero no baja de ahí, así que `(1−R)` tiene techo 0.90; con el C máximo
observado (~0.898) el producto se queda en `(1−0.104)·0.898 ≈ 0.804`, por
debajo del 0.850 donde arranca "severa". La anhedonia total (R→0) es, en
este motor, **inalcanzable por diseño**.

Lo que el motor está diciendo, en su propia lógica: mientras el mundo
entregue algún premio pasivo, el agente lo registra, y su tasa de premio
esperada no colapsa del todo — la pérdida de refuerzo contingente a la
respuesta (Lewinsohn) no puede vaciar el premio por debajo de lo ambiental.

**Cuestión clínica abierta (para el paper, no se resuelve aquí):** ¿es la
anhedonia total realmente imposible —hay siempre un fondo hedónico ambiental
irreducible—, o es `AMBIENTE_PREMIO=0.10` un supuesto de diseño que fija el
techo por fuera de la teoría? Es decir: ¿el suelo de premio ambiental es una
afirmación sustantiva sobre el mundo (siempre queda algo que llega gratis) o
un parámetro de conveniencia del sandbox? El motor está congelado, así que la
pregunta se deja planteada, no zanjada.

Sin acción sobre el motor (congelado) ni sobre el set (ver
`docs/DISENO_PILOTO.md`: el piloto no necesita anhedonia severa).
