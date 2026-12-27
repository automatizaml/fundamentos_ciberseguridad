# Runbook 11 · LAB32 v1.3 — inventario de activos y agentes de supervisión Python

**Alcance:** laboratorio local de seguridad defensiva, exclusivamente con datos sintéticos o una VM Linux aislada propia y autorizada. No ejecutar contra hosts productivos, redes de terceros ni datos de clientes. El modo por defecto es sintético y no inspecciona el host. Gate de producción: HOLD.

> Documento histórico v1.3. La migración vigente asciende a esquema 7: ver [runbook 14](14-siem-v1.6-recoleccion.md). El panel de inventario conserva las reglas fijas de esta versión.

## 1. Qué problema resuelve

Conocer las máquinas que sustentan una aplicación es distinto de conocer la aplicación. El panel de documentos prueba autorización y cifrado; el panel de agentes responde qué activos se han inscrito, cuándo reportaron y qué condiciones básicas observaron. Una ausencia de reporte es una observación, no un diagnóstico: puede resultar de pérdida de red, proceso detenido, CA vencida, credencial revocada o fallo del receptor. Un reporte correcto no demuestra que el servidor esté libre de intrusiones.

En una aplicación como Firmatraza se distinguirían, por ejemplo, el proxy, el backend, PostgreSQL y el almacenamiento; en Deepquery, el motor de consulta, los procesos de ingesta y el almacenamiento. En esta práctica sólo se usan etiquetas ficticias como vm-laboratorio-01; no se copian configuraciones ni datos de esas aplicaciones.

El sistema adopta **push**: el emisor toma una muestra y contacta con un receptor conocido. No se implementa un canal inverso de comandos, escaneo, terminal remota, instalación automática, modificación de configuración ni acceso a archivos arbitrarios del host.

~~~mermaid
flowchart LR
  U["Gestor · cookie + CSRF"] --> I["Inventario por tenant"]
  I --> K["Credencial de un activo"]
  A["Agente Python · emisor"] -->|"HTTPS + credencial Agent"| R["Receptor"]
  R --> T["Validación y transacción"]
  T --> H["48 muestras por activo"]
  H --> P["Reglas y panel"]
~~~

El servidor determina el tenant a partir de la credencial. Un agente no proporciona tenant, asset ID, rol, nombre de máquina, IP, rutas, texto libre o campos de ejecución. Consecuencia: no puede seleccionar otro activo cambiando el cuerpo. El panel usa un ámbito de sesión diferente.

## 2. Instalación y migración

Para una instalación nueva, seguir [runbook 01](01-local.md); se inicializa esquema 4. Linux/macOS, Python 3.12. El emisor requiere HTTPX y las dependencias de aplicación listadas en requirements-test.txt (consultar versiones y avisos antes de instalar). Windows no está soportado por el agente POSIX de esta entrega.

Si ya tienes LAB32 v1.2: detener procesos de aplicación, comprobar que la base es sólo de aula, generar respaldo con nombre nuevo en directorio privado y verificar recuperación antes de la migración.

~~~bash
python -m app.cli audit
python -m app.cli backup antes-v4.enc
python -m app.cli ledger antes-v4-ledger.json
python -m app.cli restore antes-v4.enc antes-v4-ledger.json candidato-antes-v4.db
python -m app.cli migrate
python -m app.cli migrate
python -m app.cli audit
~~~

El candidato debe quedar RESTORE_PENDING; nunca iniciarlo como instancia activa. Ejecutar migración sólo sobre la base sintética seleccionada. Desde v1/v2/v3 el resultado esperado es version=4, changed=true; repetir devuelve changed=false. Se crean las tres tablas nuevas en una transacción con el ledger. No se reinicializa ni se hace downgrade automático. Ver [runbook 04](04-backup-restore.md) para recuperación y custodia de claves.

## 3. Enrolar y revocar

1. Arrancar con Uvicorn HTTPS exclusivamente local según runbook 01.
2. Entrar a https://127.0.0.1:9443/ usando lab-a-manager y credenciales ficticias.
3. Abrir **Activos y agentes**. Registrar etiqueta vm-laboratorio-01. Se mostrará una credencial aleatoria por única vez.
4. Crear el directorio privado; desde Bash, pegar la credencial cuando se solicite sin eco. No usar la credencial como argumento de comando ni imprimirla.

