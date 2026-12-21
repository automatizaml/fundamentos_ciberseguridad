# Anexo D — Herramientas de plataforma (no ejecutadas)

[Índice](../README.md)

Referencias de ayuda, versión e inspección local en un entorno de aula propio donde estén instaladas; no instalar, no conectar a bases de clientes, no ejecutar backup/restore sobre sistemas existentes. Un --help o --version no acredita configuración ni seguridad. Los hashes se calculan desde el módulo. En este entorno no se instalaron PostgreSQL, Odoo, PgBouncer, psycopg ni SQLAlchemy. Si falla por binario ausente, registrar NO_DISPONIBLE en vez de instalar sin autorización.

| Comando | Observación esperada |
|---|---|
| `psql --version` | Cliente, no versión de servidor |
| `postgres --version` | Binario servidor |
| `initdb --version` | Inicializador |
| `pg_ctl --version` | Supervisor |
| `pg_dump --version` | Herramienta backup lógico |
| `pg_restore --version` | Herramienta de restore |
| `pg_basebackup --version` | Backup físico |
| `pg_verifybackup --version` | Verificación de manifiesto de backup |
| `pg_receivewal --version` | Herramienta WAL |
| `pg_isready --version` | Herramienta de estado, no prueba autenticación |
| `psql --help` | Opciones de cliente |
| `pg_dump --help` | Formatos, opciones de RLS y alcance; sólo ayuda |
| `pg_restore --help` | Selección y restore; sólo ayuda |
| `pg_basebackup --help` | Opciones de copia física; sólo ayuda |
| `pg_verifybackup --help` | Verificación, no prueba de recuperación |
| `pg_dumpall --help` | Objetos globales, no extraer de host |
| `pg_ctl --help` | Gestión, no iniciar servidor |
| `initdb --help` | Inicialización, no ejecutar fuera del wrapper |
| `python3 -m pip --version` | Gestor Python, sin instalación |
| `python3 -m pip show psycopg` | Metadatos del paquete instalado si existe |
| `python3 -m pip show psycopg-pool` | Metadatos de pool si existe |
| `python3 -m pip show SQLAlchemy` | Versión de ORM instalada |
| `pgbouncer --version` | Cliente/daemon, no iniciar |
| `openssl version` | CLI TLS, no verificación de servidor |
| `docker --version` | Cliente, no ejecutar contenedor |
| `docker compose version` | Plugin, no leer secretos |
| `psql -?` | Ayuda; sin conexión |
| `git diff --check` | Revisión whitespace de copia propia |
| `git status --short` | Estado de copia propia |
| `Get-Command psql` | PowerShell: disponibilidad del binario |
| `Get-Command pg_dump` | PowerShell: disponibilidad herramienta |
| `Get-FileHash postgresql/01-controles.sql -Algorithm SHA256` | PowerShell: digest del SQL propio |
| `sha256sum postgresql/01-controles.sql` | Linux: identidad del script |
| `shasum -a 256 postgresql/01-controles.sql` | macOS: identidad del script |

**Total: 34 consultas no ejecutadas.**
