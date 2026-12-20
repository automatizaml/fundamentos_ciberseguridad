#!/usr/bin/env bash
# Orquesta una revisión acotada a las muestras del módulo.
set -euo pipefail
base="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
case "${1:-limpio}" in
    limpio|mixto) muestra="${1:-limpio}" ;;
    *) printf 'Muestra no permitida\n' >&2; exit 2 ;;
esac
if [[ $# -gt 2 ]]; then printf 'Use muestra y umbral\n' >&2; exit 2; fi
umbral="${2:-2}"
if python3 "$base/analizador.py" --muestra "$muestra" --umbral "$umbral"; then
    codigo=0
else
    codigo=$?
fi
case "$codigo" in
    0) printf 'Sin alerta según regla\n' >&2 ;;
    1) printf 'Alerta didáctica: revisar\n' >&2 ;;
    3) printf 'Muestra no válida o incompleta\n' >&2 ;;
    *) printf 'Error de ejecución o argumentos (%s)\n' "$codigo" >&2 ;;
esac
exit "$codigo"
