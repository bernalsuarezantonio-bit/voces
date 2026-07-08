"""
Validador de la capa 1 · comprueba, sobre los JSON ya escritos en
`outputs/T*.json`, que:

  (a) cada dimensión trae su bloque en `estructura_experiencia` —incluidas
      las SANAS, declaradas en positivo (P1/corrección de inspección)—,
      con los descriptores cualitativos que exige `docs/GRAMATICA.md`;
  (b) NINGÚN número ni booleano se cuela fuera de `_evidencia_interna`
      (todo lo que ve la capa narrativa es vocabulario cerrado, no
      métricas — chequeo mecánico de P1);
  (c) `patron_temporal` está en tiempo humano, nunca en pasos de
      simulación, fuera de `_evidencia_interna`;
  (d) no se filtró vocabulario clínico ni el nombre de ningún mecanismo.

No corre el motor ni conoce `mapping.json` (deliberado: valida exactamente
lo que vería la capa narrativa, ciega al mecanismo).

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

# Dimensiones que SIEMPRE deben traer bloque en estructura_experiencia
# (sanas incluidas — se declaran en positivo, no se omiten).
DIMENSIONES_ESPERADAS = ["control", "recompensa", "sesgo_valorativo", "bucle_autofocalizado"]

EVIDENCIA_KEY = "_evidencia_interna"
NO_VERBALIZABLE_KEY = "no_verbalizable"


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


def _chequea_sin_numeros_fuera_de_evidencia(obj, ruta, errores):
    """P1: nada verbalizable puede ser una métrica. Cualquier int/float (o
    bool, que en este esquema tampoco se usa como descriptor) fuera de un
    subárbol `_evidencia_interna` es una fuga de la interfaz cualitativa."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == EVIDENCIA_KEY:
                if NO_VERBALIZABLE_KEY not in v:
                    errores.append(f"{ruta}.{k}: falta el marcador '{NO_VERBALIZABLE_KEY}'")
                continue  # el contenido de _evidencia_interna SÍ puede llevar números
            if isinstance(v, bool) or isinstance(v, (int, float)):
                errores.append(f"{ruta}.{k}: valor numérico/booleano fuera de '{EVIDENCIA_KEY}' ({v!r})")
            else:
                _chequea_sin_numeros_fuera_de_evidencia(v, f"{ruta}.{k}", errores)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            if isinstance(v, bool) or isinstance(v, (int, float)):
                errores.append(f"{ruta}[{i}]: valor numérico/booleano fuera de '{EVIDENCIA_KEY}' ({v!r})")
            else:
                _chequea_sin_numeros_fuera_de_evidencia(v, f"{ruta}[{i}]", errores)


def _chequea_estructura(data, errores):
    creencias = data.get("creencias", {})
    estructura = data.get("estructura_experiencia", {})

    for dim in DIMENSIONES_ESPERADAS:
        if dim not in creencias:
            errores.append(f"falta la dimensión '{dim}' en creencias")
            continue
        if dim not in estructura:
            errores.append(f"'{dim}' no tiene bloque en estructura_experiencia "
                            "(las dimensiones sanas también se declaran, no se omiten)")

    # sesgo_valorativo, cuando está activo, exige además el par hechos/sesgo
    # — pero SOLO en T3/T5 (según el encargo original)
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
        for campo in ("duracion_periodo_adverso", "tiempo_desde_fin_de_adversidad_hasta_medicion"):
            if campo not in patron:
                errores.append(f"patron_temporal forma=bloque sin '{campo}' (tiempo humano)")
        # y los campos EN PASOS no deben aparecer fuera de _evidencia_interna
        for campo in ("inicio_periodo_adverso", "fin_periodo_adverso", "paso_de_medicion",
                      "inicio_periodo_adverso_paso", "fin_periodo_adverso_paso"):
            if campo in patron:
                errores.append(f"patron_temporal expone '{campo}' (pasos de simulación) "
                                f"fuera de '{EVIDENCIA_KEY}'")


def valida_archivo(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    errores = []
    _chequea_lexico(data, errores)
    _chequea_estructura(data, errores)
    _chequea_sin_numeros_fuera_de_evidencia(data, data.get("id", "?"), errores)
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
