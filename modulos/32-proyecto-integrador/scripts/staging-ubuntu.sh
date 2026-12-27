#!/usr/bin/env bash
# Instala dependencias de Python sin sudo y ejecuta laboratorio nuevo.
# No instala Docker, no modifica firewall, no toca servidores existentes.
set -euo pipefail
if [[ $# -ne 1 || "$1" != "--authorized-disposable-linux-vm" || "$EUID" -eq 0 ]]; then
  printf '%s\n' 'Uso: bash scripts/staging-ubuntu.sh --authorized-disposable-linux-vm (Ubuntu propio descartable, usuario no root)' >&2
  exit 2
fi
cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."
if [[ ! -r /etc/os-release ]]; then exit 2; fi
if ! grep -Eq '^ID="?ubuntu"?$' /etc/os-release; then
  printf '%s\n' 'HOLD: perfil Ubuntu; no instalar automáticamente en otra distribución' >&2
  exit 2
fi
if [[ -e .lab32-stage || -L .lab32-stage || -e .venv || -L .venv ]]; then
  printf '%s\n' 'HOLD: instancia o venv existente; conservar y seguir runbook manual' >&2
  exit 2
fi
command -v docker >/dev/null
python3 -c 'import sys; assert sys.version_info[:2] == (3,12), "Python 3.12 requerido"'
umask 077
# Requiere acceso a PyPI/registry; revisar pins y tags antes de autorizar.
python3 -m venv .venv
.venv/bin/python -m pip install --require-hashes --only-binary=:all: -r requirements-tooling.txt
.venv/bin/python -m pip install -r requirements-test.txt -r requirements-postgres.txt
.venv/bin/python -m app.staging preflight
.venv/bin/python -m unittest discover -s tests -q
.venv/bin/python -m app.staging_local --authorized-disposable-linux-vm --agents-per-tenant 4
for phase in prepare bootstrap native restore-check up verify smoke; do
  .venv/bin/python -m app.staging "$phase" --authorized-disposable-linux-vm
done
printf '%s\n' 'Ensayo iniciado. Detener con app.staging stop; nunca down -v. Gate de producción permanece HOLD.'
