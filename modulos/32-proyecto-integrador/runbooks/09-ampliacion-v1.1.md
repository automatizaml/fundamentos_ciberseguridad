# Runbook 09 · LAB32 v1.1 — identidad, configuración, migraciones y aceptación

> Nota v1.2: esta guía conserva la explicación de v1.1; el CLI actual migra hasta v3 (no sólo v2). Para actualizar hoy, utiliza también [runbook 10](10-identidad-mfa-v1.2.md). La recuperación y TOTP se amplían en esa entrega.

## 1. Qué cambia y qué NO cambia

Esta ampliación mantiene los contratos originales Bearer, las cookies de navegador, el cifrado, el modelo de documentos, el aislamiento lógico, el backup SQLite y la auditoría del módulo 32. No depende de un IdP externo ni cambia el proyecto por una nueva aplicación. La interfaz añade administración de cuentas ficticias y sesiones, con configuración central de solo lectura en la UI.

| Componente | Evidencia local | Pendiente de aceptación externa |
|---|---|---|
| Gestión de identidades | Alta lector/editor, revisión CAS, cambio de rol/estado, revocación, límites, auditoría | Alta y recuperación de identidades reales, MFA, WebAuthn, IdP, aprovisionamiento |
| Sesiones | Revocación de todas las sesiones de un usuario no gestor por su gestor; revocación de otras sesiones propias sin destruir la actual | Identificación por dispositivo, reevaluación continua/riesgo, expiración deslizante, revocación distribuida |
| Persistencia | SQLite v1 a v2 transaccional, datos previos conservados, fallo simulado y rollback, gate de arranque | PostgreSQL real, RLS SQL, pool, HA/PITR |
| Configuración | TOML opcional, tipos/rangos estrictos, consumo en autenticación y UI, desconocidos rechazados | Distribución segura, control de cambios, gestores de secretos |
| Frontend | Assets, contratos web y HTTPS real, sintaxis JS | Ejecución y revisión visual Playwright/Chromium, Firefox, Safari, accesibilidad |
| Docker | YAML base y overrides revisados estáticamente | Build y configuración efectiva, UID/GID, Nginx, secret mounts, healthcheck y contenedores |

El frontend conserva JavaScript modular sin dependencias. El mecanismo de migración es Python/SQL explícito, no Alembic; ORM, framework Node, Redis y Keycloak quedan para fases posteriores, pues aquí no se dispone de esas dependencias ni de PostgreSQL/Docker/Chromium ejecutables. No introducir un stack sin poder verificarlo.

## 2. Actualizar una instancia SQLite existente

**Sólo laboratorio sintético.** Detén Uvicorn/Compose y asegúrate de que ninguna instancia usa la base. No migres en caliente. Comprueba propietario/rutas de trabajo y que el directorio sea .lab32 de este curso. No usar el directorio real de Firmatraza, Deepquery, Odoo ni Softland.

Desde la carpeta del módulo, con el entorno Python del runbook 01:

~~~bash
python -m app.cli audit
python -m app.cli backup antes-v2.enc
python -m app.cli ledger antes-v2-ledger.json
~~~

Conservar archivo de backup sellado, ledger autenticado, claves originales y evidencia de auditoría en almacenamiento de aula privado separado. Verifica capacidad de restauración a un candidato nuevo; nunca al archivo activo:

~~~bash
python -m app.cli restore antes-v2.enc antes-v2-ledger.json candidato-v1.db
~~~

Esperado: RESTORE_PENDING; sesiones revocadas. El candidato no se promociona automáticamente. Verifica el procedimiento de [restore](04-backup-restore.md) según el runbook de continuidad (consultar el índice del módulo). Ante fallo no copiar ciegamente la DB; conserva evidencia y detén operación. Con el respaldo verificado:

~~~bash
python -m app.cli migrate
python -m app.cli migrate
python -m app.cli audit
~~~

