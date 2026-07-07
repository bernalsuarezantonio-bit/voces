"""
Puente de solo lectura hacia el motor congelado (`v2.0-mechanism-frozen`,
commit `49a113068e5dac6db5ef0558f0ef0efeb8f722f5`, worktree `../motor-v2`).

Nunca se escribe en el repo del motor. La API pública
(`motor.loop.run` / `motor.measure.phenotype`) no expone, paso a paso, qué
canal actuó ni si tuvo éxito — solo el log agregado (act/C/R/sesgo/phase).
Para derivar `estructura_experiencia` de la trayectoria REAL (nº de intentos,
tasa de éxito) hace falta ese detalle. Se obtiene con un monkeypatch
TRANSITORIO de `motor.loop._resolve` (envuelve, por la duración de una sola
corrida, la función de actualización que ya se iba a llamar, para anotar sus
argumentos) — no se edita ni un byte de `motor-v2`; el original se restaura
en el `finally` pase lo que pase. Es la misma técnica que el propio proyecto
madre documenta como precedente ("monkeypatch runtime del coste, restaurado")
en `scripts/run_m2b_familias.py`.
"""
import os
import sys

import numpy as np

_MOTOR_V2_SRC = os.path.normpath(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "motor-v2", "src")
)
if _MOTOR_V2_SRC not in sys.path:
    sys.path.insert(0, _MOTOR_V2_SRC)

from motor import loop as _loop              # noqa: E402
from motor import measure as _measure        # noqa: E402

MOTOR_TAG = "v2.0-mechanism-frozen"
MOTOR_COMMIT = "49a113068e5dac6db5ef0558f0ef0efeb8f722f5"

# Regla heredada del proyecto madre: solo semillas 0-99 desde este proyecto.
SEMILLAS_RESERVADAS = range(100, 200)


def _check_seed(seed):
    if seed in SEMILLAS_RESERVADAS:
        raise ValueError(
            f"semilla {seed} reservada (100-199, corrida confirmatoria del motor "
            "madre): prohibido correrla desde 'voces'."
        )


def fase_bloque(basal=200, induccion=200, prueba=600):
    """
    Fases del mundo BLOQUE (un periodo negro delimitado) con la ventana de
    medida limpia W_clean=600 que fija `docs/PREREGISTRO_v2.md` del motor
    madre (derivada del t_rec del agente sano; ver también
    `caracterizar_trec.py` en este proyecto para el detalle de C vs R).
    """
    return [("basal", basal, True), ("inducción", induccion, False), ("prueba", prueba, True)]


def run(mechanism, seed, **kw):
    """Corre el motor sin instrumentación extra (pasa por la API pública tal cual)."""
    _check_seed(seed)
    return _loop.run(mechanism, seed=seed, **kw)


def phenotype(log):
    return _measure.phenotype(log)


def run_instrumented(mechanism, seed, **kw):
    """
    Como `run`, pero el log devuelto incluye además, por paso: `acted_c`,
    `acted_r`, `success`, `reward`, `d` (dominio muestreado) y `C_por_dominio`
    (snapshot de `state['C']`, las 3 componentes, DESPUÉS de aplicar la
    actualización de ese paso) — lo que la actualización del mecanismo recibe
    y produce en cada paso. Necesario para derivar `estructura_experiencia`
    (nº de intentos, tasa de éxito, generalización entre dominios) de la
    trayectoria REAL, algo que la API pública (log agregado) no expone.

    Cubre mecanismos simples y quimeras ('a+b'): se instrumenta `_resolve`,
    que en loop.run se llama UNA vez para obtener la función de actualización
    (simple o combinada), así que la envoltura también se ejecuta una sola
    vez por paso (no una vez por componente de la quimera).
    """
    _check_seed(seed)
    trace = {"acted_c": [], "acted_r": [], "success": [], "reward": [], "d": [],
              "C_por_dominio": [], "C_por_dominio_previo": []}
    original_resolve = _loop._resolve

    def _resolve_instrumentado(mecanismo):
        fn = original_resolve(mecanismo)

        def envuelta(state, d, acted_c, acted_r, success, reward, **params):
            previo = state["C"].copy()
            out = fn(state, d, acted_c, acted_r, success, reward, **params)
            trace["acted_c"].append(bool(acted_c))
            trace["acted_r"].append(bool(acted_r))
            trace["success"].append(bool(success))
            trace["reward"].append(float(reward))
            trace["d"].append(int(d))
            trace["C_por_dominio"].append(state["C"].copy())
            trace["C_por_dominio_previo"].append(previo)
            return out
        return envuelta

    _loop._resolve = _resolve_instrumentado
    try:
        log = _loop.run(mechanism, seed=seed, **kw)
    finally:
        _loop._resolve = original_resolve  # restaurado SIEMPRE, incluso si run() lanza

    for k, v in trace.items():
        log[k] = np.array(v)
    return log
