# Runbook 10 · LAB32 v1.2 — autenticación multifactor TOTP, recuperación y política

> Documento de versión histórica v1.2. Desde v1.3 la migración asciende a esquema 4; usar [runbook 11](11-activos-agentes-v1.3.md) para el procedimiento actual.

## 1. Propósito y alcance

Este laboratorio permite entender y probar un segundo factor de posesión en un SaaS multitenant. Se mantiene SQLite y el servidor FastAPI de aula. TOTP se verifica mediante HOTP de la biblioteca cryptography ya instalada (sin implementar manualmente la operación criptográfica ni contratar un servicio externo). Todo usuario y credencial es sintético. No usar cuentas del trabajo, teléfono corporativo, sistemas efectivos ni secretos reales. No desplegar en Internet. La aplicación **no es un proveedor de identidad de producción** ni se afirma certificación, resistencia al phishing o cumplimiento de un nivel NIST.

Objetivos:
- Distinguir contraseña, prueba de posesión, código temporal, código de recuperación y token de sesión.
- Activar un factor únicamente tras comprobar contraseña actual y posesión de la nueva clave.
- Probar vigencia, anti-replay, carreras de concurrencia, rate limiting y revocación.
- Sustituir un factor sin perder el anterior hasta confirmar; invalidar códigos previos en forma atómica.
- Estudiar el riesgo de restaurar una copia anterior de identidades y cómo se conserva la cuarentena.
- Integrar un control de MFA a las operaciones administrativas de usuarios de un tenant.

## 2. Actualización segura (v1 o v2 → esquema v3)

Si ya existe .lab32 de una versión anterior, detén Uvicorn y Compose. Confirma que es exclusivamente la base sintética propia de este curso. No ejecutar init de nuevo. Con entorno local activo, genera respaldo cifrado y ledger con nombres nuevos:

~~~bash
python -m app.cli audit
python -m app.cli backup antes-v3.enc
python -m app.cli ledger antes-v3-ledger.json
python -m app.cli restore antes-v3.enc antes-v3-ledger.json candidato-antes-v3.db
~~~

El candidato debe quedar RESTORE_PENDING, no se promociona automáticamente. Ver [runbook 04](04-backup-restore.md) y [runbook 09](09-ampliacion-v1.1.md) para custodia de claves, evidencia y recuperación. La copia debe poder recuperarse antes de modificar la instancia de aula. Luego:

~~~bash
python -m app.cli migrate
python -m app.cli migrate
python -m app.cli audit
~~~

La primera migración devuelve {"version":3,"changed":true} desde v1 o v2; la segunda devuelve {"version":3,"changed":false}. Instalaciones nuevas inicializan v3. El gate de arranque exige versiones [1,2,3]; no crea tablas sobre una base preexistente automáticamente. Reconoce el conjunto base v1 o v2, conserva los documentos y sesiones previas (si la cuenta aún no configuró MFA), crea las tablas de factores/pendientes/recuperación y registra el ledger en la misma transacción. Estado de cuarentena no se modifica. Las migraciones no degradan a una versión anterior.

## 3. Fundamento técnico: qué valida TOTP

Una contraseña es conocimiento. El segundo factor representa posesión de un autenticador con una clave aleatoria distinta para cada cuenta. TOTP no transmite la clave en cada login: produce un código a partir de ella y un contador temporal.

RFC 6238 define T = floor((t - T0) / X), con T0=0, X=30 segundos en este laboratorio. HOTP aplica HMAC al contador de 8 bytes y truncamiento dinámico. Los seis dígitos resultan de la reducción decimal del valor. La implementación usa HOTP de cryptography con SHA-1 para interoperabilidad con aplicaciones TOTP; el uso de HMAC-SHA-1 en este protocolo no equivale a usar SHA-1 para firmar documentos. Los tests incluyen los 18 vectores publicados por RFC 6238 (SHA-1, SHA-256 y SHA-512, ocho dígitos) y ejemplos de ventana y replay. El perfil real LAB32 usa seis dígitos y SHA-1. El contador last_step en servidor evita aceptar otra vez un intervalo ya consumido; se tolera un paso anterior/siguiente (máx. tres candidatos) por diferencia pequeña de reloj. Si se acepta un contador futuro, los anteriores no se pueden utilizar. El reloj muy desfasado o que retrocede puede causar rechazo: comprobar sincronización en VM; no ampliar ventana indiscriminadamente.

