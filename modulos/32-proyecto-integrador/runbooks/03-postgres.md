# Runbook 03 · PostgreSQL 17, roles, RLS y API (candidato no ejecutado)

No hay PostgreSQL/psycopg/Docker en entorno editorial. Versión candidata vigente PG v9; SQLite sigue en v8. Leer además [runbook 16](16-siem-v1.8-escala.md). Este procedimiento exige VM propia, base nueva lab32, dos tenants ficticios, operador autorizado, sin datos reales. Adaptador y SQL se prepararon, no se verificaron nativamente. No usar credenciales postgres para API. No conectar cluster de Odoo/Softland.

## 1. Prerrequisitos y bootstrap de motor
Si ya existe .lab32 local SQLite, usar otra copia del módulo para evitar mezcla; este procedimiento presupone carpeta nueva. Verificar versiones, lock con hashes, digests, psql y psycopg compatibles. El override publica DB sólo en 127.0.0.1:55432 para bootstrap; no publicar Internet; validar bind real y retirar puerto cuando ya no se precise. PostgreSQL de aula no tiene TLS DB configurado: sólo red aislada, producción requiere transporte autenticado apropiado.

~~~bash
export LAB_UID="$(id -u)"
export LAB_GID="$(id -g)"
test "$LAB_UID" != 0
test "$LAB_GID" != 0
python -m app.pg_prepare admin
docker compose -f compose.yaml -f compose.postgres.yaml up -d db
docker compose -f compose.yaml -f compose.postgres.yaml ps
~~~
El secret bootstrap queda en archivo privado, no imprimir. Si secret no es legible por entrypoint por UID/permisos, revisar Compose runtime y mecanismo de secrets sin hacerlo público. En una base vacía, ejecutar roles/esquema mediante stdin administrador local del container:
~~~bash
docker compose -f compose.yaml -f compose.postgres.yaml exec -T db psql -U postgres -d lab32 < infra/postgres/00-roles.sql
docker compose -f compose.yaml -f compose.postgres.yaml exec -T db psql -U postgres -d lab32 < infra/postgres/01-schema.sql
docker compose -f compose.yaml -f compose.postgres.yaml exec -T db psql -U postgres -d lab32 < infra/postgres/03-v2-identities.sql
docker compose -f compose.yaml -f compose.postgres.yaml exec -T db psql -U postgres -d lab32 < infra/postgres/05-v3-mfa.sql
docker compose -f compose.yaml -f compose.postgres.yaml exec -T db psql -U postgres -d lab32 < infra/postgres/07-v4-agents.sql
docker compose -f compose.yaml -f compose.postgres.yaml exec -T db psql -U postgres -d lab32 < infra/postgres/09-v5-soc.sql
docker compose -f compose.yaml -f compose.postgres.yaml exec -T db psql -U postgres -d lab32 < infra/postgres/11-v6-siem.sql
docker compose -f compose.yaml -f compose.postgres.yaml exec -T db psql -U postgres -d lab32 < infra/postgres/13-v7-siem-origin.sql
docker compose -f compose.yaml -f compose.postgres.yaml exec -T db psql -U postgres -d lab32 < infra/postgres/15-v8-siem-runtime.sql
docker compose -f compose.yaml -f compose.postgres.yaml exec -T db psql -U postgres -d lab32 < infra/postgres/17-v9-siem-scale.sql
~~~
Las políticas se aplican a tablas tenant. No ejecutar dos veces sobre cluster preexistente. La instancia es candidata sin validación nativa.

