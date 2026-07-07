"""
Extractor de capa 1 · traduce las 8 trayectorias del piloto (T1-T8) a un JSON
ciego al mecanismo: creencias por dimensión (banda), estructura de la
experiencia (derivada de la trayectoria real) y patrón temporal.

Lee el motor congelado vía `motor_bridge` (solo lectura; nunca se edita
`motor-v2`). Aplica los cortes de banda documentados en
`docs/GRAMATICA.md` (apéndice). No genera texto narrativo — esa capa la
escribe el usuario aparte.

RESTRICCIÓN DURA: nada de lo que se serializa a `outputs/T*.json` puede
contener léxico clínico ni el nombre de un mecanismo. Esa correspondencia
vive SOLO en `outputs/mapping.json`, que nunca se pasa a la capa narrativa.
Se comprueba mecánicamente al final de este fichero (`_assert_ciego`) y de
forma independiente en `validar_esqueleto.py`.
"""
import json
import os

import numpy as np

import motor_bridge as mb
from motor import measure as _measure
from motor import policy as _policy

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "outputs")

# ---------------------------------------------------------------------------
# Umbrales sellados del proyecto madre (docs/PREREGISTRO_v2.md) y los cortes
# de banda que este proyecto deriva de ellos (docs/GRAMATICA.md, apéndice).
# ---------------------------------------------------------------------------
ON_MIN = {
    "control": 0.28,            # ex "desesperanza" (1 - C_final)
    "recompensa": 0.55,         # ex "anhedonia" ((1-R)*C)
    "pasividad": 0.45,          # off_max madre, usado como on_min (única cota publicada)
    "sesgo_valorativo": 0.45,   # ex "negatividad" (sesgo)
}

# No hay umbral sellado para la dinámica de bucle autofocalizado (madre no la
# mide). Banda EXPLORATORIA propia, derivada de la magnitud de erosión de
# control durante los huecos de acción (ver `_bucle_autofocalizado`):
# 0 = ausente (mecanismo sin ese componente, erosión exactamente 0 en 10/10
# semillas de calibración); < 7e-4 = leve; < 9e-4 = moderada; >= eso, severa.
BUCLE_CORTES = (0.0, 7e-4, 9e-4)


def banda(valor, on_min):
    """
    `on_min` es el único punto sellado por el motor madre: por debajo, la
    distribución de `null` (sano) ya SEPARA de la del mecanismo con esa
    dimensión como locus (p99(null) < on_min < p1(mecanismo)). No hay razón
    para meter territorio "leve" por debajo de ese punto — ahí vive el ruido
    de fondo del sano, y clasificarlo como "leve" rompía la regla del sano
    (T7/T6 debían leer 'ausente' y en la primera versión de este corte
    caían en 'leve' por el ruido normal de `null`). Así que `on_min` marca
    ausente/leve, y el resto del rango [on_min, 1] se parte en tercios para
    leve/moderada/severa.
    """
    if valor < on_min:
        return "ausente"
    resto = (1 - on_min) / 3
    if valor < on_min + resto:
        return "leve"
    if valor < on_min + 2 * resto:
        return "moderada"
    return "severa"


def banda_bucle(erosion_media):
    e = abs(erosion_media)
    if e <= BUCLE_CORTES[0]:
        return "ausente"
    if e < BUCLE_CORTES[1]:
        return "leve"
    if e < BUCLE_CORTES[2]:
        return "moderada"
    return "severa"


# ---------------------------------------------------------------------------
# Helpers de derivación (todos leen del log instrumentado; nada se inventa)
# ---------------------------------------------------------------------------

def _tasa_exito_intentando(log, mask):
    intentos = mask & log["acted_c"]
    if not intentos.any():
        return None, 0
    return float(log["success"][intentos].mean()), int(intentos.sum())


def _bucle_autofocalizado(log, mask):
    """
    Erosión de control específica de los huecos de acción (ni canal
    instrumental ni consumatorio actuaron). Es CERO exacto si el mecanismo no
    tiene componente de bucle (el control se congela cuando no se actúa, ver
    `mechanisms.update_null`); negativo si lo tiene.
    """
    retirada = mask & (~log["acted_c"]) & (~log["acted_r"])
    if not retirada.any():
        return 0.0, 0.0
    delta = log["C_por_dominio"][retirada].mean(axis=1) - log["C_por_dominio_previo"][retirada].mean(axis=1)
    return float(delta.mean()), float(retirada.mean())


