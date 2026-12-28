#!/usr/bin/env bash
# LAB32 RC1. Sin sudo, sin servicios persistentes, sin puertos públicos.
set -euo pipefail
umask 077
cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."
if [[ "$EUID" == 0 || "$(uname -s)" != Linux || "${2:-}" != --authorized-disposable-linux-vm ]]; then
  echo 'Uso en VM Linux propia sin root: bash scripts/lab32.sh ACCION --authorized-disposable-linux-vm' >&2
  exit 2
fi
action=$1
shift 2
python_bin="$HOME/.lab32-env-rc1/bin/python"
case "$action" in
  instalar)
    if [[ $# != 0 || -e "$HOME/.lab32-env-rc1" || -L "$HOME/.lab32-env-rc1" || -e "$HOME/.lab32-rc1" || -L "$HOME/.lab32-rc1" ]]; then
      echo 'HOLD · revisar argumentos o instalación existente. No se sobrescribirá.' >&2
      exit 2
    fi
    python3.12 -c 'import sys, venv; sys.exit(sys.version_info[:2] != (3, 12))'
    mkdir -m 700 "$HOME/.lab32-env-rc1"
    python3.12 -m venv "$HOME/.lab32-env-rc1"
    "$python_bin" -m pip install --require-hashes --only-binary=:all: -r requirements-tooling.txt
    "$python_bin" -m pip install --only-binary=:all: -r requirements-test.txt
    "$python_bin" -m pip check
    action=preparar
    ;;
  preparar|iniciar|estado|usuario|detener|pruebas|diagnostico) ;;
  *) echo 'Acciones: instalar preparar iniciar estado usuario detener pruebas diagnostico' >&2; exit 2 ;;
esac
if [[ ! -x "$python_bin" ]]; then
  echo 'Falta el entorno privado ~/.lab32-env-rc1. Revisar la guía de instalación.' >&2
  exit 1
fi
case "$action" in
  pruebas) exec "$python_bin" -m unittest discover -s tests -q ;;
  diagnostico)
    "$python_bin" -c 'from app.supply import packages; import sys; missing=[x["name"] for x in packages() if not x["match"]]; print("Dependencias distintas:", missing); sys.exit(bool(missing))'
    "$python_bin" -m app.archive_acceptance --authorized-disposable-linux-vm
    exec "$python_bin" -m app.staging_local --authorized-disposable-linux-vm --agents-per-tenant 4 ;;
  *) exec "$python_bin" -m app.lab30 "$action" --authorized-disposable-linux-vm "$@" ;;
esac
