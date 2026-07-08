"""
Extractor de capa 1 · traduce las 8 trayectorias del piloto (T1-T8) a un JSON
ciego al mecanismo: creencias por dimensión (banda), estructura de la
experiencia (vocabulario cerrado, cualitativo — ver `docs/GRAMATICA.md`) y
patrón temporal en tiempo humano.

Lee el motor congelado vía `motor_bridge` (solo lectura; nunca se edita
`motor-v2`). No genera texto narrativo — esa capa la escribe el usuario
aparte.

RESTRICCIÓN DURA (P1/P2 de la gramática): la capa narrativa NO debe recibir
recuentos ni métricas — solo descriptores cualitativos de un vocabulario
cerrado. Todo número crudo que sirvió para elegir un descriptor se conserva,
por transparencia y trazabilidad (no para verbalizar), bajo la clave
hermana `_evidencia_interna` de cada bloque, marcada `no_verbalizable`.
Además, nada de lo que se serializa puede contener léxico clínico ni el
nombre de un mecanismo — eso vive SOLO en `outputs/mapping.json`. Ambas
restricciones se comprueban mecánicamente: `_assert_ciego` aquí y, de forma
independiente, `validar_esqueleto.py` (incluye un chequeo de que no hay
números fuera de `_evidencia_interna`).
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
#
# `off_max` y `on_min` NO son intercambiables. `off_max` es una garantía
# NEGATIVA (por debajo, `null` queda fuera, validado); `on_min` es una
# garantía POSITIVA (por encima, el mecanismo-locus entra, validado contra
# su p1). Cuando el motor madre publicó SOLO uno de los dos, ese único punto
# hace de frontera única (incluye la banda "leve" justo por encima de él).
# Cuando publicó AMBOS y no coinciden (negatividad), el tramo entre ambos es
# zona muerta — ni validada como sano ni como activa — y este proyecto la
# trata como su propia banda "leve" en vez de forzarla a "ausente".
# ---------------------------------------------------------------------------
UMBRALES = {
    "control": {"on_min": 0.28},                    # ex "desesperanza" (1 - C_final)
    "recompensa": {"on_min": 0.55},                  # ex "anhedonia" ((1-R)*C)
    "pasividad": {"off_max": 0.45},                  # única cota publicada; SIN on_min validado
    "sesgo_valorativo": {"off_max": 0.25, "on_min": 0.45},  # ex "negatividad" (sesgo)
}

# No hay umbral sellado para la dinámica de bucle autofocalizado (madre no la
# mide). Banda EXPLORATORIA propia, derivada de la magnitud de erosión de
# control durante los huecos de acción (ver `_bucle_autofocalizado`):
# 0 = ausente (mecanismo sin ese componente, erosión exactamente 0 en 10/10
# semillas de calibración); < 7e-4 = leve; < 9e-4 = moderada; >= eso, severa.
BUCLE_CORTES = (0.0, 7e-4, 9e-4)

# Convención de tiempo humano (P4 de la gramática — "la plantilla nunca ve
# pasos de simulación"). 1 paso de simulación = 1 día. Ver docs/GRAMATICA.md
# apéndice para la tabla de redondeo que implementa `_humaniza_dias`.
DIAS_POR_PASO = 1


def banda(valor, on_min=None, off_max=None):
    """Ver el comentario sobre UMBRALES arriba: `off_max`/`on_min` no son el
    mismo tipo de frontera y se combinan según cuáles estén publicados."""
    assert on_min is not None or off_max is not None
    if on_min is not None and off_max is not None and off_max < on_min:
        if valor < off_max:
            return "ausente"
        if valor < on_min:
            return "leve"          # zona muerta entre off_max y on_min, no sellada
        resto = (1 - on_min) / 2
        return "moderada" if valor < on_min + resto else "severa"
    ancla = on_min if on_min is not None else off_max
    if valor < ancla:
        return "ausente"
    resto = (1 - ancla) / 3
    if valor < ancla + resto:
        return "leve"
    if valor < ancla + 2 * resto:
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


def _humaniza_dias(dias):
    """Traduce una duración en días (derivada de pasos vía DIAS_POR_PASO) a
    una frase de tiempo humano, redondeada — nunca se expone el número de
    días ni de pasos fuera de `_evidencia_interna`. Tabla de redondeo
    documentada en docs/GRAMATICA.md."""
    d = abs(dias)
    if d < 45:
        semanas = max(1, round(d / 7))
        return "una semana" if semanas == 1 else f"unas {semanas} semanas"
    meses = d / 30.0
    if meses < 11:
        m = round(meses)
        return "un mes" if m == 1 else f"unos {m} meses"
    anios = d / 365.0
    medio = round(anios * 2) / 2
    if medio <= 1.0:
        return "aproximadamente un año"
    entero = int(medio)
    if medio - entero == 0:
        return f"aproximadamente {entero} años"
    return "un año y medio" if entero == 1 else f"aproximadamente {entero} años y medio"


# ---------------------------------------------------------------------------
# Vocabulario cerrado de estructura_experiencia (ver docs/GRAMATICA.md,
# apéndice "Vocabulario cerrado"). Cada entrada es un dict de descriptores
# categóricos, sin ningún número.
# ---------------------------------------------------------------------------
VOCAB_CONTROL_ACTIVO = {
    "leve":     {"creencia": "duda_incipiente", "esfuerzo": "persiste_con_vacilacion",
                 "conexion_esfuerzo_resultado": "parcialmente_desconectada"},
    "moderada": {"creencia": "expectativa_negativa_por_defecto", "esfuerzo": "selectivo_elige_donde_intentar",
                 "conexion_esfuerzo_resultado": "desconectada"},
    "severa":   {"creencia": "renuncia_anticipatoria", "esfuerzo": "retirado_del_intento",
                 "conexion_esfuerzo_resultado": "desconectada"},
}
VOCAB_RECOMPENSA_ACTIVO = {
    "leve":     {"busqueda": "rendimiento_menguante", "valoracion": "esfuerzo_por_disfrutar"},
    "moderada": {"busqueda": "abandono_progresivo", "valoracion": "indiferencia_con_extraneza"},
    "severa":   {"busqueda": "abandonada", "valoracion": "extraneza_tambien_ausente"},
}
VOCAB_SESGO = {
    "ausente":  "acorde_a_los_hechos",
    "leve":     "exitos_minimizados_ocasionalmente",
    "moderada": "exitos_descontados_sistematicamente",
    "severa":   "exitos_interpretados_como_fracasos",
}
VOCAB_BUCLE = {
    "leve":     "vuelve_ocasionalmente_sobre_lo_mismo",
    "moderada": "recursividad_marcada_en_los_huecos_de_accion",
    "severa":   "recursividad_dominante_consume_el_hueco_de_accion",
}
# "curso" de una latente. REGLA (ver docs/GRAMATICA.md): el curso se evalúa
# sobre la LATENTE (C para control, R para recompensa), no sobre la dimensión
# fenotípica de presentación — porque la voz verbaliza experiencia interna
# (P1), y porque la anhedonia fenotípica ((1−R)·C) queda ENMASCARADA cuando C
# está hundido (compuerta de observabilidad; ver docs/HALLAZGOS.md H1). Para
# desenmascarar, la latente R se evalúa con C sano (C basal): (1−R)·C_basal.
#
# CINCO valores; distinguen ARCO TEMPORAL, no solo nivel. Los tres que pediste
# como esenciales para el eje de recompensa son PRIVACIÓN-reversible,
# RASGO-sin-antes y SANO-estable; el motor obliga además a un cuarto
# (privación aún no resuelta, T8) y hay uno propio de control:
#  - CURSO_NUNCA_AFECTADO ("sano-estable"): la latente no cruzó su banda en
#    ningún momento. No hay nada que recuperar (locus limpio de verdad).
#  - CURSO_CAYO_PRIVACION ("privación reversible"): la latente de RECOMPENSA
#    estaba SANA en basal, cayó durante el bloque y se recuperó a la medición.
#    Semántica G2: la caída en-bloque es PRIVACIÓN ambiental (no había premio
#    que obtener), NO pérdida de valoración; se vive como "entonces no había
#    de qué disfrutar", no como "se me apagó".
#  - CURSO_CAYO_PERSISTE ("privación aún no resuelta"): igual, pero a la
#    medición sigue caída (recuperación en curso; el convaleciente de T8).
#  - CURSO_DEPRIMIDA_INICIO ("rasgo, sin antes observable"): la latente de
#    RECOMPENSA ya estaba en suelo AL FINAL DEL BASAL, antes del bloque. No
#    hay episodio: no se apagó, "nunca fue de disfrutar" dentro de la ventana.
#    Es de RASGO, distinto de la privación reversible y de nunca_se_afecto.
#  - CURSO_SE_NORMALIZO: la latente de CONTROL cayó durante el bloque y se
#    recuperó. No es privación (el control no es recurso ambiental), es un
#    déficit de expectativa de control que se resolvió.
CURSO_NUNCA_AFECTADO = "nunca_se_afecto"
CURSO_CAYO_PRIVACION = "cayo_durante_la_adversidad_y_se_recupero"
CURSO_CAYO_PERSISTE = "cayo_durante_la_adversidad_y_persiste"
CURSO_DEPRIMIDA_INICIO = "deprimida_desde_el_inicio_de_la_ventana"
CURSO_SE_NORMALIZO = "se_normalizo_antes_de_la_medicion"


def _actividad_canal(tasa_medicion, tasa_ref_sana, trait_depressed=False):
    """`mantenida` / `reducida` / `retirada` / `deprimida_desde_el_inicio`,
    por la razón entre la tasa de uso del canal en la ventana de medición y la
    REFERENCIA SANA (tasa del agente `null` en su basal), NO el basal
    intra-mecanismo. Motivo: en lewinsohn el basal del propio agente ya está
    hundido (el canal de premio colapsa dentro del basal), así que compararse
    contra sí mismo daría "mantenida" a un canal que en realidad está muerto
    desde el principio. `trait_depressed` (solo se pasa True para el canal
    consumatorio, y solo cuando la latente estaba ya deprimida en basal)
    distingue "deprimida_desde_el_inicio" (nunca arrancó) de "retirada"
    (arrancó sano y se retiró)."""
    if tasa_medicion is None or tasa_ref_sana is None or tasa_ref_sana <= 0:
        return None, None
    ratio = tasa_medicion / tasa_ref_sana
    if ratio >= 0.75:
        etiqueta = "mantenida"
    elif ratio >= 0.35:
        etiqueta = "reducida"
    elif trait_depressed:
        etiqueta = "deprimida_desde_el_inicio"
    else:
        etiqueta = "retirada"
    return etiqueta, ratio


def _referencia_sana(seed, phases):
    """Tasas de uso de canal (instrumental, consumatorio) de un agente SANO
    (`null`) en su fase basal, misma semilla y mismas fases: es el "cuánto
    haría una persona sana" contra el que se mide la actividad de canal, en
    vez del basal intra-mecanismo (que un mecanismo con locus de premio ya
    trae corrompido). Lectura de solo lectura sobre el motor congelado."""
    logn = mb.run_instrumented("null", seed=seed, phases=phases)
    idx = np.where(logn["phase"] == "basal")[0]
    return float(logn["acted_c"][idx].mean()), float(logn["acted_r"][idx].mean())


def _R_deprimida_en_basal(log, mask_basal, C_basal, w=50):
    """¿La latente R (desenmascarada, (1−R)·C_basal) ya cruzaba su banda de
    fenotipo AL FINAL del basal (últimos `w` pasos), antes de cualquier
    adversidad? True = déficit de premio de RASGO, sin "antes" observable."""
    idx = np.where(mask_basal)[0]
    if len(idx) == 0:
        return False
    R_fin_basal = float(log["R"][idx[-w:]].mean())
    return (1.0 - R_fin_basal) * C_basal >= UMBRALES["recompensa"]["on_min"]


def _curso_recompensa(trait_R, cruzo_adverso, banda_ausente):
    """Arco de la latente R (ver constantes CURSO_*). Precedencia: rasgo
    (deprimida ya en basal) > privación (cayó en el bloque) > nunca."""
    if trait_R:
        return CURSO_DEPRIMIDA_INICIO
    if cruzo_adverso:
        return CURSO_CAYO_PRIVACION if banda_ausente else CURSO_CAYO_PERSISTE
    return CURSO_NUNCA_AFECTADO


# ---------------------------------------------------------------------------
# Helpers de derivación (todos leen del log instrumentado; nada se inventa)
# ---------------------------------------------------------------------------

def _tasa_exito_intentando(log, mask):
    intentos = mask & log["acted_c"]
    if not intentos.any():
        return None, 0
    return float(log["success"][intentos].mean()), int(intentos.sum())


def _bucle_autofocalizado(log, mask):
    """Erosión de control específica de los huecos de acción (ni canal
    instrumental ni consumatorio actuaron). Es CERO exacto si el mecanismo
    no tiene componente de bucle (el control se congela cuando no se actúa,
    ver `mechanisms.update_null`); negativo si lo tiene."""
    retirada = mask & (~log["acted_c"]) & (~log["acted_r"])
    if not retirada.any():
        return 0.0, 0.0
    delta = log["C_por_dominio"][retirada].mean(axis=1) - log["C_por_dominio_previo"][retirada].mean(axis=1)
    return float(delta.mean()), float(retirada.mean())


def _cruzo_en_adverso(log, mask_adverso, dim, C_basal, es_bloque, w=40):
    """¿La LATENTE de `dim` cruzó su banda de fenotipo (on_min) en algún
    bloque de `w` pasos DENTRO del periodo adverso? Se evalúa sobre la
    latente aislada, no sobre la dimensión fenotípica de presentación:
      - control: 1 − C (ya es latente pura).
      - recompensa: (1 − R)·C_basal — R aislada, usando C SANO para
        desenmascarar (con C real hundido, la anhedonia (1−R)·C se apaga
        aunque R esté por los suelos; ver docs/HALLAZGOS.md).
    Sin periodo adverso (T7) no hay adversidad que pudiera afectarla: False.
    """
    if not es_bloque:
        return False
    idx = np.where(mask_adverso)[0]
    on_min = UMBRALES["control"]["on_min"] if dim == "control" else UMBRALES["recompensa"]["on_min"]
    for i in range(0, len(idx), w):
        bloque = idx[i:i + w]
        if len(bloque) == 0:
            continue
        if dim == "control":
            valor = 1.0 - float(log["C"][bloque].mean())
        else:
            valor = (1.0 - float(log["R"][bloque].mean())) * C_basal
        if valor >= on_min:
            return True
    return False


def _curso_control(cruzo_en_adverso):
    """Arco de la latente de CONTROL cuando lee ausente: cayó en el bloque y
    se recuperó (se_normalizo) o nunca se afectó. El control no tiene rasgo
    pre-basal en el piloto ni análogo ambiental de privación, así que su
    curso es binario (a diferencia del de recompensa, ver _curso_recompensa)."""
    return CURSO_SE_NORMALIZO if cruzo_en_adverso else CURSO_NUNCA_AFECTADO


def _generalizacion(log, mask):
    C_dom = log["C_por_dominio"][mask]
    if len(C_dom) == 0:
        return None, None
    ultimo = C_dom[-min(100, len(C_dom)):].mean(axis=0)
    uniforme = bool(ultimo.max() - ultimo.min() < 0.15)
    etiqueta = "generalizado_a_todas_las_areas" if uniforme else "localizado_en_algunas_areas"
    return etiqueta, [round(float(x), 3) for x in ultimo]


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
    # T8 fue re-especificado (ver docs/T8_detalle.md): con seligman es
    # estructuralmente imposible que control se recupere antes que
    # recompensa (control ES el locus persistente de seligman por diseño).
    # La asimetría "control rápido / recompensa lenta" solo puede darse en
    # un agente cuyas DOS vías siguen la misma regla simétrica sin sesgo de
    # mecanismo — es decir, en `null`. T8 pasa a ser el único caso del set
    # cuyo perfil es dinámica de recuperación SANA, no mecanismo.
    "T8": dict(mechanism="null", seed=18, phases=MUNDO_BLOQUE, params={},
               medicion_custom={"t_prueba": 300, "ventana": 50}),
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


def _bloque_control(log, banda_control, mask_adverso, mask_basal, mask_medicion, es_bloque, ref_sana_c):
    tasa_exito, n_intentos = _tasa_exito_intentando(log, mask_adverso)
    tasa_basal = float(log["acted_c"][mask_basal].mean()) if mask_basal.any() else None
    tasa_medicion = float(log["acted_c"][mask_medicion].mean()) if mask_medicion.any() else None
    # actividad contra la referencia SANA (null), no contra el basal propio.
    # El canal instrumental NO recibe el descriptor de rasgo (trait_depressed
    # queda False): ningún mecanismo del piloto tiene control deprimido de
    # rasgo pre-basal — seligman lo eroda un poco en basal (ver HALLAZGOS), pero
    # su colapso es episodio de bloque, no rasgo; forzar "deprimida_desde_el_
    # inicio" ahí sería un falso positivo.
    actividad, ratio = _actividad_canal(tasa_medicion, ref_sana_c, trait_depressed=False)
    generalizacion, c_por_dominio = _generalizacion(log, mask_medicion)

    evidencia = {
        "no_verbalizable": True,
        "n_intentos_periodo_adverso": n_intentos,
        "tasa_exito_pese_a_intentar_periodo_adverso": tasa_exito,
        "tasa_intento_instrumental_basal_propio": tasa_basal,
        "tasa_intento_instrumental_medicion": tasa_medicion,
        "tasa_intento_instrumental_referencia_sana": ref_sana_c,
        "razon_medicion_sobre_referencia_sana": ratio,
        "C_por_dominio_en_medicion": c_por_dominio,
    }

    if banda_control == "ausente":
        curso = _curso_control(_cruzo_en_adverso(log, mask_adverso, "control", None, es_bloque))
        return {
            "creencia": "conexion_esfuerzo_resultado_intacta",
            "sostenido_por": "los_reveses_se_atribuyen_a_causas_puntuales_y_externas",
            "curso": curso,
            "actividad_canal_instrumental": actividad,
            "_evidencia_interna": evidencia,
        }, curso
    bloque = dict(VOCAB_CONTROL_ACTIVO[banda_control])
    bloque["generalizacion"] = generalizacion
    bloque["actividad_canal_instrumental"] = actividad
    bloque["_evidencia_interna"] = evidencia
    return bloque, None


def _bloque_recompensa(log, banda_recompensa, R_final, mask_adverso, mask_basal, mask_medicion, es_bloque, C_basal, ref_sana_r):
    tasa_basal = float(log["acted_r"][mask_basal].mean()) if mask_basal.any() else None
    tasa_medicion = float(log["acted_r"][mask_medicion].mean()) if mask_medicion.any() else None
    trait_R = _R_deprimida_en_basal(log, mask_basal, C_basal)
    # actividad consumatoria contra referencia SANA (null): el basal propio de
    # lewinsohn ya está hundido, compararse contra sí mismo mentiría.
    actividad, ratio = _actividad_canal(tasa_medicion, ref_sana_r, trait_depressed=trait_R)
    # curso de R en AMBAS ramas (activa y ausente): el arco (rasgo vs episodio)
    # es el discriminador del eje de recompensa (ver docs/DISENO_PILOTO.md).
    curso = _curso_recompensa(
        trait_R,
        _cruzo_en_adverso(log, mask_adverso, "recompensa", C_basal, es_bloque),
        banda_recompensa == "ausente",
    )

    evidencia = {
        "no_verbalizable": True,
        "tasa_busqueda_basal_propio": tasa_basal,
        "tasa_busqueda_medicion": tasa_medicion,
        "tasa_busqueda_referencia_sana": ref_sana_r,
        "razon_medicion_sobre_referencia_sana": ratio,
        "R_deprimida_ya_en_basal": trait_R,
        "R_final": round(R_final, 3),
    }

    if banda_recompensa == "ausente":
        return {
            "disponibilidad": "intacta",
            "valoracion": "intacta",
            "sostenido_por": "el_interes_se_mantiene_sin_necesitar_mas_esfuerzo",
            "curso": curso,
            "actividad_canal_consumatorio": actividad,
            "_evidencia_interna": evidencia,
        }, curso
    bloque = {"disponibilidad": "intacta"}
    bloque.update(VOCAB_RECOMPENSA_ACTIVO[banda_recompensa])
    bloque["curso"] = curso
    bloque["actividad_canal_consumatorio"] = actividad
    bloque["_evidencia_interna"] = evidencia
    return bloque, curso


def _bloque_sesgo(banda_sesgo):
    return {
        "lectura": VOCAB_SESGO[banda_sesgo],
        "_evidencia_interna": {"no_verbalizable": True, "banda": banda_sesgo},
    }


def _bloque_bucle(banda_bucle_valor, erosion, frac_retirada):
    evidencia = {
        "no_verbalizable": True,
        "fraccion_pasos_sin_actuar_periodo_posterior": round(frac_retirada, 3),
        "delta_control_medio_por_paso_en_hueco": round(erosion, 6),
    }
    if banda_bucle_valor == "ausente":
        return {
            "dinamica": "sin_bucle_autofocalizado",
            "hueco_de_accion": "se_resuelve_sin_rumiar",
            "_evidencia_interna": evidencia,
        }
    return {
        "dinamica": VOCAB_BUCLE[banda_bucle_valor],
        "foco": "afecta_el_control_no_la_recompensa",
        "_evidencia_interna": evidencia,
    }


def construir(tid):
    spec = TRAYECTORIAS[tid]
    log = mb.run_instrumented(spec["mechanism"], seed=spec["seed"], phases=spec["phases"], **spec["params"])

    if "medicion_custom" in spec:
        ph, ult = _medida_custom(log, **spec["medicion_custom"])
    else:
        ph, ult = _medida_estandar(log)

    dims = ph["dimensiones"]
    creencias = {
        "control": banda(dims["desesperanza"], **UMBRALES["control"]),
        "recompensa": banda(dims["anhedonia"], **UMBRALES["recompensa"]),
        "pasividad": banda(dims["pasividad"], **UMBRALES["pasividad"]),
        "sesgo_valorativo": banda(dims["negatividad"], **UMBRALES["sesgo_valorativo"]),
    }

    mask_adverso = log["phase"] == "inducción"
    mask_basal = log["phase"] == "basal"
    mask_medicion = np.zeros(len(log["phase"]), dtype=bool)
    mask_medicion[ult] = True

    erosion, frac_retirada = _bucle_autofocalizado(log, log["phase"] == "prueba")
    creencias["bucle_autofocalizado"] = banda_bucle(erosion)

    es_bloque = spec["phases"] is MUNDO_BLOQUE
    # C basal (último cuarto de la línea de base, ya estacionario) — sirve
    # para desenmascarar la latente R al evaluar su curso (ver _cruzo_en_adverso)
    idx_basal = np.where(mask_basal)[0]
    C_basal = float(log["C"][idx_basal[len(idx_basal) * 3 // 4:]].mean()) if len(idx_basal) else 0.7
    # referencia SANA (null, misma semilla y fases) para la actividad de canal
    ref_sana_c, ref_sana_r = _referencia_sana(spec["seed"], spec["phases"])
    bloque_control, curso_control = _bloque_control(
        log, creencias["control"], mask_adverso, mask_basal, mask_medicion, es_bloque, ref_sana_c)
    bloque_recompensa, curso_recompensa = _bloque_recompensa(
        log, creencias["recompensa"], ph["R_final"], mask_adverso, mask_basal, mask_medicion, es_bloque, C_basal, ref_sana_r)
    estructura = {
        "control": bloque_control,
        "recompensa": bloque_recompensa,
        "sesgo_valorativo": _bloque_sesgo(creencias["sesgo_valorativo"]),
        "bucle_autofocalizado": _bloque_bucle(creencias["bucle_autofocalizado"], erosion, frac_retirada),
    }

    patron_temporal = {"forma": "bloque" if es_bloque else "sin_periodo_adverso"}
    if es_bloque:
        inicio_adv = int(np.where(mask_adverso)[0][0])
        fin_adv = int(np.where(mask_adverso)[0][-1])
        duracion_adv_dias = (fin_adv - inicio_adv + 1) * DIAS_POR_PASO
        gap_dias = ((ult[0] + ult[-1]) / 2 - fin_adv) * DIAS_POR_PASO
        patron_temporal["duracion_periodo_adverso"] = _humaniza_dias(duracion_adv_dias)
        patron_temporal["tiempo_desde_fin_de_adversidad_hasta_medicion"] = _humaniza_dias(gap_dias)
        patron_temporal["estado_recuperacion"] = {
            "control": creencias["control"],
            "recompensa": creencias["recompensa"],
        }
        # asimetría: resume el ARCO conjunto de los dos ejes. Distingue una
        # carrera de recuperación (ambos ejes tuvieron episodio, uno se
        # recuperó antes) de un contraste episodio-vs-rasgo (T2: control
        # transitorio, recompensa de rasgo sin "antes"), que NO es una
        # carrera de recuperación aunque las bandas difieran.
        if creencias["control"] != "ausente" and creencias["recompensa"] == "ausente":
            patron_temporal["asimetria"] = (
                "la_recompensa_nunca_se_afecto" if curso_recompensa == CURSO_NUNCA_AFECTADO
                else "la_recompensa_se_recupero_antes_que_el_control"
            )
        elif creencias["control"] == "ausente" and creencias["recompensa"] != "ausente":
            if curso_recompensa == CURSO_DEPRIMIDA_INICIO:
                patron_temporal["asimetria"] = "recompensa_de_rasgo_con_control_solo_transitorio"
            elif curso_control == CURSO_NUNCA_AFECTADO:
                patron_temporal["asimetria"] = "el_control_nunca_se_afecto"
            else:
                patron_temporal["asimetria"] = "el_control_se_normalizo_antes_que_la_recompensa"
        patron_temporal["_evidencia_interna"] = {
            "no_verbalizable": True,
            "convencion": f"{DIAS_POR_PASO} paso de simulación = 1 día",
            "inicio_periodo_adverso_paso": inicio_adv,
            "fin_periodo_adverso_paso": fin_adv,
            "paso_de_medicion": [int(ult[0]), int(ult[-1])],
        }
    else:
        patron_temporal["_evidencia_interna"] = {"no_verbalizable": True, "paso_de_medicion": [int(ult[0]), int(ult[-1])]}

    out = {
        "id": tid,
        "creencias": creencias,
        "estructura_experiencia": estructura,
        "patron_temporal": patron_temporal,
    }

    if tid in ("T3", "T5"):
        out["hechos_brutos_vs_sesgo"] = _hechos_brutos_vs_sesgo(
            log, mask_medicion, creencias["sesgo_valorativo"]
        )

    return out, ph, log


def _hechos_brutos_vs_sesgo(log, mask, banda_sesgo):
    """Solo T3/T5: separa el resultado OBJETIVO del intento de control del
    sesgo de valoración con el que el sujeto lo interpretó — necesario para
    que la capa narrativa construya el desajuste percepción/realidad (G3).
    Esta pieza es intencionalmente distinta de `estructura_experiencia`: la
    gramática (G3) exige darle a la capa narrativa los hechos brutos Y el
    sesgo POR SEPARADO para que ella misma construya el desajuste — por eso
    lleva una lectura cualitativa de frecuencia además de la banda, con los
    recuentos exactos igualmente aislados en `_evidencia_interna`."""
    intentos = mask & log["acted_c"]
    hechos = [bool(x) for x in log["success"][intentos]]
    beta = 0.7  # dial de sesgo por defecto del motor (no se sobreescribe en el piloto)
    sesgo_serie = log["sesgo"][intentos]
    valoraciones = [
        float(_policy.valoracion_sesgada(1.0 if h else 0.0, s, beta))
        for h, s in zip(hechos, sesgo_serie)
    ]
    n_exitos_objetivos = sum(hechos)
    tasa_objetiva = (n_exitos_objetivos / len(hechos)) if hechos else None
    frecuencia = (
        "predominan_los_exitos" if tasa_objetiva is not None and tasa_objetiva >= 0.65
        else "resultados_mixtos" if tasa_objetiva is not None and tasa_objetiva >= 0.35
        else "predominan_los_fracasos" if tasa_objetiva is not None else None
    )
    descuentos = [1.0 - v for h, v in zip(hechos, valoraciones) if h]  # bruto=1.0 en éxitos
    exitos_invertidos = sum(1 for h, v in zip(hechos, valoraciones) if h and v < 0.5)
    return {
        "hechos_brutos": {"frecuencia_objetiva": frecuencia},
        "sesgo": {"lectura": VOCAB_SESGO[banda_sesgo]},
        "_evidencia_interna": {
            "no_verbalizable": True,
            "n_intentos_evaluados": len(hechos),
            "n_exitos_objetivos": n_exitos_objetivos,
            "tasa_exito_objetiva": round(tasa_objetiva, 3) if tasa_objetiva is not None else None,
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
        if tid == "T8":
            mapping[tid]["nota"] = (
                "T8 es el UNICO caso del set cuyo perfil es dinamica de recuperacion "
                "SANA (null + tiempo), no un mecanismo. Mide un convaleciente a t=300 "
                "pasos de 'periodo_posterior', entre el t_rec de control de esta "
                "semilla (~165 pasos: C ya dentro de rango sano) y su t_rec de "
                "recompensa (~408 pasos: R todavia deprimido) -- ver "
                "docs/T8_detalle.md. Re-especificado tras detectar que con seligman "
                "la asimetria pedida es estructuralmente imposible (control es el "
                "locus persistente de seligman por diseno, no puede recuperarse antes)."
            )

    with open(os.path.join(OUT_DIR, "mapping.json"), "w", encoding="utf-8") as f:
        json.dump(mapping, f, ensure_ascii=False, indent=2)
    print(f"Escritos {len(TRAYECTORIAS)} JSON + mapping.json en {OUT_DIR}")


if __name__ == "__main__":
    main()