## 2. Login de aplicación y de seed
Entrar al cliente psql interactivo del **contenedor de aula**:
~~~bash
docker compose -f compose.yaml -f compose.postgres.yaml exec db psql -U postgres -d lab32
~~~
~~~sql
CREATE ROLE lab32_runtime LOGIN IN ROLE lab32_app NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
CREATE ROLE lab32_bootstrap LOGIN IN ROLE lab32_seed NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
CREATE ROLE lab32_worker_runtime LOGIN IN ROLE lab32_worker NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS NOREPLICATION;
\password lab32_worker_runtime
\password lab32_runtime
\password lab32_bootstrap
\q
~~~
Asignar tres contraseñas largas aleatorias ficticias diferentes (gestor local, no chat, ni historial shell). Generar archivos DSN por prompt oculto con los mismos valores; sólo prueba:
~~~bash
python -m pip install -r requirements-postgres.txt
python -m app.pg_prepare dsn
python -m app.cli init --dsn-file .lab32-pg-seed-dsn
python -m app.pg_prepare worker --keys .lab32/keys.json
python -m app.tls_lab .lab32-tls
~~~
Archivos .lab32-pg-dsn para API red db:5432, host-dsn para pruebas loopback, seed-dsn para inicialización. App escribe llaves y credenciales ficticias locales. Si se interrumpe seed, no repetir sin verificar estado; usar nueva base mediante procedimiento de aula autorizado. Deshabilitar login bootstrap mediante admin:
~~~sql
ALTER ROLE lab32_bootstrap NOLOGIN;
REVOKE lab32_seed FROM lab32_bootstrap;
~~~
Restringir/retirar DSN seed de archivos de aula con procedimiento propio (no imprimir).
## 3. Contrato RLS
Con psql host (password interactivo, no DSN en argumentos):
~~~bash
psql -h 127.0.0.1 -p 55432 -U lab32_runtime -d lab32 -f infra/postgres/02-rls-contract.sql
psql -h 127.0.0.1 -p 55432 -U lab32_runtime -d lab32 -f infra/postgres/04-v2-contract.sql
psql -h 127.0.0.1 -p 55432 -U lab32_runtime -d lab32 -f infra/postgres/06-v3-mfa-contract.sql
psql -h 127.0.0.1 -p 55432 -U lab32_runtime -d lab32 -f infra/postgres/08-v4-agent-contract.sql
psql -h 127.0.0.1 -p 55432 -U lab32_runtime -d lab32 -f infra/postgres/10-v5-soc-contract.sql
psql -h 127.0.0.1 -p 55432 -U lab32_runtime -d lab32 -f infra/postgres/12-v6-siem-contract.sql
psql -h 127.0.0.1 -p 55432 -U lab32_runtime -d lab32 -f infra/postgres/14-v7-origin-contract.sql
psql -h 127.0.0.1 -p 55432 -U lab32_runtime -d lab32 -f infra/postgres/16-v8-runtime-contract.sql
psql -h 127.0.0.1 -p 55432 -U lab32_runtime -d lab32 -f infra/postgres/18-v9-scale-contract.sql
psql -h 127.0.0.1 -p 55432 -U lab32_worker_runtime -d lab32 -f infra/postgres/19-v9-worker-contract.sql
~~~
Valida ausencia de contexto, SELECT/INSERT/UPDATE positivos/negativos y rollback de fixture. Deber reproducirse con pool/reuse, transacción abortada y otros roles. Si falla, HOLD: conservar error redacted, no elevar a superuser para pasar.
La migración v2, la v3 MFA del [runbook 10](10-identidad-mfa-v1.2.md) y el smoke PostgreSQL con API se explican en [runbook 09](09-ampliacion-v1.1.md). Ejecutar el smoke sólo sobre una base nueva independiente, pues modifica fixtures y crea registros.

## 4. API y edge
~~~bash
docker compose -f compose.yaml -f compose.postgres.yaml config --quiet
docker compose -f compose.yaml -f compose.postgres.yaml up -d --build api edge
python -m app.client --edge
~~~
El contrato API usa mismo código, DSN runtime de archivo read-only. Verificar secrets perms y conexión particular; no mostrar DSN. No se ejecutó test suite completa en PG: replicar contratos y concurrencia con fixture, diseñar backup/PITR nativo separado. La CLI backup/audit/restore es exclusiva SQLite y no debe usarse para PG. Prueba de PG no autoriza release.
## 5. Cierre
Detener compose usando ambos archivos, sin borrar volúmenes, y verificar exposición. Retirar endpoint bootstrap según procedimiento. Registrar evidencias y pendientes; no migrar datos reales.

Esquema PG vigente candidato v9: SQL 17 migra el índice con identidad global y particiones UTC y crea rol worker; 18/19 verifican contratos, 20 amplía horizonte offline. El worker SQLite anterior sigue rechazando PG; el módulo nuevo app.pg_siem_worker admite exclusivamente login dedicado en loopback. No ejecutar fixture de aceptación sobre base usada. Leer [runbook 16](16-siem-v1.8-escala.md). Motor y contratos nativos todavía no ejecutados. Gate HOLD.

Para la orquestación automatizada de una VM descartable y un clúster nuevo véase [runbook 17](17-siem-v1.9-staging.md). No mezclar ambos métodos en el mismo fixture.
