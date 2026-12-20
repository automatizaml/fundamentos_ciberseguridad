# Anexo 04-D — Git, pruebas y entorno de Python

[Índice](../README.md) · [Teoría](../09-git-y-entornos.md) · [Git local](../laboratorios/04H-git.md)

Solo repo temporal preparado en 04-H. Variable g indica su ruta; no uses ejemplos de escritura en el repositorio público del curso. O = observa, L = modifica exclusivamente el repo/entorno de prueba, C = herramienta/entorno. Los ejemplos pertenecen a distintos momentos del laboratorio, no todos aplican en orden. No se incluyen push, reset destructivo, clean, cambios globales ni reescritura de historial.

## Git

| Tipo | Ejemplo Bash | Propósito |
|---|---|---|
| O | `git --version` | versión instalada |
| O | `git help status` | referencia local |
| O | `git status --help` | ayuda de comando |
| L | `git -C "$g" init --initial-branch=main --template=` | inicializa solo carpeta nueva |
| L | `git -C "$g" config --local user.name "Estudiante Demo"` | identidad ficticia local |
| L | `git -C "$g" config --local user.email "estudiante@example.invalid"` | correo ficticio local |
| O | `git -C "$g" config --local --list` | configuración local, no publicar metadatos reales |
| O | `git -C "$g" rev-parse --show-toplevel` | raíz del repo |
| O | `git -C "$g" status` | estado explicativo |
| O | `git -C "$g" status --short` | estado compacto |
| O | `git -C "$g" status --porcelain` | formato pensado para scripts |
| O | `git -C "$g" diff` | cambios no staged |
| O | `git -C "$g" diff -- regla.py` | limita diff a archivo |
| O | `git -C "$g" diff --stat` | resumen cuantitativo del cambio |
| O | `git -C "$g" diff --check` | ciertos problemas de whitespace, no seguridad |
| L | `git -C "$g" add -- regla.py` | prepara solo ruta conocida |
| O | `git -C "$g" diff --cached` | índice frente a HEAD |
| O | `git -C "$g" diff --cached --name-only` | lista rutas preparadas |
| O | `git -C "$g" ls-files` | rutas rastreadas/índice |
| O | `git -C "$g" check-ignore -v __pycache__/ejemplo.pyc` | regla de ignore aplicable |
| L | `git -C "$g" commit -m "Regla didáctica"` | confirma índice revisado en repo propio |
| O | `git -C "$g" log --oneline -5` | historial breve |
| O | `git -C "$g" log --oneline --all --decorate` | referencias/historial local |
| O | `git -C "$g" show --stat HEAD` | metadatos y resumen de último commit |
| O | `git -C "$g" show HEAD:regla.py` | contenido de archivo en HEAD |
| O | `git -C "$g" rev-parse HEAD` | identificador del commit actual |
| O | `git -C "$g" branch --show-current` | rama actual (vacío si HEAD separado) |
| O | `git -C "$g" branch --list` | ramas locales |
| L | `git -C "$g" switch -c umbral-cuatro` | crea y cambia rama de ensayo |
| O | `git -C "$g" diff main..umbral-cuatro` | diferencia de snapshots |
| O | `git -C "$g" log main..umbral-cuatro --oneline` | commits accesibles desde rama y no main |
| O | `git -C "$g" remote -v` | remotos definidos; en práctica vacío, no conecta |
| O | `git -C "$g" rev-list --all --count` | número de commits alcanzables desde referencias |
| O | `git -C "$g" ls-tree --name-only HEAD` | nombres del árbol del commit |
| O | `git -C "$g" log -- regla.py` | historial de ruta |
| O | `git -C "$g" show --format=fuller --no-patch HEAD` | metadatos de autor/committer; no autentica persona |

No compartas historial que contenga datos sensibles. Si hubo exposición accidental de credenciales, la rotación y respuesta al incidente son necesarias; borrar el archivo no revoca accesos. No se aborda aquí reescritura de historial, administración remota ni firmas.

## Entorno Python y pruebas

Desde directorio del módulo, en una carpeta de trabajo propia según ejemplo, consulta:

| Tipo | Comando | Propósito |
|---|---|---|
| O | `python3 --version` | versión del intérprete |
| O | `python3 -c "import sys; print(sys.executable)"` | ruta local del runtime |
| O | `python3 -c "import sys; print(sys.prefix != sys.base_prefix)"` | indicio de entorno virtual activo |
| L | `python3 -m venv .venv` | crea entorno dentro de copia nueva; puede necesitar paquete venv |
| O | `.venv/bin/python --version` | ejecuta intérprete de venv sin activación (POSIX) |
| O | `.venv\Scripts\python.exe --version` | intérprete venv en Windows |
| C | `python3 -m pip --version` | versión pip si instalado, no instala |
| C | `python3 -m pip list` | paquetes del entorno, no certificar seguridad |
| C | `python3 -m pip check` | inconsistencias de requisitos instalados, no busca CVE |
| O | `python3 -m unittest -h` | opciones de unittest |
| O | `python3 -m unittest discover -s tests -v` | pruebas del módulo |
| O | `python3 -m unittest discover -s tests -k test_sufijo -v` | filtro de pruebas |
| O | `python3 -B -m unittest discover -s tests -v` | no escribe pyc; para ensayo rápido parte de copia sin cachés |
| O | `python3 -m unittest discover -s tests -f -v` | detiene tras primer error/fallo |
| O | `python3 -m json.tool` | con stdin JSON ficticio, valida sintaxis y presenta |
| O | `python3 codigo/analizador.py --help` | interfaz y opciones |
| C | `bash -n codigo/ejecutar_revision.sh` | sintaxis de wrapper |
| C | `git diff --check` | solo en repo de ensayo: revisión de problemas de whitespace |

Sin instalar dependencias: usa Python estándar. Si venv no está disponible, conserva el intérprete actual y documenta. No uses pip indiscriminadamente, ni copies credenciales a env. Fuentes R38, R40 y R41. No todos los comandos de referencia fueron ejecutados.
