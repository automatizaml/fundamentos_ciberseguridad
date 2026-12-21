# Anexo E — Referencias de plataforma (no ejecutadas)

[Índice](../README.md)

Estas 30 consultas son opcionales y de referencia. Utilizar sólo herramientas ya instaladas en un entorno de aula aislado sin credenciales ni conexión exterior; no instalar, actualizar, iniciar servicios ni ejecutar herramientas de análisis externo para completar la práctica. Los comandos Git presuponen un checkout propio y los hashes se ejecutan desde el módulo. Las opciones pueden variar por versión; revisar documentación oficial. Esta tabla no demuestra ejecución ni disponibilidad.

| Plataforma | Comando | Interpretación |
|---|---|---|
| Git | `git --version` | Versión, no estado de seguridad |
| Git | `git status --short` | Cambios locales, no historial completo |
| Git | `git diff --check` | Detectar whitespace problemático, no SAST |
| Git | `git log -1 --format=%H` | Identidad del commit, no autor autenticado |
| Git | `git rev-parse HEAD` | Revisión local actual |
| Git | `git diff --stat` | Tamaño de cambios, no riesgo |
| Python | `python3 --version` | Versión de Python |
| Python | `python3 -m pip --version` | Identidad de gestor instalado |
| Python | `python3 -m unittest --help` | Opciones de pruebas |
| Node | `node --version` | Versión runtime |
| Node | `npm --version` | Versión de gestor |
| Docker | `docker --version` | Cliente instalado |
| Docker | `docker compose version` | Plugin de Compose |
| Nginx | `nginx -v` | Versión binario; no configuración activa |
| SCA | `pip-audit --help` | Opciones de herramienta, no consulta de avisos |
| SAST | `bandit --help` | Opciones de análisis, no análisis |
| SAST | `semgrep --version` | Identidad de herramienta |
| SBOM | `syft version` | Versión generador de inventario |
| SCA | `trivy --version` | Versión del cliente, no frescura de base |
| Firma | `cosign version` | Versión cliente, no verificación de confianza |
| CI | `gh --version` | CLI instalada, no autenticación |
| CI | `actionlint --version` | Versión del linter |
| PowerShell | `$PSVersionTable.PSVersion` | Versión intérprete |
| PowerShell | `Get-FileHash fixtures/arquitectura.json -Algorithm SHA256` | Hash local de bytes del fixture |
| Linux/macOS | `uname -s` | Familia del kernel |
| Linux | `sha256sum fixtures/arquitectura.json` | Identidad local |
| macOS | `shasum -a 256 fixtures/arquitectura.json` | Identidad local |
| PostgreSQL | `psql --version` | Cliente, no servidor ni política RLS |
| OpenSSL | `openssl version` | Versión CLI, no librería cargada en aplicación |
| Python | `python3 -m zipfile --help` | Opciones ZIP; no extracción de artefactos externos |

Para herramientas reales, separar versión, configuración efectiva, identidad del candidato, base de avisos y resultado. Nunca imprimir variables de entorno, secretos, configuración expandida ni tokens en evidencia. El análisis de repositorio y despliegues reales requiere un alcance diferente, permisos y revisión previa. Referencias R270, R271, R284, R287–R291.