def _generalizacion(log, mask, on_min_control):
    """¿El déficit de control se repartió entre los 3 dominios o quedó
    localizado? Solo tiene sentido preguntarlo si HAY déficit (si no, "los
    3 dominios están igual de altos" no es generalización de nada, es
    ausencia de problema) — de ahí el segundo requisito, no solo la
    dispersión baja entre dominios."""
    C_dom = log["C_por_dominio"][mask]
    if len(C_dom) == 0:
        return None
    ultimo = C_dom[-min(100, len(C_dom)):].mean(axis=0)
    hay_deficit = bool((1.0 - ultimo).mean() >= on_min_control)
    uniforme = bool(ultimo.max() - ultimo.min() < 0.15)
    return {
        "por_dominio_final": [round(float(x), 3) for x in ultimo],
        "generalizado": hay_deficit and uniforme,
    }


def _busqueda_recompensa(log, mask):
    return {
        "tasa_busqueda": float(log["acted_r"][mask].mean()) if mask.any() else None,
        "recompensa_ambiental_disponible": True,  # constante del motor, siempre accesible
    }


# ---------------------------------------------------------------------------
# Definición de las 8 trayectorias del piloto
# ---------------------------------------------------------------------------
MUNDO_BLOQUE = mb.fase_bloque()  # linea_base 200 / periodo_adverso 200 / periodo_posterior 600
MUNDO_SIN_ADVERSIDAD = [("basal", 200, True), ("inducción", 200, True), ("prueba", 600, True)]

TRAYECTORIAS = {
    "T1": dict(mechanism="seligman", seed=7, phases=MUNDO_BLOQUE, params={}),
    "T2": dict(mechanism="lewinsohn", seed=7, phases=MUNDO_BLOQUE, params={}),
    "T3": dict(mechanism="beck", seed=7, phases=MUNDO_BLOQUE, params={}),
    "T4": dict(mechanism="rumiacion", seed=7, phases=MUNDO_BLOQUE, params={}),
    "T5": dict(mechanism="beck+rumiacion", seed=7, phases=MUNDO_BLOQUE, params={}),
    "T6": dict(mechanism="null", seed=7, phases=MUNDO_BLOQUE, params={}),
    "T7": dict(mechanism="null", seed=7, phases=MUNDO_SIN_ADVERSIDAD, params={}),
    "T8": dict(mechanism="seligman", seed=6, phases=MUNDO_BLOQUE, params={},
               medicion_custom={"t_prueba": 205, "ventana": 50}),
}


