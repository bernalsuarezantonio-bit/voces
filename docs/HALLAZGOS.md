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
