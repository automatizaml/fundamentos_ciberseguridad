# Anexo E — Referencias de plataforma y verificación de cambios

[Índice](../README.md) · [Comandos ejecutados](D-comandos.md)

Las siguientes 20 entradas son **referencias no ejecutadas** en la validación editorial: Git requiere una copia de trabajo propia; los intérpretes/CLI de otras plataformas pueden no estar instalados. No prueban un sistema real. Ejecutar comandos solo en la copia autorizada del curso, sin modificar configuración ni conectarse a servidores. No ejecutar instalaciones para completar una práctica. Consulte R260, R261, R270–R272.

| Plataforma/requisito | Comando de consulta | Interpretación y límite |
|---|---|---|
| Git local | `git --version` | Versión del cliente, no de servidor |
| Git local | `git rev-parse --show-toplevel` | Raíz de repositorio; comprobar destino |
| Git local | `git rev-parse HEAD` | Identidad de commit actualmente seleccionado |
| Git local | `git status --short` | Cambios locales; una revisión no fija archivos sin commit |
| Git local | `git diff --stat` | Resumen de cambios sin stage, no evaluación de seguridad |
| Git local | `git diff --check` | Errores de espacios/marcadores en diff; no pruebas funcionales |
| Git local | `git diff --cached --stat` | Cambios preparados para commit |
| Git local | `git diff --cached --check` | Calidad textual del diff preparado |
| Git local | `git show --stat --oneline HEAD` | Archivos cambiados en el commit corriente |
| Git local | `git log -1 --format=%H` | SHA de commit, contrastar candidato |
| Git local, ruta de aula | `git hash-object fixtures/baseline_simulado.json` | Identidad Git del blob (diferente de SHA-256 directo); desde módulo |
| Windows PowerShell y launcher | `py -3.12 --version` | Comprobar intérprete antes de practicar |
| Windows PowerShell | `Get-Command py -ErrorAction SilentlyContinue` | Disponibilidad del launcher; no instala |
| Windows PowerShell | `py -3.12 -B -m unittest discover -s tests -q` | Equivalencia para suite, no verificada en Windows |
| Windows PowerShell, desde módulo | `Get-FileHash -Algorithm SHA256 fixtures/baseline_simulado.json` | Hash directo del archivo, contrastar bytes |
| macOS, Python disponible | `python3 --version` | No asumir que es 3.12 |
| macOS, desde módulo | `shasum -a 256 fixtures/baseline_simulado.json` | SHA-256 de bytes; no equivale a digest de JSON normalizado |
| CLI SQLite instalado | `sqlite3 --version` | Versión CLI; puede diferir del SQLite enlazado a Python |
| CLI SQLite instalado | `sqlite3 :memory: "SELECT sqlite_version();"` | Consulta de versión sin DB en disco |
| CLI SQLite instalado | `sqlite3 :memory: "PRAGMA integrity_check;"` | Integridad de DB vacía en memoria; no es recuperación |

La salida de Git puede contener nombres de archivos locales; no publicar contenido reservado. Los comandos de inspección no sustituyen los ensayos de aislamiento, transacción y regresión. No se requiere ninguno para aprobar las actividades estándar.