En la entrega histórica v1.1 devolvía v2; con el código actual, la primera ejecución desde v1/v2 devuelve {"version":3,"changed":true} y la segunda {"version":3,"changed":false}. Las nuevas instancias tienen v3. No se reinicializa la DB existente. La migración no toca documentos, claves, contraseñas ni sesiones y no promueve un candidato en cuarentena. La auditoría de v1 se conserva. La restauración de un archivo viejo exige migración y las demás comprobaciones de cuarentena antes de cualquier promoción manual.

Qué sucede internamente: en SQLite, BEGIN IMMEDIATE obtiene permiso de escritura antes de inspeccionar el esquema. Se reconoce el conjunto de tablas base y las columnas de users, se comprueban claves foráneas, se añade revision (valor 1 a cuentas previas), se crean índices acotados y ledger schema_migrations con versiones 1 y 2. Si un DDL falla, la transacción se revierte y no se registra una falsa migración. El arranque de API comprueba el ledger y la columna; no ejecuta DDL silencioso. Una versión futura no reconocida se rechaza. Esta comprobación no constituye validación exhaustiva de cada índice ni garantía contra un administrador hostil.

## 3. Política central declarativa

Opcionalmente crea el archivo privado de configuración de aula desde el ejemplo; si ya existe, no sobrescribirlo sin revisar:

~~~bash
test ! -e .lab32-policy.toml && cp infra/policy.example.toml .lab32-policy.toml
export LAB32_CONFIG_FILE="$PWD/.lab32-policy.toml"
~~~

~~~toml
[policy]
session_seconds = 900
session_limit = 5
login_attempts = 8
tenant_user_limit = 20
~~~

Rangos admitidos: 300–1800 segundos por nueva sesión, 1–5 sesiones, 3–12 intentos por ventana fija de un minuto, 3–60 cuentas (incluye gestores) por tenant. No credenciales ni llaves en ese archivo. TOML <=4096 bytes, sección y nombres cerrados, enteros exactos (no booleanos). Configuración inválida impide arrancar. Lee el proceso al iniciarse, requiere reinicio controlado; los cambios no acortan retroactivamente sesiones existentes ni eliminan cuentas previas. Para ello utiliza revocaciones explícitas. El límite de login está en DB, pero no constituye mitigación integral contra DDoS. Identidades desconocidas comparten un bucket y cuentas registradas tienen bucket propio acotado. No conectar servicios públicos.

Con Compose (candidato), añadir también el override:

~~~bash
docker compose -f compose.yaml -f compose.policy.yaml config --quiet
docker compose -f compose.yaml -f compose.policy.yaml up -d --build api edge
~~~

En la variante PostgreSQL añadir ambos overrides en igual orden. Archivo de política RO; no se monta el archivo de credenciales. Mantén siempre mismo conjunto de compose al detener. No se ejecutó daemon en la validación editorial.

## 4. Practicar identidades desde el navegador

Inicia según el runbook 08 (HTTPS con CA de aula). Inicia sesión con lab-a-manager y entra a **Usuarios y tenant**.

