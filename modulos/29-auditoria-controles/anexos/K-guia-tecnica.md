# K. Programa técnico por plataforma (no ejecutado nativamente)

Este anexo reutiliza M11, M18, M20–28. Sólo sandbox separado, preprovisionado, owner explícito, datos ficticios, sin egress no autorizado. La auditoría técnica no implica escaneo, intrusión, explotación, credenciales ni cambios de producción. Consultas de referencia en C; prerequisitos versión y scope. Poner NO_EJECUTADO si herramienta no disponible.

| Dominio | Examinar | Prueba de aula prevista | Negativo / stop |
|---|---|---|---|
| Linux | versión, unit runtime, usuario, permisos declarados | observar usuario y permisos de fixture propio | usuario sin derecho no escribe ruta propia autorizada; no tocar archivos sistema |
| Nginx/TLS | configuración de sandbox, cert fixture/CA/hostname | validación offline certificado y servidor loopback de M11 | hostname distinto/caducado en fixture, no consultar dominio real |
| Docker | release digest, usuario/mounts, roles | inspección declarada y runtime contenedor aislado | no mount socket/admin, no acceso a directorios fuera de aula |
| PostgreSQL | rol runtime y flags RLS, políticas | dos tenants ficticios y query con rol no BYPASSRLS | a/b y rol no autorizado; no ejecutar cambios de política |
| FastAPI/identidad | DFD, sesión, scopes, revocación | fixture HTTP de aula, roles e identidad | revocación, tenant, objeto conocido; no clientes reales |
| Upload | tipo, tamaño, scanner y gate | marcador inocuo de M28, error y completitud | error no libera, archivo no atraviesa tenant |
| Windows/SQLServer | versión, cuenta, job y backup catálogo | BAK de aula, HEADERONLY/VERIFYONLY/restore nuevo y CHECKDB | consulta de empresa ajena denegada, no tocar Softland |
| Backup | catálogo, versioning y dominios | restore de copia propia a destino nuevo | dependencia compartida o faltante -> HOLD |
| SIEM | binding, salud/retención | logs sintéticos y marcador benigno | fuente no observada -> GAP, cliente otro tenant no lee |

## PostgreSQL: atención a rol efectivo
Ejemplos de lectura en DB exclusivamente de aula previamente aprovisionada según M18/M27:
~~~sql
SELECT current_database(),current_user,version();
SELECT relname, relrowsecurity, relforcerowsecurity
FROM pg_class WHERE relname='lab29_document';
SELECT rolname, rolsuper, rolbypassrls FROM pg_roles
WHERE rolname='lab29_reader';
SELECT polname,polcmd FROM pg_policy
WHERE polrelid='lab29_document'::regclass;
~~~
RLS restringe filas según política; owner normalmente puede evitar RLS y superuser/BYPASSRLS también. No concluir por flag; probar roles efectivos no privilegiados en sandbox, tablas y datos ficticios, recurso existe con actor autorizado y denegado en actor contrario. No conceder rol ni alterar RLS en curso. Negativo que retorna vacío por archivo inexistente no acredita control. El lab SQLite prueba capa app, no RLS. Referencia [PG17](https://www.postgresql.org/docs/17/ddl-rowsecurity.html).

## Backup y SQL Server
Seguir [guía M27](../../27-respuesta-forense-restauracion/anexos/M-guia-sqlserver.md) para SQL Server y [PG M27](../../27-respuesta-forense-restauracion/anexos/L-guia-postgres.md). Motor nativo no ejecutado. Separar backup, restore a nombre/ruta nuevos, integridad física, consulta exacta de negocio, permisos, roles y coherencia DB/objeto, ausencia de egress, owner. No restaurar sobre fuente, no usar REPLACE/clean ni detach/attach de bases reales. 
## Resultado
Cada control documenta versión, expected/observed, evidencia, positivo, negativo y alcance. Si herramienta responde con error, UNKNOWN; si prueba válida falla, FAIL; si parcial, PARTIAL. No instalar ni ejecutar motores, ni declarar cumplimiento desde estas referencias.
