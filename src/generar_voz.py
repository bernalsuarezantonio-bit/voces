"""
Capa 3 · generador de voces. Convierte un esqueleto JSON de outputs/ (T1..T8)
en una transcripción hablada, vía API de Claude. Reproducible y versionado.

Diseño (ver docs/DISENO_PILOTO.md, docs/GRAMATICA.md):
  - Filtra RECURSIVAMENTE todo bloque "_evidencia_interna" y el campo "id"
    antes de construir el prompt. El verbalizador es CIEGO al sustrato: no ve
    números, no ve identificador, y este script NUNCA carga mapping.json.
  - Verificación DURA antes de tocar la API: tras el filtrado, la cadena que
    se enviaría no puede contener ninguna clave "_evidencia_interna" ni ningún
    valor numérico/booleano suelto (los números de sustrato viven solo en
    _evidencia_interna, que se elimina; lo único que queda son descriptores de
    texto y frases de tiempo humano). Si algo se cuela, ABORTA; no llama.
  - Modelo: claude-sonnet (NO opus). El trabajo cognitivo ya está en el
    esqueleto; sonnet basta y es mucho más barato. Temperature expuesta,
    default 1.0 (voz natural, no determinista).
  - Guarda la transcripción y, JUNTO a ella, el prompt exacto enviado
    (system + user + modelo + temperature), para trazabilidad.

Clave de API: variable de entorno ANTHROPIC_API_KEY. Nunca hardcodeada.

Uso:
  python3 generar_voz.py --id T1 --dry-run      # verifica, NO llama a la API
  python3 generar_voz.py --id T1                 # genera (requiere API key)
  python3 generar_voz.py --id T2 --ropa "hombre de 30, estudiante" --temperature 0.9
"""
import argparse
import copy
import datetime
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "outputs")
VOCES_DIR = os.path.join(OUT_DIR, "voces")
PLANTILLA = os.path.join(ROOT, "prompts", "plantilla_capa3.txt")

MODELO_DEFAULT = "claude-sonnet-5"   # sonnet, NUNCA opus (ver docstring)
ROPA_DEFAULT = ("mujer de 44 años; ámbito laboral (el dominio que aparezca "
                "debe ser el trabajo); registro coloquial, español peninsular.")

CLAVE_EVIDENCIA = "_evidencia_interna"


def _filtrar(obj, eliminadas, ruta=""):
    """Devuelve una copia de `obj` sin ninguna clave `_evidencia_interna` (a
    cualquier profundidad) ni la clave de nivel superior `id`. Registra en
    `eliminadas` las rutas de las claves quitadas (para auditoría)."""
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            r = f"{ruta}.{k}" if ruta else k
            if k == CLAVE_EVIDENCIA or (ruta == "" and k == "id"):
                eliminadas.append(r)
                continue
            out[k] = _filtrar(v, eliminadas, r)
        return out
    if isinstance(obj, list):
        return [_filtrar(v, eliminadas, f"{ruta}[{i}]") for i, v in enumerate(obj)]
    return obj