1. Crea lector con alias "analista". El servidor deriva lab-a-user-analista; no acepta tenant en JSON. Genera 24 bytes aleatorios codificados como contraseña inicial, guarda sólo su verificador scrypt y entrega una vez el secreto sintético por HTTPS (no se asigna contraseña real ni se envía por correo). La respuesta es no-store. Conserva de manera privada si quieres probar acceso; oculta la credencial al terminar; el token y la contraseña no se almacenan en Web Storage.
2. Desde un perfil distinto, inicia con el usuario creado. Intenta crear un documento: 403. Visualización de cuentas acotada a su propia identidad. Probar con el otro tenant no revela objetos del primero (404).
3. Desde el gestor cambia el rol a Editor. La solicitud contiene expected_revision. La modificación bloquea identidad y tenant, incrementa revisión y revoca todas las sesiones activas del destino dentro de la transacción. Un cliente con vista obsoleta recibe 409; vuelve a cargar antes de decidir.
4. Comprueba que el usuario queda desconectado. Inicia de nuevo, crea un documento de operaciones y verifica auditoría.
5. Deshabilita la cuenta; no permite login. Habilitar no resucita sesiones. La revisión no cambia si se envía exactamente el mismo estado/rol (no-op).
6. Revoca sesiones de otro lector/editor; sólo en mismo tenant. El gestor no puede crear otro gestor, cambiarlo, degradarlo, deshabilitarlo ni revocarle sesiones desde esta operación. Las cuentas gestoras se aprovisionan por operador fuera del panel.
7. Con una misma cuenta en dos perfiles, ve a Seguridad de mi sesión y ejecuta Cerrar otras sesiones: permanece la actual, la segunda obtiene 401. No se revelan tokens ni hashes. El contador muestra sesiones activas no expiradas, no todos los registros históricos.

### Contratos de la API web

Todos exigen cookie HttpOnly y X-Lab32-Request. Las mutaciones exigen además Origin exacto de la lista HTTPS local. Sin CORS y con controles de rol servidor. Los endpoints técnicos Bearer permanecen sin cambios.

| Método + ruta (prefijo /ui/api) | Alcance | Entrada/salida |
|---|---|---|
| GET /users | Gestor: tenant; otros: propia cuenta | id/login/role/enabled/revision/active_sessions |
| POST /users | Gestor | alias, role (reader/editor); devuelve credencial sintética inicial una vez |
| PUT /users/{uid} | Gestor, destino lector/editor propio del tenant | expected_revision, role, enabled; devuelve revisión y sesiones revocadas |
| POST /users/{uid}/revoke | Gestor, destino lector/editor propio del tenant | devuelve número de sesiones revocadas |
| GET /settings | Cualquier sesión válida | parámetros no secretos, expiración propia y conteo |
| POST /sessions/revoke-others | Cualquier sesión válida | conserva sesión actual, revoca otras |

El usuario no puede definir el UUID, tenant, revisión inicial, verificador ni estado inicial de su alta. Límite de usuarios incluye las deshabilitadas para controlar cardinalidad; no borrar identidades (preservación de referencias). No hay recuperación/reset de contraseñas ni cambio individual de contraseña en esta versión. La cuenta gestor no es administrador de la plataforma. El alta de una identidad es una capacidad privilegiada y debe ser revisada: un gestor puede administrar acceso de su organización, no de las demás. Las pruebas de rol se hacen junto al control servidor, no sólo en el botón.

## 5. PostgreSQL v2 y candado de privilegios (candidato)

En base nueva sigue el runbook 03, incluyendo 03-v2-identities.sql. En instancia v1 sintética existente: detener runtime, respaldo y restauración PG nativa comprobados, aplicar una sola vez con rol propietario autorizado. No usar CLI SQLite para PG.

El script agrega revisión/índices/ledger bajo transacción. La cuenta runtime recibe INSERT limitado a las columnas necesarias y UPDATE sólo de role, enabled y revision; no UPDATE de login, contraseña, tenant o id, ni DELETE. RLS separa las operaciones en users: SELECT global necesario para resolver login antes de conocer tenant, INSERT/UPDATE sólo para el contexto local y roles no gestores. El bootstrap sólo INSERT con policy propia. **La lectura de users y sessions sigue siendo privilegiada en SQL.** RLS no constituye aislamiento ante SQL arbitrario usando la cuenta runtime, capaz de fijar la variable de contexto. La API valida token, identidad y tenant. No dar DSN runtime a usuarios. Este diseño candidato no es todavía un modelo de identidad productivo; un futuro IdP/funciones de autenticación y privilegios más estrechos deben revisarse.