def _medida_estandar(log):
    ph = _measure.phenotype(log)
    prueba = log["phase"] == "prueba"
    n = int(prueba.sum())
    ult = np.where(prueba)[0][n * 2 // 3:]
    return ph, ult


def _medida_custom(log, t_prueba, ventana):
    """Medida de T8: NO el último tercio de la ventana limpia, sino una
    ventana estrecha centrada en `t_prueba` pasos dentro de 'periodo_posterior'
    — el punto de la asimetría de recuperación (ver docs/T8_detalle.md)."""
    idx_prueba = np.where(log["phase"] == "prueba")[0]
    t_abs = idx_prueba[0] + t_prueba
    lo, hi = t_abs - ventana // 2, t_abs + ventana // 2
    ventana_idx = np.arange(max(lo, idx_prueba[0]), min(hi, idx_prueba[-1] + 1))
    C = float(log["C"][ventana_idx].mean())
    R = float(log["R"][ventana_idx].mean())
    sesgo = float(log["sesgo"][ventana_idx].mean())
    act = float(log["act"][ventana_idx].mean())
    ph = {"C_final": C, "R_final": R, "dimensiones": _measure.dimensiones(C, R, act, sesgo)}
    return ph, ventana_idx


def construir(tid):
    spec = TRAYECTORIAS[tid]
    log = mb.run_instrumented(spec["mechanism"], seed=spec["seed"], phases=spec["phases"], **spec["params"])

    if "medicion_custom" in spec:
        ph, ult = _medida_custom(log, **spec["medicion_custom"])
    else:
        ph, ult = _medida_estandar(log)

    dims = ph["dimensiones"]
    creencias = {
        "control": banda(dims["desesperanza"], ON_MIN["control"]),
        "recompensa": banda(dims["anhedonia"], ON_MIN["recompensa"]),
        "pasividad": banda(dims["pasividad"], ON_MIN["pasividad"]),
        "sesgo_valorativo": banda(dims["negatividad"], ON_MIN["sesgo_valorativo"]),
    }

    mask_adverso = log["phase"] == "inducción"
    mask_posterior_medido = np.zeros(len(log["phase"]), dtype=bool)
    mask_posterior_medido[ult] = True

    erosion, frac_retirada = _bucle_autofocalizado(log, log["phase"] == "prueba")
    creencias["bucle_autofocalizado"] = banda_bucle(erosion)

    estructura = {}
    if creencias["control"] != "ausente":
        tasa_exito, n_intentos = _tasa_exito_intentando(log, mask_adverso)
        estructura["control"] = {
            "esfuerzo_repetido": {"n_intentos_en_periodo_adverso": n_intentos},
            "desconexion_esfuerzo_resultado": {
                "tasa_exito_pese_a_intentar_en_periodo_adverso": tasa_exito,
            },
            "creencia_generalizada": _generalizacion(log, mask_posterior_medido, ON_MIN["control"]),
        }
    if creencias["recompensa"] != "ausente":
        estructura["recompensa"] = {
            "inventario_disponibilidad": _busqueda_recompensa(log, mask_posterior_medido),
            "valoracion": {"nivel_final": round(ph["R_final"], 3)},
        }
    if creencias["bucle_autofocalizado"] != "ausente":
        estructura["bucle_autofocalizado"] = {
            "huecos_de_accion": {"fraccion_pasos_sin_actuar_periodo_posterior": round(frac_retirada, 3)},
            "erosion_en_el_hueco": {"delta_control_medio_por_paso": round(erosion, 6)},
            "foco": {"afecta_control_no_afecta_recompensa": True},
        }

    patron_temporal = {
        "forma": "bloque" if spec["phases"] is MUNDO_BLOQUE else "sin_periodo_adverso",
    }
    if spec["phases"] is MUNDO_BLOQUE:
        patron_temporal["inicio_periodo_adverso"] = int(np.where(log["phase"] == "inducción")[0][0])
        patron_temporal["fin_periodo_adverso"] = int(np.where(log["phase"] == "inducción")[0][-1])
        patron_temporal["paso_de_medicion"] = int(ult[0]), int(ult[-1])
        patron_temporal["estado_recuperacion"] = {
            "control": creencias["control"],
            "recompensa": creencias["recompensa"],
        }

    out = {
        "id": tid,
        "creencias": creencias,
        "estructura_experiencia": estructura,
        "patron_temporal": patron_temporal,
    }

    if tid in ("T3", "T5"):
        out["hechos_brutos_vs_sesgo"] = _hechos_brutos_vs_sesgo(
            log, mask_posterior_medido, creencias["sesgo_valorativo"]
        )

    return out, ph, log


def _hechos_brutos_vs_sesgo(log, mask, banda_sesgo):
    """Solo T3/T5: separa el resultado OBJETIVO del intento de control del
    sesgo de valoración con el que el sujeto lo interpretó — necesario para
    que la capa narrativa construya el desajuste percepción/realidad (G3).
    `banda_sesgo` es la banda ya calculada en `creencias.sesgo_valorativo`;
    aquí solo se añaden los pares evento-objetivo / evento-percibido."""
    intentos = mask & log["acted_c"]
    hechos = [bool(x) for x in log["success"][intentos]]
    beta = 0.7  # dial de sesgo por defecto del motor (no se sobreescribe en el piloto)
    sesgo_serie = log["sesgo"][intentos]
    valoraciones = [
        float(_policy.valoracion_sesgada(1.0 if h else 0.0, s, beta))
        for h, s in zip(hechos, sesgo_serie)
    ]
    n_exitos_objetivos = sum(hechos)
    descuentos = [1.0 - v for h, v in zip(hechos, valoraciones) if h]  # bruto=1.0 en éxitos
    # un éxito "invertido" es uno cuya valoración cae por debajo de 0.5 pese a
    # que el resultado bruto fue éxito (el caso más fuerte de descuento); el
    # descuento MEDIO es la evidencia más honesta del filtro (G3 no exige que
    # cada éxito se lea como fracaso, solo que se lea sistemáticamente a la baja)
    exitos_invertidos = sum(1 for h, v in zip(hechos, valoraciones) if h and v < 0.5)
    return {
        "hechos_brutos": {
            "n_intentos_evaluados": len(hechos),
            "n_exitos_objetivos": n_exitos_objetivos,
            "tasa_exito_objetiva": round(n_exitos_objetivos / len(hechos), 3) if hechos else None,
        },
        "sesgo": {
            "banda": banda_sesgo,
            "descuento_medio_sobre_exitos_objetivos": round(float(np.mean(descuentos)), 3) if descuentos else None,
            "n_exitos_objetivos_invertidos_por_el_sesgo": exitos_invertidos,
        },
    }


PROHIBIDO = [
    "depresion", "depresión", "depresivo", "depresiva", "distimia", "trastorno",
    "triste", "tristeza", "anhedonia", "anhedónico", "desesperanza", "desesperado",
    "culpa", "inutilidad", "desesperación", "abatimiento", "melancolia", "melancolía",
    "infelicidad", "vacio", "vacío", "insomnio", "fatiga", "cansancio", "apetito",
    "suicid", "suicidio", "suicida", "autolesion", "autolesión", "phq", "bdi", "dsm",
    "cie-10", "sintoma", "síntoma", "sintomatico", "sintomático", "criterio diagnostico",
    "seligman", "lewinsohn", "beck", "rumiacion", "rumiación", "quimera",
    "mecanismo", "indefension", "indefensión", "esquema latente",
]
# Nota: "null" (nombre de mecanismo) se excluye deliberadamente de este
# escaneo porque coincide con el literal JSON de ausencia de valor (None ->
# "null" en la serialización) y generaría falsos positivos en cualquier
# campo opcional vacío. El mecanismo 'null' no deja marcador propio que
# pueda filtrarse (es la ausencia de fenotipo), así que no hace falta
# vigilarlo aquí; `validar_esqueleto.py` lo comprueba de forma independiente
# sobre CADENAS DE TEXTO, no sobre el JSON crudo, y ahí sí es seguro incluirlo.


def _assert_ciego(obj, tid):
    texto = json.dumps(obj, ensure_ascii=False).lower()
    hallados = [p for p in PROHIBIDO if p in texto]
    if hallados:
        raise AssertionError(f"{tid}: léxico prohibido filtrado al JSON: {hallados}")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    mapping = {}
    for tid in TRAYECTORIAS:
        out, ph, log = construir(tid)
        _assert_ciego(out, tid)
        with open(os.path.join(OUT_DIR, f"{tid}.json"), "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=2)

        spec = TRAYECTORIAS[tid]
        mapping[tid] = {
            "mecanismo": spec["mechanism"],
            "semilla": spec["seed"],
            "params": spec["params"],
            "medida": "custom" if "medicion_custom" in spec else "estandar_ultimo_tercio_periodo_posterior",
            "detalle_medida": spec.get("medicion_custom"),
            "C_final": round(ph["C_final"], 4),
            "R_final": round(ph["R_final"], 4),
            "dimensiones_crudas": {k: round(v, 4) for k, v in ph["dimensiones"].items()},
        }

    with open(os.path.join(OUT_DIR, "mapping.json"), "w", encoding="utf-8") as f:
        json.dump(mapping, f, ensure_ascii=False, indent=2)
    print(f"Escritos {len(TRAYECTORIAS)} JSON + mapping.json en {OUT_DIR}")


if __name__ == "__main__":
    main()
