#!/usr/bin/env bash
# Sólo directorio temporal propio; se elimina al terminar.
set -euo pipefail
umask 077
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
printf '%s\n' 'dato aula' > "$d/entrada"
chmod 600 "$d/entrada"
cp -- "$d/entrada" "$d/copia"
test "$(stat -c '%a' "$d/entrada")" = 600
cmp -s -- "$d/entrada" "$d/copia"
printf '%s\n' 'modo=600' 'copia_igual=si'