La gestión de otra identidad necesita dos advisory locks (actor y destino) antes del lock de tenant, en orden lexicográfico de IDs para evitar inversión. Se revalida la sesión, rol y estado después del bloqueo. El login y las operaciones del propio actor comparten el lock de usuario; si ganan antes del cambio, la modificación revoca la sesión recién creada; si ganan después, ven el estado actualizado. Las lecturas ya iniciadas en paralelo pueden completar usando la autorización observada al comienzo; la revocación no retira una respuesta ya enviada. SQLite implementa serialización de escritura mediante BEGIN IMMEDIATE. Estas son invariantes que las pruebas de PostgreSQL nativas deben confirmar, no una prueba de ausencia de deadlocks en todos los escenarios.

En la VM propia con PostgreSQL 17, ejecutar (password en prompt):

~~~bash
psql -h 127.0.0.1 -p 55432 -U lab32_runtime -d lab32 -f infra/postgres/02-rls-contract.sql
psql -h 127.0.0.1 -p 55432 -U lab32_runtime -d lab32 -f infra/postgres/04-v2-contract.sql
python -m tests.staging.pg_contract --fresh-lab
~~~

Los SQL revierten sus fixtures. El script Python **crea registros sintéticos y modifica una cuenta de prueba** en DB nueva; no borra información, no repetir contra una DB anterior. Usa DSN privado de origen fijo 127.0.0.1:55432 otorgado a runtime, verifica nombre DB/rol y los seis usuarios y dos tenants originales, luego ejecuta FastAPI en ASGI con PG real. Comprueba altas, ACL, RLS de documentos, CAS, revocación y continuidad del contexto. No utiliza red externa, secretos reales ni privilegios administrador. No instalar ni ejecutar en cluster empresarial.

## 6. Pruebas y aceptación de contenedores

~~~bash
python -m unittest discover -s tests -v
node --check app/web_static/app.js
node --check tests/browser/smoke.cjs
~~~

Prueba de aceptación web en laboratorio NUEVO (crea un usuario y documento, revoca sesiones; no usar después del recorrido manual):

~~~bash
python -m app.web_check --fresh-lab
# si se inició mediante Nginx/Compose
python -m app.web_check --fresh-lab --edge
~~~

El programa exige el origen HTTPS fijo 9443 o 8443 en loopback, usa CA y hostname verificados, no proxy ambiental y credenciales generadas por init. Verifica assets, CSP, cookies, estado, métricas privadas en edge, identidades, ACL documental, CAS, revocación y auditoría. No ejecuta JS. La prueba HTTP real equivalente se ejecuta en tests/test_web_loopback.py sobre puerto efímero. La variante con Nginx sigue pendiente. Los tests se detienen en primer control fallido y no imprimen passwords, DSN o tokens.

Prueba Playwright del runbook 08 ampliada con alta y edición de usuario y revisión visual móvil. El ambiente no tiene el binario Chromium, ni Firefox/WebKit comprobados; no atribuir a una prueba HTTP el resultado de un navegador. Para ejecutar cada ensayo (PG, web, browser) parte de un fixture nuevo e independiente. Nunca eliminar volúmenes de otras aplicaciones.

## 7. Referencias y siguientes etapas

- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/): verificación técnica de controles.
- [OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html): sesión, expiración, privilegios y revocación.
- [PostgreSQL 17: CREATE POLICY](https://www.postgresql.org/docs/17/sql-createpolicy.html): políticas por operación y USING/WITH CHECK.
- [SQLite: ALTER TABLE](https://www.sqlite.org/lang_altertable.html): evolución de esquemas.

Siguiente gate: comprobar motor PG real, RLS y roles, build Docker, TLS edge, prueba visual, accesibilidad y seguridad de frontend. Luego IdP/MFA y recuperación independiente; no implementar autenticación fuerte ad hoc. El SOC, telemetría y agentes de servidores constituyen fases posteriores. No integrar sistemas productivos hasta completar pruebas independientes y revisión de riesgos.
