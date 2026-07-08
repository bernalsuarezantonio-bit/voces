"""
Extractor de features lingüísticas para el análisis geométrico (FASE 1).

Diseño cerrado por el usuario. Cada feature tiene su FUENTE externa o su clase
gramatical cerrada declarada; REGLA DURA: ninguna palabra entra en un léxico si
no viene de ahí (nada "porque sabemos que aparece"). Ver docs/ANALISIS_LINGSIGN.md.

Familias (fuente):
 1. absolutistas         — Al-Mosaiwi & Johnstone 2018 (lexicons/absolutistas_es.tsv)
 2. primera_persona_sg   — pronombres {yo,me,mí,mi,conmigo} (DECISIÓN: solo
    pronombres; sin parser morfológico no se detecta la flexión verbal 1sg de
    forma fiable — la -o final es masiva en sustantivos y -aba/-ía es ambigua
    1sg/3sg; spaCy no está instalado y el extractor debe ser ligero y congelable)
 3. afecto_positivo / afecto_negativo — NRC-EmoLex español v0.92 (columnas
    positive/negative; National Research Council Canada, trad. Nov 2017)
 4. curso_cambio / curso_estabilidad — clases cerradas + heurística de futuro
    (cambio) ; estabilidad NO incluye 'ser genérico' (DECISIÓN: es/son son
    demasiado polisémicos para detectarse de forma simple y fiable)
 5. negacion             — clase cerrada {no,ni,nada,nadie,nunca,jamás}
 6. atenuadores          — clase cerrada {aunque,pero,supongo,igual,será,quizá(s),a lo mejor}

Preprocesado: se eliminan las acotaciones [le pregunta…] (idénticas en las 8,
no son habla del paciente). Densidades por 100 tokens del paciente.

El extractor NO abre el contenido para mostrarlo: `cargar_voz` devuelve texto y
segmentos para consumo interno del pipeline (tanda B no se lee).
"""
import os
import re
import csv

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEX = os.path.join(ROOT, "lexicons")

# --- clases gramaticales cerradas (declaradas por el diseño) ---
PRIMERA_PERSONA_SG = {"yo", "me", "mí", "mi", "conmigo"}
NEGACION = {"no", "ni", "nada", "nadie", "nunca", "jamás"}
CURSO_ESTABILIDAD = {"siempre", "nunca"}            # + frases abajo
CURSO_ESTABILIDAD_FRASES = {"de toda la vida", "de siempre"}
CURSO_CAMBIO = {"todavía", "aún"}                   # + frases + futuro abajo
CURSO_CAMBIO_FRASES = {"de momento", "por ahora", "ya no"}
ATENUADORES = {"aunque", "pero", "supongo", "igual", "será", "quizá", "quizás"}  # quizás = variante ortográfica de quizá (documentado)
ATENUADORES_FRASES = {"a lo mejor"}

# futuro (heurística, sin parser): futuro sintético -ré/-rás/-rá/-remos/-réis/-rán
_FUT_SINT = re.compile(r"^[a-záéíóúüñ]+r(é|ás|á|emos|éis|án)$")
# futuro perífrasico: ir a + infinitivo  -> bigramas {voy,vas,va,vamos,van} a
_FUT_PERIF_FRASES = {"voy a", "vas a", "va a", "vamos a", "van a"}

_TOKEN_RE = re.compile(r"[a-záéíóúüñ]+")
_ACOTACION_RE = re.compile(r"^\s*\[[^\]]*\]\s*$")


def _cargar_absolutistas():
    formas = set()
    frases = set()
    with open(os.path.join(LEX, "absolutistas_es.tsv"), encoding="utf-8") as f:
        for linea in f:
            if linea.startswith("#") or not linea.strip() or linea.lower().startswith("english"):
                continue
            partes = linea.rstrip("\n").split("\t")
            if len(partes) < 2:
                continue
            for forma in partes[1].split(","):
                forma = forma.strip().lower()
                if not forma:
                    continue
                (frases if " " in forma else formas).add(forma)
    return formas, frases


ABSOLUTISTAS, ABSOLUTISTAS_FRASES = _cargar_absolutistas()


def _cargar_nrc():
    pos, neg = set(), set()
    with open(os.path.join(LEX, "NRC-EmoLex-Spanish-v0.92.txt"), encoding="utf-8") as f:
        r = csv.DictReader(f, delimiter="\t")
        for row in r:
            w = (row.get("Spanish Word") or "").strip().lower()
            if not w:
                continue
            if row.get("positive") == "1":
                pos.add(w)
            if row.get("negative") == "1":
                neg.add(w)
    return pos, neg