~~~bash
umask 077
mkdir -m 700 .lab32-agent
read -rs -p 'Credencial del agente de aula: ' LAB32_AGENT_TOKEN
printf '\n'
printf '%s\n' "$LAB32_AGENT_TOKEN" > .lab32-agent/token
unset LAB32_AGENT_TOKEN
chmod 600 .lab32-agent/token
~~~

Si el directorio ya existe, no sobrescribir una credencial a menos que se esté rotando el agente correcto. Usar un directorio privado independiente por activo. Para realizar la rotación, pulsar Rotar credencial y guardar la nueva credencial de la misma manera. La antigua deja de autenticar inmediatamente; se reinicia la secuencia para la nueva generación, pero el historial permanece acotado. Deshabilitar revoca y pausa el activo; para volver a habilitar, emitir otra credencial.

La política opcional require_manager_mfa_for_identity_admin extiende la exigencia de MFA a las operaciones de alta, rotación y baja de activos. Por defecto está desactivada en aula para poder practicar el flujo inicial. La cuota predeterminada es de 20 activos por tenant, incluidos deshabilitados, configurable entre 1 y 40. No hay borrado silencioso de inventario.

## 4. Enviar telemetría

Usar la CA pública generada por el laboratorio, no una CA descargada sin validar. El comando realiza un envío, termina y sólo imprime un ACK o un error clasificado. No deja un daemon ejecutándose.

~~~bash
python -m app.agent_client \
  --token-file .lab32-agent/token \
  --state .lab32-agent/state.json \
  --ca .lab32-tls/ca.pem
~~~

Esperar al menos 30 segundos antes de enviar otra muestra. Actualizar el panel y abrir el detalle. La tercera muestra sintética informará 88% de disco y activará una alerta de advertencia; es un caso de enseñanza, no una lectura del equipo. Un estado reportando cambia a sin reporte reciente al exceder 180 segundos sin muestras nuevas.

Si se prueba el proxy local del Compose (staging pendiente), añadir --edge; selecciona exclusivamente https://127.0.0.1:8443. El cliente no sigue redirecciones ni hereda el proxy del entorno. No existe parámetro de URL arbitraria. Una ejecución remota contra otro host exigiría diseñar y probar otro transporte; no publicar el receptor en Internet ni desactivar verificación TLS.

### Colector Linux opcional

Para una VM Linux propia, descartable, aislada, no root, con datos ficticios y receptor LAB32 loopback en la misma VM, se puede elegir el modo local_vm explícitamente:

~~~bash
python -m app.agent_client --mode local_vm --authorized-isolated-linux-vm \
  --token-file .lab32-agent/token --state .lab32-agent/state.json \
  --ca .lab32-tls/ca.pem
~~~

No eleva privilegios. Las llamadas a systemctl se limitan a is-active de cuatro unidades conocidas, sin shell y con timeout de dos segundos. No ejecuta comandos recibidos del servidor. El certificado opcional debe ser el certificado público X.509 del propio laboratorio (no la clave privada); sólo se extraen días de vigencia, nunca el PEM.

| Medición | Método y significado | Limitación |
|---|---|---|
| Uptime | /proc/uptime, segundos | Reinicio cambia la medida; no identifica al host |
| CPU | os.cpu_count() | No representa capacidad asignada por cgroup en todos los entornos |
| Carga por CPU | os.getloadavg()[0] / CPUs × 100 | No es porcentaje de utilización, puede superar 100 |
| Memoria | 100 × (1 - MemAvailable/MemTotal) | No mide por proceso ni límites de un contenedor |
| Disco | statvfs de raíz, usado / (usado + disponible no-root) | No representa otros volúmenes, IOPS ni todos los inodos |
| SSH | PasswordAuthentication en configuración estática si inequívoca | Include, Match, falta de lectura o ambigüedad → desconocido; no prueba configuración efectiva |
| Nginx, SSH, PostgreSQL, Docker | is-active de unidades fijas | Activo no implica correcto, puerto abierto o salud real; nombre de unidad puede variar |
| Certificado | Expiración de un certificado público local | No prueba coincidencia del dominio, cadena ni certificado desplegado |

Los errores de lectura o valores fuera de cotas se expresan como null/desconocido, no como cero. No se leen logs, usuarios, procesos, IP, secretos, historial, archivos de aplicaciones ni tablas de una base. Los parsers se probaron con fixtures; la recolección real no se ejecutó sobre el entorno editorial.

## 5. Contrato de API