def _numeros_sueltos(obj, ruta=""):
    """Rutas de cualquier valor numérico o booleano que quede en `obj` (tras
    filtrar). Deberían ser CERO: todo lo verbalizable es texto; los números de
    sustrato solo vivían en _evidencia_interna. Los dígitos DENTRO de cadenas
    (p. ej. 'unos 7 meses') no cuentan: son tiempo humano, texto legítimo."""
    hits = []
    if isinstance(obj, bool) or isinstance(obj, (int, float)):
        hits.append(f"{ruta} = {obj!r}")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            hits += _numeros_sueltos(v, f"{ruta}.{k}" if ruta else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            hits += _numeros_sueltos(v, f"{ruta}[{i}]")
    return hits


def _verificar_limpio(filtrado):
    """Verificación DURA. Lanza AssertionError si algo se cuela."""
    serial = json.dumps(filtrado, ensure_ascii=False)
    assert CLAVE_EVIDENCIA not in serial, \
        f"contaminación: la clave {CLAVE_EVIDENCIA!r} sigue en el JSON filtrado"
    sueltos = _numeros_sueltos(filtrado)
    assert not sueltos, f"contaminación: número/booleano de sustrato suelto -> {sueltos}"
    assert '"id"' not in serial, "contaminación: el campo 'id' sigue en el JSON filtrado"


def _slug(texto, n=24):
    s = re.sub(r"[^a-z0-9]+", "_", texto.lower()).strip("_")
    return s[:n].strip("_")


def construir_prompt(tid, ropa):
    with open(os.path.join(OUT_DIR, f"{tid}.json"), encoding="utf-8") as f:
        esqueleto = json.load(f)
    eliminadas = []
    filtrado = _filtrar(copy.deepcopy(esqueleto), eliminadas)
    _verificar_limpio(filtrado)

    with open(PLANTILLA, encoding="utf-8") as f:
        plantilla = f.read()
    system = plantilla.replace("{{ROPA}}", ropa)
    user = json.dumps(filtrado, ensure_ascii=False, indent=2)
    return system, user, filtrado, eliminadas


def _guardar(tid, ropa, system, user, salida, modelo, temperature, uso, out_dir=VOCES_DIR):
    os.makedirs(out_dir, exist_ok=True)
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    base = f"{tid}_{_slug(ropa)}_{ts}"
    ruta_voz = os.path.join(out_dir, base + ".txt")
    ruta_prompt = os.path.join(out_dir, base + ".prompt.json")
    with open(ruta_voz, "w", encoding="utf-8") as f:
        f.write(salida + "\n")
    with open(ruta_prompt, "w", encoding="utf-8") as f:
        json.dump({
            "id": tid, "ropa": ropa, "modelo": modelo, "temperature": temperature,
            "uso_tokens": uso, "timestamp": ts,
            "system": system, "user": user,
        }, f, ensure_ascii=False, indent=2)
    return ruta_voz, ruta_prompt


def main():
    ap = argparse.ArgumentParser(description="Generador de voces capa 3 (voces)")
    ap.add_argument("--id", required=True, help="T1..T8")
    ap.add_argument("--ropa", default=ROPA_DEFAULT)
    ap.add_argument("--temperature", type=float, default=1.0)
    ap.add_argument("--model", default=MODELO_DEFAULT)
    ap.add_argument("--max-tokens", type=int, default=2000)
    ap.add_argument("--out-dir", default=VOCES_DIR,
                    help="directorio de salida (p. ej. ../outputs/voces_B para la tanda B)")
    ap.add_argument("--dry-run", action="store_true",
                    help="Filtra, verifica y MUESTRA el prompt; NO llama a la API.")
    args = ap.parse_args()

    system, user, filtrado, eliminadas = construir_prompt(args.id, args.ropa)

    if args.dry_run:
        print("=" * 70)
        print(f"DRY-RUN {args.id}  ·  modelo={args.model}  temperature={args.temperature}")
        print("=" * 70)
        print(f"\n[a] CLAVES ELIMINADAS por el filtro ({len(eliminadas)}):")
        for r in eliminadas:
            print("   -", r)
        print("\n[verificación dura] PASA: sin _evidencia_interna, sin números "
              "sueltos, sin 'id'.")
        print("\n[b] PROMPT EXACTO QUE SE ENVIARÍA")
        print("\n----- SYSTEM -----")
        print(system)
        print("\n----- USER (JSON filtrado) -----")
        print(user)
        print("\n(NO se ha llamado a la API.)")
        return

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        sys.exit("ERROR: falta ANTHROPIC_API_KEY en el entorno. No se llama a la API.")
    try:
        import anthropic
    except ImportError:
        sys.exit("ERROR: falta el SDK 'anthropic' (pip install anthropic).")

    client = anthropic.Anthropic(api_key=api_key)
    resp = client.messages.create(
        model=args.model,
        max_tokens=args.max_tokens,
        temperature=args.temperature,
        system=system,
        messages=[{"role": "user", "content": user}],
    )
    salida = "".join(b.text for b in resp.content if getattr(b, "type", None) == "text")
    uso = {"input_tokens": resp.usage.input_tokens, "output_tokens": resp.usage.output_tokens}

    ruta_voz, ruta_prompt = _guardar(args.id, args.ropa, system, user, salida,
                                     args.model, args.temperature, uso, out_dir=args.out_dir)
    print(f"[{args.id}] tokens in={uso['input_tokens']} out={uso['output_tokens']}")
    print(f"voz    -> {ruta_voz}")
    print(f"prompt -> {ruta_prompt}")
    print("\n" + "=" * 70 + "\n" + salida + "\n" + "=" * 70)


if __name__ == "__main__":
    main()