NRC_POS, NRC_NEG = _cargar_nrc()


def cargar_voz(path):
    """Devuelve (texto_paciente, segmentos). `segmentos` = lista de textos, uno
    por cada hueco de pregunta (tras cada acotación), en orden del guion fijo.
    Las acotaciones se eliminan."""
    with open(path, encoding="utf-8") as f:
        lineas = f.read().splitlines()
    segmentos = []
    actual = []
    vistas_acotaciones = 0
    for ln in lineas:
        if _ACOTACION_RE.match(ln):
            if vistas_acotaciones > 0:
                segmentos.append("\n".join(actual).strip())
            actual = []
            vistas_acotaciones += 1
        else:
            actual.append(ln)
    if vistas_acotaciones > 0:
        segmentos.append("\n".join(actual).strip())
    else:
        # sin acotaciones: todo es un único segmento
        segmentos = ["\n".join(actual).strip()]
    texto_paciente = " ".join(s for s in segmentos if s)
    return texto_paciente, segmentos


def _tokenizar(texto):
    return _TOKEN_RE.findall(texto.lower())


def _contar_frases(texto_norm, frases):
    """cuenta apariciones de frases multipalabra sobre el texto tokenizado-unido."""
    n = 0
    for fr in frases:
        n += len(re.findall(r"(?<![a-záéíóúüñ])" + re.escape(fr) + r"(?![a-záéíóúüñ])", texto_norm))
    return n


FEATURE_NAMES = [
    "absolutistas",
    "primera_persona_sg",
    "afecto_positivo",
    "afecto_negativo",
    "curso_cambio",
    "curso_estabilidad",
    "negacion",
    "atenuadores",
]


def features_de_texto(texto):
    """Devuelve dict feature->densidad por 100 tokens del paciente."""
    toks = _tokenizar(texto)
    n = len(toks)
    texto_norm = " ".join(toks)  # para frases

    def dens(c):
        return (100.0 * c / n) if n > 0 else 0.0

    # 1. absolutistas (unigramas + frases)
    c_abs = sum(1 for t in toks if t in ABSOLUTISTAS) + _contar_frases(texto_norm, ABSOLUTISTAS_FRASES)
    # 2. 1ª persona singular (pronombres)
    c_1sg = sum(1 for t in toks if t in PRIMERA_PERSONA_SG)
    # 3. afecto NRC
    c_pos = sum(1 for t in toks if t in NRC_POS)
    c_neg = sum(1 for t in toks if t in NRC_NEG)
    # 4a. curso-cambio: clase + frases + futuro (sintético + perífrasico)
    c_cambio = sum(1 for t in toks if t in CURSO_CAMBIO)
    c_cambio += _contar_frases(texto_norm, CURSO_CAMBIO_FRASES)
    c_cambio += sum(1 for t in toks if _FUT_SINT.match(t))
    c_cambio += _contar_frases(texto_norm, _FUT_PERIF_FRASES)
    # 4b. curso-estabilidad: clase + frases
    c_estab = sum(1 for t in toks if t in CURSO_ESTABILIDAD)
    c_estab += _contar_frases(texto_norm, CURSO_ESTABILIDAD_FRASES)
    # 5. negación
    c_neg_gram = sum(1 for t in toks if t in NEGACION)
    # 6. atenuadores
    c_aten = sum(1 for t in toks if t in ATENUADORES) + _contar_frases(texto_norm, ATENUADORES_FRASES)

    return {
        "absolutistas": dens(c_abs),
        "primera_persona_sg": dens(c_1sg),
        "afecto_positivo": dens(c_pos),
        "afecto_negativo": dens(c_neg),
        "curso_cambio": dens(c_cambio),
        "curso_estabilidad": dens(c_estab),
        "negacion": dens(c_neg_gram),
        "atenuadores": dens(c_aten),
        "_n_tokens": n,
    }


def features_voz_global(path):
    texto, _ = cargar_voz(path)
    return features_de_texto(texto)


def features_voz_por_turno(path):
    """lista de dicts de features, uno por segmento (hueco de pregunta)."""
    _, segmentos = cargar_voz(path)
    return [features_de_texto(s) for s in segmentos]
