#!/usr/bin/env bash
# Genera la tanda CANÓNICA de voces para los jueces (T1..T8), homogénea:
# misma plantilla final, mismo guion de entrevista, misma ropa (mujer 44,
# laboral), modelo claude-sonnet-5, temperature 1.0, max-tokens 3000.
#
# Antes de generar, archiva lo que ya haya en outputs/voces/ (las T1/T2 del
# piloto de calibrado) en outputs/voces/piloto_plantilla/ con sufijo _piloto:
# NO entran en el set de jueces. Ver docs/DISENO_PILOTO.md.
#
# Requisitos: export ANTHROPIC_API_KEY=...  y  pip install anthropic
# Uso:  bash correr_tanda_jueces.sh
set -euo pipefail
cd "$(dirname "$0")/src"

: "${ANTHROPIC_API_KEY:?ERROR: exporta ANTHROPIC_API_KEY antes de correr}"
python3 -c "import anthropic" 2>/dev/null || { echo "ERROR: pip install anthropic"; exit 1; }

VOCES="../outputs/voces"
PILOTO="$VOCES/piloto_plantilla"
mkdir -p "$PILOTO"

# --- 1) archiva el piloto (solo la primera vez: si piloto_plantilla ya tiene
#         .txt, se asume archivado y no se toca nada, para no tragarse la
#         tanda canónica en un re-run) ---
shopt -s nullglob
ya_archivado=("$PILOTO"/*.txt)
top=("$VOCES"/*.txt "$VOCES"/*.prompt.json)
if [ ${#ya_archivado[@]} -eq 0 ] && [ ${#top[@]} -gt 0 ]; then
  echo ">> archivando piloto (${#top[@]} ficheros) en $PILOTO"
  for f in "${top[@]}"; do
    base="$(basename "$f")"
    case "$base" in
      *.prompt.json) nuevo="${base%.prompt.json}_piloto.prompt.json" ;;
      *.txt)         nuevo="${base%.txt}_piloto.txt" ;;
      *)             nuevo="${base}_piloto" ;;
    esac
    mv "$f" "$PILOTO/$nuevo"
  done
else
  echo ">> no se archiva (piloto ya archivado o outputs/voces vacío)"
fi
shopt -u nullglob

# --- 2) tanda canónica: 8 voces, misma ropa (default del script), plantilla final ---
for t in T1 T2 T3 T4 T5 T6 T7 T8; do
  echo ">> generando $t"
  python3 generar_voz.py --id "$t" --max-tokens 3000
done

echo ">> hecho. Voces canónicas en $VOCES (piloto en $PILOTO)."
