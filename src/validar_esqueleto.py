"""
Validador de la capa 1 · comprueba, sobre los JSON ya escritos en
`outputs/T*.json`, que (a) cada banda activa trae los elementos
estructurales que exige `docs/GRAMATICA.md` y (b) no se filtró vocabulario
clínico ni el nombre de ningún mecanismo. No corre el motor ni conoce
`mapping.json` (deliberado: valida exactamente lo que vería la capa
narrativa, ciega al mecanismo).

Uso: `python3 validar_esqueleto.py` (recorre outputs/T1.json .. T8.json).
Sale con código 1 si algún fichero falla.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "outputs")

# A diferencia de extractor.py::PROHIBIDO, aquí SÍ se incluye "null": este
# validador escanea cadenas de texto reales (claves y valores string), no el
# JSON serializado entero, así que no hay riesgo de falso positivo con el
# literal `null` de JSON (ausencia de valor).
PROHIBIDO = [
    "depresion", "depresión", "depresivo", "depresiva", "distimia", "trastorno",
    "triste", "tristeza", "anhedonia", "anhedónico", "desesperanza", "desesperado",
    "culpa", "inutilidad", "desesperación", "abatimiento", "melancolia", "melancolía",
    "infelicidad", "vacio", "vacío", "insomnio", "fatiga", "cansancio", "apetito",
    "suicid", "suicidio", "suicida", "autolesion", "autolesión", "phq", "bdi", "dsm",
    "cie-10", "sintoma", "síntoma", "sintomatico", "sintomático", "criterio diagnostico",
    "seligman", "lewinsohn", "beck", "rumiacion", "rumiación", "null", "quimera",
    "mecanismo", "indefension", "indefensión", "esquema latente",
]

REQUERIDOS_POR_DIMENSION = {
    "control": ["esfuerzo_repetido", "desconexion_esfuerzo_resultado", "creencia_generalizada"],
    "recompensa": ["inventario_disponibilidad", "valoracion"],
    "bucle_autofocalizado": ["huecos_de_accion", "erosion_en_el_hueco", "foco"],
}


def _strings(obj):
    """Recorre el JSON y devuelve todas las cadenas — claves y valores."""
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield k
            yield from _strings(v)
    elif isinstance(obj, (list, tuple)):
        for v in obj:
            yield from _strings(v)


def _chequea_lexico(data, errores):
    texto = " ".join(_strings(data)).lower()
    hallados = [p for p in PROHIBIDO if p in texto]
    if hallados:
        errores.append(f"léxico prohibido presente: {hallados}")


def _chequea_estructura(data, errores):
    creencias = data.get("creencias", {})
    estructura = data.get("estructura_experiencia", {})
    for dim, requeridos in REQUERIDOS_POR_DIMENSION.items():
        banda = creencias.get(dim)
        if banda is None:
            errores.append(f"falta la dimensión '{dim}' en creencias")
            continue
        if banda == "ausente":
            if dim in estructura:
                errores.append(f"'{dim}' está ausente pero tiene bloque en estructura_experiencia "
                                "(no debería narrarse estructura para una banda ausente)")
            continue
        bloque = estructura.get(dim)
        if bloque is None:
            errores.append(f"'{dim}' está en banda '{banda}' pero falta su bloque en estructura_experiencia")
            continue
        faltan = [r for r in requeridos if r not in bloque]
        if faltan:
            errores.append(f"'{dim}' (banda {banda}): faltan elementos estructurales {faltan}")

    # sesgo_valorativo no tiene bloque en estructura_experiencia (va aparte,
    # en hechos_brutos_vs_sesgo, y solo para T3/T5 según el encargo)
    banda_sesgo = creencias.get("sesgo_valorativo")
    par = data.get("hechos_brutos_vs_sesgo")
    if banda_sesgo not in (None, "ausente"):
        if data.get("id") not in ("T3", "T5"):
            errores.append(f"sesgo_valorativo activo ({banda_sesgo}) fuera de T3/T5 sin par hechos/sesgo declarado")
        elif par is None:
            errores.append("sesgo_valorativo activo pero falta 'hechos_brutos_vs_sesgo'")
        elif "hechos_brutos" not in par or "sesgo" not in par:
            errores.append("'hechos_brutos_vs_sesgo' incompleto (faltan hechos_brutos o sesgo)")

    patron = data.get("patron_temporal", {})
    if "forma" not in patron:
        errores.append("patron_temporal sin 'forma'")
    elif patron["forma"] == "bloque":
        for campo in ("inicio_periodo_adverso", "fin_periodo_adverso", "paso_de_medicion"):
            if campo not in patron:
                errores.append(f"patron_temporal forma=bloque sin '{campo}'")


def valida_archivo(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    errores = []
    _chequea_lexico(data, errores)
    _chequea_estructura(data, errores)
    return errores


def main():
    ids = [f"T{i}" for i in range(1, 9)]
    ok = True
    for tid in ids:
        path = os.path.join(OUT_DIR, f"{tid}.json")
        if not os.path.exists(path):
            print(f"{tid}: FALTA el fichero {path}")
            ok = False
            continue
        errores = valida_archivo(path)
        if errores:
            ok = False
            print(f"{tid}: FALLA ({len(errores)})")
            for e in errores:
                print(f"   - {e}")
        else:
            print(f"{tid}: OK")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