El navegador usa GET/POST /ui/api/assets y GET /ui/api/assets/{id}, más POST /rotate y /disable bajo el mismo activo. Cookie HttpOnly, cabecera de solicitud y Origin autorizado en mutaciones; revisión esperada protege frente a edición sobre estado obsoleto. Sólo gestor. El agente usa POST /agent/v1/heartbeat con Authorization: Agent seguido de la credencial. Cookies y Origin se rechazan en esta ruta; no se aceptan tokens Bearer.

El cuerpo es un esquema JSON cerrado, versión 1. Todos los campos se requieren, incluidos los desconocidos explícitos. Ejemplo de muestra ficticia, cuyo timestamp debe generarse al ejecutar el cliente:

~~~json
{
  "schema_version": 1,
  "sequence": 1,
  "observed_at": 1800000000,
  "mode": "synthetic",
  "uptime_seconds": 3600,
  "cpu_count": 2,
  "load_per_cpu_pct": 35,
  "memory_used_pct": 61,
  "disk_used_pct": 42,
  "ssh_password_auth": "disabled",
  "cert_days_remaining": 45,
  "services": {
    "ssh": "active",
    "nginx": "active",
    "postgres": "active",
    "docker": "unknown"
  }
}
~~~

La respuesta 200 contiene sólo sequence, duplicate y received (reloj receptor). El cuerpo se acota a 4096 bytes, los enteros se validan estrictamente y no se admiten campos adicionales. Cada instalación tiene su secreto de 256 bits, con prefijo de dominio. Se guarda un HMAC del valor, no el token original. La llave del HMAC forma parte del keyring protegido: si comprometen la instancia o sus llaves, investigar y rotar credenciales después de recuperar confianza.

### Secuencia e idempotencia

El receptor serializa mutaciones por tenant, valida de nuevo la credencial dentro de la transacción y exige sequence = última + 1. Un duplicado exacto de la última secuencia recibe el ACK original sin actualizar fecha ni insertar otra fila. Si el contenido cambió o el número saltó, devuelve 409. El timestamp observado debe diferir como máximo 300 segundos respecto del receptor para una nueva muestra. Se limita a una nueva muestra cada 30 segundos por activo usando tiempo del receptor. La regla de duplicado precede a la comprobación del reloj porque el ACK anterior puede haberse perdido.

El emisor persiste una muestra pendiente antes de enviarla. Si el servidor confirmó pero se perdió la respuesta, al volver a ejecutar transmite exactamente el mismo contenido, no una nueva medición. El estado utiliza un fingerprint del token y contador, no el secreto; archivo privado y escritura atómica con fsync y lock local. Si se corrompe, el agente se detiene. Un cambio explícito de token reinicia el contador; no se saltan secuencias automáticamente.

| Respuesta | Interpretación / acción |
|---|---|
| 200 | ACK nuevo o duplicado; avanzar estado local |
| 401 | Revisar token, revocación, modo de autenticación; no reenviar indefinidamente |
| 409 | Secuencia incompatible; conservar estado; comprobar instancias duplicadas |
| 413/422 | Error de contrato/tamaño o reloj; comprobar versión y sincronización |
| 429 | Esperar; reintentar sin regenerar muestra |
| 503 | Receptor en cuarentena; investigar, no promocionar automáticamente |
| Error TLS/timeout | Revisar CA, hora y disponibilidad; conservar pendiente, no desactivar TLS |

Una pendiente no aceptada que exceda 300 segundos puede quedar bloqueada por reloj. El procedimiento de recuperación exige revisar el receptor, preservar evidencia y, si corresponde, rotar con un gestor autorizado: no borrar el estado para forzar saltos. El emisor no realiza reintentos en bucle infinito.

## 6. Detección, severidad y capacidad

| Regla | Umbral del laboratorio |
|---|---|
| Disco | Advertencia >= 85%; crítica >= 95% |
| Memoria | Advertencia >= 85% |
| Carga normalizada | Advertencia >= 150% |
| Certificado | Advertencia <= 14 días; crítica <= 0 |
| SSH por contraseña | Advertencia cuando configuración estática inequívocamente lo habilita |
| Métricas básicas ausentes | Información; no convertir en cero |
| Sin contacto | Stale después de 180 s sin nueva muestra |

El estado prioriza deshabilitado, pendiente, obsoleto, crítico, revisar y reportando. Una muestra crítica antigua debe verse como obsoleta, conservando sus hallazgos. No es todavía un incidente correlacionado: no hay deduplicación temporal de incidentes, tickets ni notificaciones, ni evaluación de CVE.