La Base32 es sólo codificación, no cifrado. La clave de 160 bits se genera con el CSPRNG de Python. Se cifra con AES-GCM usando una clave derivada mediante HMAC con etiqueta de dominio MFA distinta del cifrado documental; se almacena kid, nonce de 96 bits, ciphertext con tag y AAD con protocolo, tenant, usuario y UUID de enrolamiento. El verificador debe poder recuperar el secreto para comprobar OTP; no basta almacenar un hash. Copiar ciphertext a otra cuenta cambia el AAD y falla autenticación. Las claves maestras siguen siendo un activo crítico; un administrador con acceso simultáneo a DB y llaves podría recuperar factores. Se requiere KMS y política de rotación en producción.

Las contraseñas conservan el verificador scrypt. Los códigos de recuperación son 128 bits aleatorios (32 caracteres hexadecimales minúsculos): no son códigos de seis dígitos y no se calcula su valor desde el tiempo. Se almacena un HMAC de propósito, tenant, usuario y código, no el valor visible. Cada código se consume mediante DELETE condicionado a tenant/uid/digest y rowcount=1; el mismo HMAC en dos solicitudes concurrentes no da dos sesiones. Una renovación genera ocho códigos nuevos y elimina los anteriores en la misma transacción. Si el usuario pierde la respuesta tras commit, no existe forma de recuperar los valores entregados; sólo puede renovar con el factor activo y una contraseña válida.

## 4. Recorrido en navegador (requiere CA local)

Arrancar la aplicación como en runbooks 01 y 08. Abrir https://127.0.0.1:9443/ con confianza controlada en CA de aula. Usar una cuenta ficticia de lab-a, por ejemplo lab-a-reader en un perfil dedicado. En la pantalla inicial el campo segundo factor es opcional si la cuenta no ha configurado TOTP. En una cuenta enrolada se exige contraseña y segundo factor para emitir la cookie o token Bearer.

### Alta inicial

1. Entra a Seguridad de acceso. Verás el estado de MFA y cantidad de códigos restantes.
2. Introduce contraseña de fixture. El servidor genera configuración pendiente ligada a tu sesión (identificador UUID, hash opaco de la sesión y ventana de cinco minutos). Un error de contraseña no entrega la clave.
3. Registra la Base32 manualmente en una aplicación autenticadora local de aula (TOTP SHA-1, 6 dígitos, 30 s). No uses una web generadora externa ni envíes esa clave a un tercero. No se integra QR remoto. El secreto se entrega una sola vez; si cancelas la pantalla no se activa nada; una nueva configuración previa a confirmación reemplaza la pendiente.
4. Introduce el código del nuevo autenticador. Confirmar verifica sesión vinculada, UUID, expiración y código. Se registra last_step, se activa y se entregan ocho códigos de recuperación. Todas las sesiones de esta identidad se revocan, incluida la actual; se elimina su cookie en la respuesta. No se conserva una sesión autenticada sólo con contraseña.
5. Guarda los códigos ficticios en un lugar local privado. No se imprimen ni se guardan en Web Storage. No hagas captura de claves o códigos. Vuelve a iniciar sesión cuando cambie el código TOTP: el usado en confirmación ya se consumió.

### Ensayos negativos

- Introduce contraseña errónea con código correcto: invalid_credentials; no consumir código.
- Introduce contraseña correcta sin segundo factor estando habilitado: mfa_required, sin token.
- Reutiliza el código ya utilizado: invalid_factor. Si dos pestañas intentan usar simultáneamente la misma prueba, sólo una puede obtener sesión.
- Introduce un código de otro usuario o un código con más de tres pasos de reloj: rechazo.
- Intenta confirmar desde otra sesión, o transcurridos cinco minutos: 409. El factor vigente, si lo hay, permanece.
- Realiza ensayos solamente sobre el fixture y respeta el rate limit. No automatizar fuerza bruta. El login ya posee límite por cuenta; la configuración/confirmación/renovación comparte máximo seis operaciones por ventana fija de 60 segundos, contando fallos. Los contadores viven en DB en transacción separada para que un rechazo no los revierta.

### Recuperación y sustitución

