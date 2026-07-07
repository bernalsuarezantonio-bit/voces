# voces

Pacientes virtuales con narrativa derivada del motor de falsación
mecanismo→fenotipo.

## Declaración

Todo este proyecto es **EXPLORATORIO**. Nada aquí está preregistrado.

Este repo **consume** el motor de falsación como una dependencia externa de
solo lectura, fijada en el tag `v2.0-mechanism-frozen`
(commit `49a113068e5dac6db5ef0558f0ef0efeb8f722f5` del repo madre
`motor-falsacion`). El motor vive en el worktree hermano `../motor-v2` y
**no se modifica jamás desde aquí**: ni se edita, ni se commitea, ni se
toca ningún fichero dentro de ese repo. Cualquier necesidad de datos que el
motor no expone por su API pública (`motor.loop.run`, `motor.measure.phenotype`)
se resuelve con instrumentación en memoria (monkeypatch transitorio, siempre
restaurado al terminar la corrida) desde `src/motor_bridge.py`, nunca editando
ficheros del motor.

`voces` NO es una v3 del motor ni discute sus mecanismos, umbrales o
resultados confirmatorios. Es un proyecto independiente, con su propia
historia de git, que traduce las trayectorias del motor a una capa 1
(creencias/estructura/patrón temporal) ciega al mecanismo generador, para que
una capa narrativa (fuera de este encargo) pueda escribir la voz del paciente
sin conocer la etiqueta clínica.

## Estructura

- `src/` — código: `motor_bridge.py` (import + instrumentación de solo
  lectura del motor congelado), `extractor.py` (capa 1), `validar_esqueleto.py`.
- `prompts/` — (reservado; la plantilla de capa narrativa la redacta el
  usuario aparte).
- `outputs/` — JSONs de capa 1 (`T1.json` … `T8.json`) y `mapping.json`
  (clave mecanismo/semilla real de cada Ti — nunca se pasa a la capa
  narrativa).
- `docs/GRAMATICA.md` — documento normativo (principios P1-P5, reglas G1-G4,
  patrones temporales, regla del sano) que el extractor implementa, con un
  apéndice de los cortes numéricos de banda.

## Semillas

Regla heredada del proyecto madre: solo semillas **0-99**. Las 100-199 están
reservadas para la corrida confirmatoria del motor madre y no se tocan bajo
ningún concepto, tampoco aquí.