Con 20 activos y 48 muestras por activo, máximo 960 filas de muestra por tenant (40 activos: 1920); reportar cada 30 segundos conserva unas 24 horas **no**: 48 × 30 s = 24 minutos; a intervalos de cinco minutos serían unas cuatro horas. La recepción y el borrado del excedente ocurren en la misma transacción. No hay garantía de espacio físico fijado por el número de filas: deben medirse page count, WAL, índices y recuperación. La auditoría registra enrolamiento, rotación, baja y primera muestra por generación, no todos los heartbeats para evitar crecimiento lineal por sondeo. La cuota no reemplaza controles de abuso de la capa HTTP.

## 7. Datos, límites y RLS

assets contiene tenant, etiqueta, revisión, estado y contador de muestras; agent_credentials contiene digest, generación y estado de secuencia; agent_samples sólo observaciones. La aplicación resuelve el ámbito por la credencial, usa SQL parametrizado y filtra siempre por tenant y asset. PostgreSQL candidato aplica FORCE RLS, roles sin propietario ni BYPASSRLS; el SELECT sobre agent_credentials tiene una excepción explícita para autenticar antes de set_config, las escrituras permanecen restringidas. Esto **no** protege los digests de un atacante con acceso SQL runtime; una futura evolución debe reducir esta excepción con una función de autenticación auditada de privilegio mínimo. Los SQL 07/08 están preparados, pero no ejecutados en PostgreSQL nativo aquí.

Una recuperación de SQLite elimina todas las credenciales de agente y deshabilita activos del candidato. Las muestras históricas quedan en cuarentena. No reintroducir credenciales de un backup antiguo. No promover ni reemitir automáticamente. Mantener claves, CA privada, credenciales, estado, archivos .lab32*, backups y ledgers fuera de Git.

## 8. Prácticas y criterios de aceptación

- Dar de alta dos activos ficticios y observar pendientes. Enviar muestra sintética de uno y verificar que el otro permanece pendiente.
- Repetir el procedimiento en otro tenant con una cuenta diferente; la lista no debe mostrar activos del primero. Un lector no puede ver inventario ni operar credenciales.
- Ejecutar tres muestras separadas por 30 segundos y verificar el hallazgo de disco de la tercera; esperar 181 segundos y comprobar stale tras actualizar.
- Rotar el activo, conservar temporalmente la credencial anterior en un archivo privado de prueba y confirmar rechazo; usar la nueva, observar secuencia 1 y conservar historial.
- Revisar eventos de auditoría; ejecutar el contrato automático en lugar de alterar el reloj de una máquina real.
- Ensayar restore en copia aislada y comprobar revocación. Registrar resultado, error, versión, fecha y ámbito.

~~~bash
python -m unittest tests.test_assets tests.test_agent tests.test_web_loopback.WebTLS.test_agent_real_https -v
python -m unittest discover -s tests -v
node --check app/web_static/app.js
~~~

## 9. Evolución a un SOC propio de práctica

La siguiente fase recomendable es una cola de hallazgos con ciclo de vida (nuevo, reconocido, investigando, resuelto), agrupación por activo/regla, persistencia de severidad, evidencia mínima, responsables, supresión temporal justificada, auditoría y notificación local de prueba. Separar métrica, alerta, incidente y caso. Un monitor de laboratorio no es un EDR ni un SIEM completo.

Antes de gestionar servidores propios fuera del equipo: diseñar una red privada autorizada con identidad por dispositivo, TLS mutuo o PKI operacional, enrolamiento con expiración, rotación automática controlada, aislamiento del colector, compatibilidad con cgroups y volúmenes, cola acotada, presupuesto de carga, tolerancia a pérdida de conexión, observabilidad del propio receptor, rate limiting distribuido, clasificación y retención, pruebas de restauración y test de PostgreSQL, Nginx, Docker y navegador. Aceptación adicional por plataforma y revisión de seguridad independiente. No habilitar acceso remoto ni cambios automáticos indiscriminadamente.

### Lecturas técnicas oficiales

- Linux kernel, procfs: https://docs.kernel.org/6.1/filesystems/proc.html
- systemd, systemctl: https://www.freedesktop.org/software/systemd/man/257/systemctl.html
- HTTPX, verificación TLS: https://www.python-httpx.org/advanced/ssl/