Si pierdes el autenticador local pero tienes códigos de recuperación y contraseña de fixture, inicia sesión con uno de los códigos (usar el valor completo de 32 caracteres). El código se elimina de la tabla si se confirma el login. En Seguridad de acceso puedes sustituir el autenticador; debes verificar nuevamente tu contraseña y una prueba del factor anterior, ya sea un TOTP no usado o **otro código de recuperación no usado**. Inicia nueva configuración y confirma. Hasta confirmación sigue vigente el factor anterior y no se invalidan todos sus restantes códigos (el código usado como prueba sí se consume). Si expira o abandonas la configuración, no se desactiva MFA. Confirmar sustituye el factor, elimina todos los códigos anteriores, emite ocho nuevos y revoca todas las sesiones.

Si todavía tienes autenticador y quieres renovar sólo códigos, se exige contraseña y TOTP fresco, no código de recuperación. Los códigos anteriores ya no funcionan y se cierran sesiones. No hay endpoint de deshabilitación MFA ni reset por gestor. Si pierdes dispositivo **y todas las pruebas válidas**, no hay procedimiento automático de recuperación: requiere un proceso independiente de verificación y aprovisionamiento futuro (no ejecutar cambios directos de DB para sortear MFA). Esto también aplica si sólo conservabas un código y lo consumiste en el login; planificar reserva de códigos.

## 5. Política central de MFA gestora

Añadir al archivo .lab32-policy.toml (sección policy) de aula, revisar y reiniciar:

~~~toml
require_manager_mfa_for_identity_admin = true
~~~

La configuración por defecto es false para mantener un ejercicio de incorporación inicial. La política bloquea altas, cambios de rol/estado y revocación de otras identidades si el gestor de ese tenant no enroló MFA. El gestor todavía puede iniciar sesión para configurar segundo factor, consultar pantallas y administrar sesiones propias. Esta política **no exige MFA global a todos los usuarios ni para todas las rutas sensibles** (p. ej., supresión documental); es una puerta acotada de administración de identidad. Las sesiones anteriores se revocan durante la activación; por tanto, una sesión posterior al enrolamiento tuvo que verificar factor. No se permite al gestor visualizar secretos, códigos, configuración MFA ni deshabilitar MFA de otro usuario. El archivo sólo acepta booleano TOML para esta opción.

## 6. Contratos y fronteras de confianza

| Ruta | Entrada | Resultado |
|---|---|---|
| POST /login o /ui/api/login | login, password, factor opcional (6 dígitos o 32 hex) | Token Bearer o cookie opaca si ambas pruebas son válidas; sin emisión parcial |
| GET /ui/api/mfa | cookie + encabezado web | Estado propio y número de códigos restantes, nunca clave o código |
| POST /ui/api/mfa/start | password, factor si estaba activo | Base32 de nueva clave de aula, UUID, caducidad, parámetros |
| POST /ui/api/mfa/confirm | enrollment, code | Activación/sustitución, ocho códigos, revocación y eliminación de cookie |
| POST /ui/api/mfa/rotate | password, TOTP fresco | Ocho nuevos códigos, revocación, eliminando la configuración pendiente |

Las cuatro rutas MFA se sirven sólo por procedencia web; mutaciones requieren cookie de sesión válida + Origin exactamente de la lista cerrada HTTPS loopback, X-Lab32-Request:1, Content-Type JSON y DTO cerrado. No aceptar factor a discreción por query string, estado de UI ni identificador de otro tenant. La ruta Bearer mantiene su contrato para cuentas sin MFA y exige factor al login de cuentas enroladas. No se incorpora OTP en logs, métricas, audit.obj ni URL. CSP, salida de texto, no-store, Cookie Secure/HttpOnly y TLS de aula se conservan. Las pruebas HTTP no son pruebas de navegador.

Flujo transaccional de login:

~~~text
Contraseña válida → lock del usuario (revalidación) → contexto+lock tenant
→ comprobar estado de MFA → consumir TOTP last_step o HMAC recovery
→ crear sesión → registrar auditoría → COMMIT → emitir token/cookie
~~~

Si la transacción falla, no se emite el token y la actualización de consumo se revierte. Los intentos ya se contabilizaron aparte. SQLite serializa escrituras; en PostgreSQL se usan los advisory locks previos y UPDATE condicional de contador/DELETE de digest; falta corroboración contra motor nativo. No es suficiente un contador en memoria del navegador o del proceso para evitar replay multiworker.

