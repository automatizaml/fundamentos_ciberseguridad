#!/usr/bin/env bash
# Sólo PostgreSQL 17 instalado localmente; clúster propio, temporal, sin TCP.
set -euo pipefail
umask 077
test "$(id -u)" -ne 0 || { echo 'No ejecutar como root'; exit 2; }
for herramienta in initdb pg_ctl psql; do
  command -v "$herramienta" >/dev/null || { echo "Falta: $herramienta"; exit 2; }
done
case "$(initdb --version)" in *" 17."*) ;; *) echo 'Requiere PostgreSQL 17.x'; exit 2;; esac
base=$(mktemp -d /tmp/curso18-pg.XXXXXXXX)
dir_script=$(cd -- "$(dirname -- "$0")" && pwd)
limpiar() {
  if [[ -s "$base/data/postmaster.pid" ]]; then
    if ! pg_ctl -D "$base/data" -m fast -w stop >/dev/null; then
      echo "No se pudo parar el clúster; conservar directorio propio: $base" >&2
      return 1
    fi
  fi
  # Directorio creado exclusivamente por mktemp, no configurable.
  rm -rf -- "$base"
}
trap limpiar EXIT
mkdir "$base/sock"
initdb -D "$base/data" --auth-local=trust --auth-host=reject --no-locale --encoding=UTF8 -U lab_admin >/dev/null
pg_ctl -D "$base/data" -l "$base/servidor.log" -o "-p 5432 -c listen_addresses='' -c unix_socket_directories='$base/sock' -c unix_socket_permissions=0700" -w start >/dev/null
# -X evita .psqlrc; conexión al socket privado y base del clúster recién creado.
for archivo in 01-controles.sql 02-contexto-transaccional.sql 03-funciones-privilegios.sql; do
  env -i PATH="$PATH" HOME="$base" LC_ALL=C psql -X -h "$base/sock" -p 5432 -U lab_admin -d postgres -v ON_ERROR_STOP=1 -f "$dir_script/$archivo"
done
