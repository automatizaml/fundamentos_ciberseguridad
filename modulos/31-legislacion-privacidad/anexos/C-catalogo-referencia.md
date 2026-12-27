# Catálogo técnico complementario (referencia, no ejecutado)

Comandos de consulta o configuración de referencia, no ejecutados en esta unidad. Aplicar únicamente en sandbox propio autorizado, con datos ficticios; revisar identidad, versión, permisos y resultado antes de ejecutar. Nunca imprimir datos personales, secretos, cuerpos ni configuración sensible en reportes. Los ejemplos no constituyen auditoría, cumplimiento o certificación. No conectar producción. Adaptar nombres LAB y rutas a objetos propios de aula. Las consultas de catálogos/procesos muestran configuración, no prueba de comportamiento. Para sintaxis: [PostgreSQL 17](https://www.postgresql.org/docs/17/), [SQLite](https://sqlite.org/cli.html), [Docker](https://docs.docker.com/reference/cli/docker/), [systemd](https://www.freedesktop.org/software/systemd/man/), [OpenSSL](https://docs.openssl.org/), [Git](https://git-scm.com/docs), [Python](https://docs.python.org/3/), [Microsoft SQL Server](https://learn.microsoft.com/sql/), [Nginx](https://nginx.org/en/docs/).

## Linux y almacenamiento (consultas)
| # | Comando de referencia | Interpretación / precaución |
|---:|---|---|
| 1 | `date -u +%FT%TZ` | referencia UTC; no sello de tiempo acreditado |
| 2 | `timedatectl status` | reloj, zona, sincronización; no prueba de reloj histórico |
| 3 | `timedatectl show -p NTPSynchronized` | estado de sincronización observado |
| 4 | `stat -c '%a %U %G %n' ./LAB.pdf` | permisos POSIX y propietario de archivo ficticio |
| 5 | `namei -l ./LAB.pdf` | permisos de componentes de ruta |
| 6 | `getfacl -- ./LAB.pdf` | ACL adicional; requiere paquete |
| 7 | `find ./LAB -type f -printf '%m %p\n'` | modos de archivos propios, no leer contenido |
| 8 | `sha256sum ./LAB.pdf` | integridad de bytes; no identidad o fecha |
| 9 | `findmnt -T ./LAB.pdf` | FS efectivo, opciones de montaje |
| 10 | `lsblk -o NAME,TYPE,FSTYPE` | capa de almacenamiento; no prueba de cifrado |
| 11 | `systemctl show lab.service -p User -p Group` | identidad servicio de sandbox |
| 12 | `systemctl show lab.service -p NoNewPrivileges -p ProtectSystem` | controles de unidad, verificar ejecución |
| 13 | `journalctl --disk-usage` | tamaño de journal; no contenido |
| 14 | `systemctl show lab.service -p LogsDirectory -p StateDirectory` | directorios configurados; permisos restringidos |
| 15 | `ss -lnt` | puertos locales escuchando, sin escaneo externo |
| 16 | `openssl version` | versión de herramienta; no evidencia de uso correcto |
| 17 | `openssl dgst -sha256 ./LAB.pdf` | digest mismo objeto local |
| 18 | `openssl x509 -in ./LAB-cert.pem -noout -dates` | vigencia X.509 de fixture; no FEA |
| 19 | `openssl x509 -in ./LAB-cert.pem -noout -issuer -subject` | emisor/sujeto ficticios; no acreditación |
| 20 | `git status --short` | cambios locales en repo de curso |
| 21 | `git ls-files 'modulos/31-*'` | archivos versionados; confirmar que no hay expedientes |
| 22 | `git diff --stat` | alcance de cambios, no imprimir diff con secretos |

## PostgreSQL 17 (consultas; conectar solo DB local ficticia con rol mínimo)
Usar cliente previamente configurado para sandbox; no contraseñas en CLI. Consultar catálogos, nunca SELECT indiscriminado de personas.

| # | SQL / comando | Interpretación / precaución |
|---:|---|---|
| 23 | `SELECT version();` | versión real del servidor |
| 24 | `SELECT current_user, session_user;` | rol efectivo e inicial |
| 25 | `SHOW row_security;` | parámetro, no valida políticas |
| 26 | `SELECT rolname,rolsuper,rolbypassrls FROM pg_roles WHERE rolname='lab_app';` | privilegios de rol ficticio |
| 27 | `SELECT relname,relrowsecurity,relforcerowsecurity FROM pg_class WHERE relname='lab_docs';` | habilitación RLS/FORCE |
| 28 | `SELECT schemaname,tablename,policyname,cmd FROM pg_policies WHERE tablename='lab_docs';` | cobertura de políticas, no conducta |
| 29 | `SELECT grantee,privilege_type FROM information_schema.role_table_grants WHERE table_name='lab_docs';` | permisos declarados visibles |
| 30 | `SELECT has_table_privilege('lab_app','lab_docs','SELECT');` | permiso de tabla, no filas visibles |
| 31 | `SELECT current_setting('app.tenant',true);` | contexto ficticio; no confiar en valor del cliente |
| 32 | `SELECT count(*) FROM lab_docs;` | bajo rol y tenant de prueba; comparar oráculo |
| 33 | `SHOW ssl;` | configuración servidor, no conexión individual |
| 34 | `SELECT ssl,version,cipher FROM pg_stat_ssl WHERE pid=pg_backend_pid();` | TLS de propia conexión |
| 35 | `SELECT pg_size_pretty(pg_database_size(current_database()));` | tamaño, no contenido |
| 36 | `SELECT now(), current_setting('TimeZone');` | tiempo y zona de sesión |
| 37 | `SHOW log_statement;` | nivel de logging; contrastar exposición con datos sintéticos |
| 38 | `SHOW log_min_duration_statement;` | umbral de logging; revisar parámetros y datos |
| 39 | `SELECT table_name,column_name,data_type FROM information_schema.columns WHERE table_name='lab_docs';` | inventario estructural de aula |
| 40 | `SELECT conname,contype FROM pg_constraint WHERE conrelid='lab_docs'::regclass;` | restricciones declaradas |
| 41 | `SELECT indexname FROM pg_indexes WHERE tablename='lab_docs';` | índices, no autorización |
| 42 | `SELECT pg_get_userbyid(relowner) FROM pg_class WHERE relname='lab_docs';` | propietario y posible bypass |

## SQLite / SQL Server / Docker / Nginx (consulta)
| # | Comando de referencia | Interpretación / precaución |
|---:|---|---|
| 43 | `sqlite3 --version` | versión CLI, distinta biblioteca Python |
| 44 | `sqlite3 -readonly ./LAB.db 'PRAGMA integrity_check;'` | integridad del archivo ficticio; no completitud |
| 45 | `sqlite3 -readonly ./LAB.db 'PRAGMA foreign_key_check;'` | inconsistencias referenciales; no volcar filas reales |
| 46 | `sqlite3 -readonly ./LAB.db 'PRAGMA journal_mode;'` | modo de journal |
| 47 | `SELECT SERVERPROPERTY('ProductVersion');` | SQL Server de VM propia |
| 48 | `SELECT name,recovery_model_desc FROM sys.databases WHERE name='LAB';` | modelo recuperación DB ficticia |
| 49 | `SELECT HAS_PERMS_BY_NAME(DB_NAME(),'DATABASE','SELECT');` | permisos SQL Server, no RLS real |
| 50 | `SELECT name,is_disabled FROM sys.server_principals WHERE name='lab_app';` | cuenta de aula, permisos catálogo |
| 51 | `docker version` | cliente/daemon; solo host lab |
| 52 | `docker compose version` | versión compose |
| 53 | `docker compose ps` | servicios del proyecto local ficticio |
| 54 | `docker inspect --format '{{.Config.User}}' LAB` | usuario contenedor, no volcar Env |
| 55 | `docker inspect --format '{{.HostConfig.ReadonlyRootfs}}' LAB` | root FS solo lectura |
| 56 | `docker inspect --format '{{.HostConfig.Privileged}}' LAB` | modo privilegiado; evita inspect completo |
| 57 | `nginx -v` | versión proxy |
| 58 | `nginx -t -c /ruta/lab/nginx.conf` | valida sintaxis/archivos sandbox; no reload |
| 59 | `python3 -c "import sqlite3;print(sqlite3.sqlite_version)"` | versión motor embebido; ver anexo ejecutado |
| 60 | `python3 -m unittest discover -s tests -v` | regresión módulo; ver registro ejecutado |

## Cambios: solo laboratorio aislado, revisión previa
| # | Operación | Riesgo / verificación |
|---:|---|---|
| 61 | `chmod 600 ./LAB.pdf` | cambia permiso de fixture; comprobar propietario/ACL |
| 62 | `BEGIN; SET LOCAL app.tenant='A'; SELECT count(*) FROM lab_docs; ROLLBACK;` | contexto temporal solo en DB LAB; verificar rol y política |
| 63 | `ALTER TABLE lab_docs ENABLE ROW LEVEL SECURITY;` | cambio restrictivo en esquema LAB; pruebas con rol legítimo |
| 64 | `ALTER TABLE lab_docs FORCE ROW LEVEL SECURITY;` | revisar owner, migración y rollback exclusivamente aula |
| 65 | `sqlite3 ./LAB.db '.backup ./LAB-copy.db'` | crea copia de fixture; confirmar destino vacío y permisos |
| 66 | `git diff --check` | detecta whitespace, no valida ausencia de PII (consulta) |

No se ejecutan cambios de infraestructura en el módulo. Cada consulta que involucra servicios externos al código de aula sigue pendiente; los comandos ejecutados de Python se registran aparte.
