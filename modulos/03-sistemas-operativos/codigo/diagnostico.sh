#!/usr/bin/env bash
# Diagnóstico Bash/GNU de una carpeta creada exclusivamente para el laboratorio.
set -euo pipefail
umask 077
directorio="$(mktemp -d)"
archivo="$directorio/registro.txt"
# Eliminar solo la ruta de archivo conocida y el directorio si está vacío.
limpiar() {
    rm -f -- "$archivo"
    rmdir -- "$directorio"
}
trap limpiar EXIT
printf 'registro de prueba\n' > "$archivo"
printf 'Modo archivo: '
stat -c '%a' -- "$archivo"
printf 'Modo directorio: '
stat -c '%a' -- "$directorio"
printf 'Bytes: '
wc -c < "$archivo"
printf 'SHA-256: '
sha256sum -- "$archivo" | cut -d ' ' -f 1
printf 'PID de esta shell: %s\n' "$$"