## 7. Respaldo y recuperación

Snapshot SQLite cifrado contiene la información persistida, incluyendo ciphertext de MFA, last_step y hashes de códigos de recuperación en caso de existir. Si se restaura un snapshot anterior, podría reintroducirse un código que fue consumido después. La restauración en cuarentena v1.2 revoca sesiones y descarta todas las configuraciones pendientes y códigos de recuperación del candidato (nunca de la instancia activa). Conserva los factores activos sólo para revisión: el snapshot puede contener un factor reemplazado después o no contener una activación posterior. **No promover un backup como estado válido de identidad** sin reconciliar altas, revocaciones y cambios posteriores mediante proceso externo autorizado y exigir nueva verificación. La aplicación bloquea por RESTORE_PENDING. No hay promoción automática ni una réplica resistente a rollback del estado MFA; construir reconciliación fuera del dominio de falla es trabajo futuro. Sin esta advertencia, el backup de identidad se convierte en vía de downgrade de seguridad.

## 8. PostgreSQL/infraestructura candidata

En base de aula nueva, aplicar 00/01/03/05 en orden antes del seed, según runbook 03. 05-v3-mfa.sql crea las tres tablas, roles de privilegios sólo de operaciones requeridas, ledger v3, FORCE RLS en cada tabla. El runtime carece de DELETE sobre el factor activo (no hay disable en web). INSERT/UPDATE/DELETE según tabla están sujetos al tenant seleccionado tras autenticar. Las tablas sólo permiten contexto propio a nivel SQL; la cuenta runtime puede fijar contexto, no constituye defensa frente a SQL arbitrario bajo ese mismo rol. Las tablas de autenticación previas (users/sessions) conservan limitaciones documentadas en runbook 09. No usar PostgreSQL de Odoo ni credenciales efectivas. El motor y Docker faltan en entorno editorial, no hay evidencia nativa.

~~~bash
psql -h 127.0.0.1 -p 55432 -U lab32_runtime -d lab32 -f infra/postgres/06-v3-mfa-contract.sql
python -m tests.staging.pg_contract --fresh-lab
~~~

La prueba SQL verifica RLS sin contexto, lectura, escritura y eliminación cruzada y revierte. El contrato Python de staging incorpora alta MFA y consumo de recuperación sobre FastAPI + PG real; modifica sólo el fixture nuevo, mantener temporal separado para cada ensayo. No imprimir DSN ni códigos.

## 9. Validación reproducible y límites

~~~bash
python -m unittest discover -s tests -v
python -m unittest discover -s tests -p test_mfa.py -v
node --check app/web_static/app.js
node --check tests/browser/smoke_mfa.cjs
~~~

Además de pruebas ASGI, existe prueba MFA sobre HTTP/TLS real con CA y hostname, no navegador. El script Playwright tests/browser/smoke_mfa.cjs prueba el flujo visual con Chromium y pin de hoja efímera, usa las variables del runbook 08, no captura secretos; requiere fixture nuevo:

~~~bash
node tests/browser/smoke_mfa.cjs
~~~

El entorno editorial no tiene ejecutable Chromium, Docker ni PostgreSQL; la prueba visual y los SQL nativos siguen pendientes. No afirmar verificación de esas rutas ni que MFA sea resistente a phishing (TOTP puede ser solicitado por un sitio impostor). Próxima fase: proveedor IdP/OIDC con validación de emisor, audiencia, nonce, state, PKCE y firma de tokens; WebAuthn/passkeys para resistencia a phishing, recuperación supervisada y pruebas nativas, sin añadir una implementación no comprobada como sustituto. No se ejecutó Keycloak, Redis, Next.js ni Alembic; no se presentan configuraciones ficticias como integraciones operativas.

Referencias primarias:
- [RFC 6238, TOTP](https://www.rfc-editor.org/rfc/rfc6238.html), 2011, Apéndice B y uso único de OTP.
- [RFC 4226, HOTP](https://www.rfc-editor.org/rfc/rfc4226.html), 2005.
- [Cryptography: Two-factor authentication](https://cryptography.io/en/stable/hazmat/primitives/twofactor/).
- [OWASP MFA Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html).
- [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), directrices de autenticación y gestión de autenticadores (consulta de alcance, no certificación).
