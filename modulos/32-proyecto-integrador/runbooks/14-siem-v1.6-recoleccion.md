# Runbook 14 · LAB32 v1.6 — Ingeniería de recolección SIEM

> Versión histórica v1.6. Para migración vigente a esquema 8, bucle continuo y supervisión, consultar [runbook 15](15-siem-v1.7-operacion.md). Los comandos de migración del documento histórico usan la versión de código correspondiente.

**Propósito:** convertir el flujo sintético de v1.5 en un pipeline que pueda leer archivos de formato nativo exportados por productores de una VM Linux propia aislada y autorizada. Esta edición incorpora seis perfiles de adaptación, cursor persistente, procedencia, minimización, rotación coordinada, contratos y validación. **No es todavía una instalación SIEM de producción**, no abre receptores remotos, no despliega servicios, no cambia permisos del host ni lee automáticamente su journal, /var/log, Docker socket o bases de datos. Los ensayos usan registros ficticios de formato realista y una respuesta HTTP real de nuestra propia API de aula. Gate HOLD.

## 1. Objetivos y mapa de estudio

Al finalizar la práctica podrás:

1. Distinguir productor, adaptador, colector, transporte, cola, almacenamiento, correlación e investigación.
2. Explicar qué información de cada formato se conserva y por qué se elimina el resto.
3. Validar seis perfiles de entrada y diagnosticar ausencia, formato inesperado, línea parcial, rotación y reloj.
4. Describir el punto preciso en que se puede confirmar un cursor; reproducir pérdida de ACK y demostrar identidad de bytes en replay.
5. Explicar por qué los eventos de una hora antes no deberían abrir una alerta de ráfaga actual.
6. Buscar registros separados por procedencia y tenant, interpretar evidencia del SOC y evitar falsas declaraciones de recuperación.
7. Modelar capacidad, lag, pérdida, permisos, privacidad y operación degradada; construir una puerta de aceptación explícita.

Prerrequisitos: [runbook 11](11-activos-agentes-v1.3.md), [runbook 12](12-soc-v1.4.md), [runbook 13](13-siem-v1.5.md), Python 3.12 de referencia, entorno y CA de aula. Familiaridad con los módulos 21, 24, 25, 26 y 29. Para lectura inicial, continúa por secciones 2–7; para implementación, 8–13; operación, 14–19; práctica y comandos, 20–22.

## 2. Arquitectura y límites de confianza

~~~mermaid
flowchart TD
  A[Productores autorizados en VM de aula] --> B[Exportaciones explícitas privadas]
  B --> C[Lectura acotada por inode y offset]
  C --> D[Adaptador de lista cerrada]
  D --> E[Proyección: source, code, count, observed_at]
  E --> F[Outbox: cuerpo + cursores candidatos]
  F --> G[HTTPS loopback con CA + credencial de agente]
  G --> H[Cola persistente SQL]
  H --> I[ACK de cola]
  I -. confirma .-> F
  H --> J[Tick transaccional]
  J --> K[Índice HMAC con procedencia]
  K --> L[Explorador por tenant y origen]
  K --> M[Correlación temporal]
  M --> N[Centro SOC]
~~~

El plano de datos (observación y envío) no contiene ninguna instrucción que el servidor pueda enviar para ejecutar en el host. No existe canal de control remoto, shell, remediación, descubrimiento de otros activos ni lectura arbitraria por parámetros recibidos de la red. El colector no necesita conectarse a PostgreSQL ni a la API de Docker. El productor genera un archivo propio o una exportación preparada deliberadamente; el lector obtiene un descriptor de sólo lectura a un nombre fijo. La separación permite revisar qué datos cruzan la frontera de recolección.

En un SIEM maduro, cada vertical tiene su propio modelo de amenaza: el host puede estar comprometido, un archivo puede ser modificado, un productor puede emitir falso contenido, el agente puede reiniciarse y el servidor puede saturarse. Una conexión cifrada y autenticada no prueba que los hechos declarados hayan ocurrido. Una MAC del índice prueba coherencia local con la clave de auditoría, no garantiza el origen del registro ni detecta por sí sola un truncado consistente. No afirmar «no repudio», «cadena forense completa», «EDR» o «cobertura de todos los activos» a partir de estos mecanismos.

## 3. Del texto de un log a una observación semántica

Un log es evidencia parcial generada por código o infraestructura. Una observación normalizada tiene un significado más estrecho y puede perder dimensiones. Por ejemplo, HTTP 502 dice que la petición terminó con ese estado; no identifica al atacante ni demuestra que la causa sea Nginx. Un FATAL de PostgreSQL puede ser una configuración incorrecta o un fallo de conexión legítimo. Un mensaje de autenticación fallida no equivale a un intento independiente en todos los sistemas: PAM, sshd y un proxy pueden registrar el mismo episodio.

En v1.6 transformamos cada registro seleccionado en cuatro campos:

| Campo | Tipo | Semántica y frontera |
|---|---|---|
| source | enum | Familia de productor derivada del código |
| code | enum | Evento semántico del catálogo cerrado |
| observed_at | entero Unix UTC | Instante declarado por el formato de origen |
| count | entero | 1 para una observación local; agregación sólo para el aviso de descartes |

La recepción posterior añade tenant, activo, generación y secuencia derivados o verificados por el servidor, categoría y severidad a partir del catálogo, hora de recepción y de indexación. No confiamos en la severidad propuesta por un cliente ni en un tenant que venga en el cuerpo. Un actor autenticado no puede enviar texto libre ni modificar el catálogo. No se guardan nombres de usuario, IP, RUT, URL, cabeceras, cookies, SQL, comandos, tokens, documentos, prompts, atributos de contenedor, nombres de host o mensajes libres. La procedencia del activo sí sigue siendo información operacional; la exportación no se considera pública.

Minimizar no significa anonimizar. Una marca temporal y una secuencia de eventos pueden revelar actividad. Los archivos fuente pueden contener datos privados: la minimización ocurre **antes de la transmisión** pero después de la escritura de exportación. Deben mantenerse privados, con retención mínima y responsabilidad definida. No copiar logs de clientes, empleados, Firmatraza, Deepquery ni bases de producción a este laboratorio. Usar únicamente datos ficticios.

## 4. Perfiles de adaptación

El lector no intenta detectar automáticamente formatos. Se seleccionan nombres fijos y un perfil conocido. Si una versión cambia el esquema, actualizar fixture, parser y pruebas antes de aceptar la nueva forma.

| Archivo | Campos leídos | Señales implementadas | No implementa |
|---|---|---|---|
| journal.jsonl | _COMM, MESSAGE, __REALTIME_TIMESTAMP | Fallo/éxito de sshd | Lectura directa de journal binario, cursores nativos, todas las variantes PAM |
| syslog.log | RFC5424 v1, timestamp, APP-NAME, MSG, SD NILVALUE | Fallo/éxito sshd | RFC3164, arbitrary structured-data, framing TCP/UDP/TLS, listener Syslog |
| nginx.jsonl | msec (string), status (string) | HTTP 4xx, 5xx | Access log combined, petición completa, usuario, latencia |
| postgres.jsonl | timestamp, error_severity, state_code | SQLSTATE 28P01, 28000; errores clase 08 de lista cerrada | Auditoría SQL completa, pgaudit, statements, conexiones directas |
| docker.jsonl | Type, Action, time | container start / die | Captura daemon, Compose events, inspect, actor, imágenes, comandos |
| application.jsonl | timestamp ISO con zona, event enum | auth_failure, auth_success, access_denied, error | Cuerpos de petición, sesiones, tool calls, RAG, texto libre |

Los dos formatos Linux son alternativos: no activar ambos para una misma fuente. En Docker se utiliza die como señal de terminación, no stop+die como dos eventos. En SSH no se cuenta Invalid user además de Failed password. Ninguna deduplicación semántica perfecta es posible con estas proyecciones sin IDs de origen. El código linux_config_change, existente en el simulador, no se infiere de texto arbitrario en esta versión. Por eso la regla de cambio + detención continúa siendo una práctica sintética; la investigación de cambios reales requerirá un productor de auditoría autorizado con un contrato explícito.

### 4.1 journald

Journald almacena información estructurada, entradas binarias y metadatos del productor. journalctl puede exportar JSON delimitado por nueva línea. __REALTIME_TIMESTAMP indica recepción en el journal en microsegundos Unix; no es un contador monotónico de eventos de red. _COMM pertenece al conjunto de metadatos añadidos por el journal; tras una exportación a un archivo, ese valor no tiene una firma independiente. Un archivo controlado por el usuario puede ser fabricado.

El perfil se limita a sshd/sshd-session y a prefijos reconocidos de los resultados Failed/Accepted. No extrae el usuario o dirección aunque estén incluidos en MESSAGE. La lista es explícitamente parcial: localizaciones, cambios de OpenSSH/PAM y distintas plantillas pueden no reconocerse. No interpretar entradas ignoradas como accesos correctos. Una exportación periódica repetida por ventana podría duplicar observaciones; en v1.6 el operador prepara una exportación acotada nueva, o un escritor autorizado mantiene un archivo append-only; una futura integración directa tendrá cursor de journal confirmado conjuntamente con la outbox.

Ejemplo de referencia, **no ejecutado**: journalctl puede consultar únicamente entradas del sshd de una VM ficticia y exportar campos con `--output=json --output-fields=_COMM,MESSAGE,__REALTIME_TIMESTAMP`. El operador debe tener acceso legítimo, filtrar previamente la identidad del productor y limitar cantidad/periodo; no ampliar grupo systemd-journal ni ejecutar sudo para hacer funcionar el colector. No exportar todo el journal ni reejecutar la misma consulta como si fuera un tail.

### 4.2 Syslog

RFC 5424 describe un encabezado con prioridad, versión, instante, host, app, proceso, mensaje y structured data. La sección PRI expresa facility/severity (0–191); aquí se valida el rango pero no se emplea para generar severidad SIEM. La severidad normalizada se deriva del catálogo.

El adaptador admite sólo v1, timestamp con zona, APP-NAME sshd/sshd-session y structured-data NILVALUE. El exportador controlado debe seleccionar esos mensajes. Un RFC3164 con timestamp sin año/zona no se acepta; inventar año y zona puede distorsionar una cronología. Tampoco se interpretan bloques arbitrarios de structured data o múltiples mensajes concatenados. No hay receptor de red Syslog; no abrir UDP 514 ni implementar TCP sin framing y TLS en este ejercicio.

### 4.3 Nginx

Un access log diseñado para SIEM puede evitar el contenido del request. Perfil candidato para **servidor de aula** dentro de nginx.conf, no desplegado ni verificado nativamente:

~~~nginx
# Contexto http:
log_format lab32_min escape=json '{"msec":"$msec","status":"$status"}';
# Contexto server de fixture, ruta de spool privado deliberadamente preparada:
# access_log /ruta/privada/de/aula/nginx.jsonl lab32_min;
~~~

El reloj msec se serializa como string decimal en segundos con milisegundos. El adaptador conserva segundos enteros; no promete resolución subsegundo. Las respuestas 4xx se etiquetan con severidad informativa y 5xx advertencia, pero el SOC abre casos por reiteración 5xx. Un 404 de una ruta legítimamente inexistente no es necesariamente un incidente. Tampoco se evalúa disponibilidad con porcentaje de error porque no se guardan todos los 2xx/3xx; para un SLI se necesita un denominador, no sólo numerador.

No agregar `$request`, `$request_uri`, `$args`, IP, remote_user, cookies, referer o user agent. No cambiar el log_format del reverse proxy activo ni reiniciar procesos desde esta guía. El laboratorio original Nginx/TLS sigue siendo candidato pendiente.

### 4.4 PostgreSQL

PostgreSQL 15+ admite jsonlog con logging_collector; el perfil consultado en la documentación 16 usa timestamp, error_severity y state_code. El SQLSTATE es más estable que un texto de error traducido. 28P01 es contraseña inválida, 28000 autorización inválida, y se seleccionan siete códigos de clase 08 de conexión. No enviar consultas, parámetros, statement, detail, context, nombres de DB/rol, dirección ni aplicación cliente. Una entrada FATAL 28P01 puede indicar un secreto desactualizado de una aplicación, no necesariamente fuerza bruta.

El parser acepta ISO con zona explícita y la forma terminada en UTC de la configuración candidata. Si otro timezone produce una abreviatura ambigua, se descarta con aviso; configurar en el futuro el productor autorizado con log_timezone UTC y validarlo en el clúster de fixture, no alterar PostgreSQL de producción. No activar log_statement=all. Para auditoría selectiva se deberá especificar propósito, campos, volumen, acceso y retención antes de añadir pgAudit.

### 4.5 Docker

Los eventos de Engine describen cambios del ciclo de vida, no salida stdout/stderr del contenedor. El perfil usa los campos Type, Action y time; descarta Actor y Attributes, que pueden contener identificadores, nombres y etiquetas privadas. El comando docker events necesita acceso al daemon, que suele equivaler a privilegio elevado: el colector no debe tener acceso al socket, ni pertenecer al grupo docker para recolectar logs. Un exportador separado, ya autorizado y restringido al proyecto de aula, puede preparar una copia mínima. No recopilar todos los eventos de un servidor multiempresa. No se implementa replay por since/until o continuidad tras reinicio del daemon. El archivo exportado es la frontera, no una prueba de exhaustividad.

### 4.6 Aplicaciones propias

El productor `app/app_log.py` ejemplifica cómo instrumentar aplicaciones desde el punto donde se conoce el resultado de control. Utiliza una API local de cuatro eventos, sin parámetros de texto libre. El archivo se abre con O_APPEND y O_NOFOLLOW, sin bloquear frente a FIFO ni aceptar enlaces duros; valida permisos y propietario y sincroniza tras la escritura. Una escritura parcial se notifica como fallo: no afirmar que una línea fragmentada sea una observación completa.

En una aplicación FastAPI, la instrumentación pertenece a la lógica de negocio o a un middleware selectivo, no a registrar indiscriminadamente el cuerpo de cada petición. Por ejemplo, registrar access_denied tras verificar que el objeto no puede leerse; auth_failure sólo después del veredicto de autenticación, sin distinguir mensajes que permitan enumeración de usuarios. El sistema no debe omitir errores de registro: una aplicación productiva necesitará política explícita ante disco lleno, carga, bloqueo o indisponibilidad, con métrica de pérdida. El helper de aula no se ha incorporado automáticamente a todas las rutas del SaaS, para no introducir un nuevo camino de fallo en la aplicación.

## 5. Parsing defensivo y calidad de datos

El log es entrada no confiable. JSON válido no significa esquema válido; una clave duplicada puede hacer que distintos consumidores vean valores distintos. Se rechazan claves repetidas, NaN/Infinity, objetos no válidos, UTF-8 incorrecto, tamaños excesivos, timestamps ambiguos y campos de tipo inesperado. No se evalúa código, no se ejecutan expresiones del registro, no se envían consultas creadas a partir de contenido y no se interpolan valores en comandos.

La clasificación tiene tres resultados: (1) observación de catálogo, (2) entrada reconocida pero no seleccionada, (3) entrada que no puede interpretarse con el perfil acordado. En (2), ignored aumenta; en (3), invalid aumenta y se emite collector_gap con la cantidad acotada a 100; si hay más, el reporte local conserva el total de esa ejecución. Una línea demasiado larga o un archivo incompatible provoca HOLD en lugar de avanzar; no se publica la línea original. El parser no pretende descubrir todas las amenazas. Una tasa alta de ignored debe contrastarse con una matriz de cobertura; una tasa alta de invalid indica deriva de formato o corrupción, no un incidente confirmado.

Para calcular la calidad por ejecución, si seen>0, se puede definir precisión sintáctica como (seen-invalid)/seen; no confundir con recall de detección. Recall requiere un oráculo: un conjunto etiquetado de eventos que debían detectarse. El ratio selected/seen no es una precisión estadística de un clasificador. Una sola línea de un formato puede corresponder a múltiples conceptos, pero aquí se elige únicamente el código principal.

## 6. Tres relojes y dos ventanas

- **observed_at:** UTC del productor, según el contrato; tolerancia de futuro 30 s en local. La lectura descarta eventos con edad superior a 85.800 s (24 h menos margen de envío de 10 min); receptor admite hasta 86.400 s. No reescribir la hora para hacer aceptable un lote.
- **received:** hora del receptor cuando se confirma la cola. La recepción no es indexación.
- **processed:** hora del tick que inserta el índice y evalúa.

Diferencias: delay_ingest = received-observed; delay_index = processed-received; delay_case = opened-received de la referencia disponible. No mezclar latencia de transmisión con latencia de fuente. Los relojes desincronizados pueden producir delta negativo; tratarlo como indicador de calidad, no ajustar automáticamente timestamps.

Para simulación v1.5 la ventana usa recepción. Para local v1.6 se requiere que recepción **y observación** caigan en la ventana vigente. Esto evita que seis eventos antiguos importados juntos se interpreten como ráfaga actual. Una correlación tardía no abre retrospectivamente un caso live en v1.6; el registro sigue disponible en búsqueda histórica. Un motor futuro deberá soportar tiempo de evento, watermark, tolerancia a desorden, re-evaluación histórica separada y marcas de tiempo de mayor precisión.

Ejemplo: si seis errores ocurrieron a las 10:00 y se importan a las 11:00, la recepción está dentro de 120 s pero la observación no: no hay ráfaga live. Si seis errores ocurren a 10:59:55 y se reciben a 11:00:03, ambas condiciones se cumplen. Si un colector se queda sin red más de 24 h con un lote no aceptado, el receptor devuelve 422: conservar la outbox privada y escalar; no reescribir ni desechar para fingir continuidad. Un ACK duplicado exacto ya confirmado se admite antes de revalidar edad.

## 7. Procedencia, aislamiento y evidencias

El campo mode (synthetic/local_vm) se fija por generación de credencial. El servidor rechaza cambiarlo manteniendo la misma generación o en una rotación normal mientras exista el stream. Tras restauración en cuarentena el stream se elimina; los casos anteriores y la comprobación de modo de primera evidencia siguen siendo relevantes. Mantener activos **distintos** para simulaciones y registros de aula. Rotar token invalida el estado anterior y puede iniciar otra generación; no reutilizarlo como técnica para omitir lotes. Los casos existentes se mantienen; un cambio de modo no permite cerrar un caso por una señal clear de origen distinto a la primera evidencia. La política de cierre original exige revisión humana y señal verificada; el retiro de un activo requiere controles explícitos.

La migración v6→v7 añade mode a siem_stream y siem_events con valor por defecto synthetic y restricción CHECK. Los registros v6 mantienen su MAC original; local_vm agrega un discriminante al material autenticado. Cambiar local_vm a synthetic o viceversa altera el material y falla la verificación. Las filas siguen acotadas por tenant, activo y generación. No almacenar el nombre de archivo, inode ni cursor en el SIEM remoto: son estado local.

La exportación HMAC v2 de índice incluye mode por fila y encabezado mixed: mixed significa que el esquema admite ambas fuentes, no que un archivo necesariamente contenga ambas. El verificador mantiene compatibilidad con archivo v1 de origen sintético; ninguna versión cifra el archivo de exportación ni lo hace público. El backup cifrado de LAB32 mantiene su procedimiento. La afirmación de procedencia es del agente autenticado, no atestación remota de kernel o proveedor. No puede distinguir un archivo nativo de uno fabricado con forma válida.

## 8. Modelo de lectura durable

En POSIX, nombre de archivo no es identidad de archivo. El descriptor abierto referencia un inode, incluso tras rename. Guardamos identidad [st_dev, st_ino], offset de bytes y SHA-256 de hasta 256 bytes inmediatamente anteriores al offset. El offset es el primer byte no consumido; el hash de ancla detecta varias sustituciones, truncados y reescrituras, incluido el caso típico copytruncate que vuelve a crecer antes de leer. No es prueba integral de todos los bytes históricos: cambios fuera del ancla o una sustitución perfectamente reconstruida pueden escapar. Para custodia forense se necesitan mecanismos adicionales fuera de este alcance.

Los directorios de entrada y estado son separados, propiedad del usuario, sin permisos de grupo/otros. Se abre con O_DIRECTORY y O_NOFOLLOW, se trabaja con dir_fd; sólo archivos regulares propios privados y sin hard links. O_NONBLOCK evita quedar esperando un FIFO antes de comprobar tipo. El agente no sigue symlinks del nombre de archivo. La carpeta de trabajo debe residir en disco local Linux con rename atómico y fsync; no probar en NFS o directorios sincronizados. Se asume que componentes padre están bajo control del propietario; no usar rutas compartidas. El UID dueño puede modificar sus archivos: no se protege de un adversario con ese mismo UID.

Cada paso lee sólo líneas completas terminadas en LF. Una última línea parcial queda en espera, sin adelantar el cursor. Una línea que supera 16 KiB detiene el ciclo. Por archivo se examinan hasta 128 líneas y 128 KiB; el presupuesto de lote es 14 observaciones, un aviso opcional y un checkpoint. Selección round-robin entre fuentes en cada ACK para evitar que una fuente saturada impida indefinidamente leer la otra. El límite de 14 es conservador frente al máximo de 16 registros de v1.5; no equilibra tenants, no garantiza desempeño.

## 9. Outbox y protocolo de entrega

Sea C el vector de cursores confirmados y P el cuerpo pendiente:

| Estado | Cursor confirmado | Pendiente | Acción |
|---|---|---|---|
| Antes de leer | C0 | null | Leer hasta C1 candidato |
| Preparado | C0 | P y C1 | fsync, replace y fsync dir |
| Envío fallido / ACK perdido | C0 | P y C1 | Reintentar exactamente P |
| ACK válido | C1 | null | Confirmar ambos de forma atómica |

El programa sólo lee registros nuevos cuando no existe pendiente. No hay una escritura separada «confirmar cursor» y luego «confirmar secuencia»: ambos se guardan en un JSON privado atómico. Se valida secuencia y estructura del ACK; ante una respuesta falsa o inesperada no se avanza. La secuencia se fija en el receptor por generación, no se elige otra para omitir un error. Se emplea lock flock no bloqueante para una única ejecución por directorio. Reintentos simultáneos en servidores diferentes con igual token no se recomiendan: no existe coordinación entre emisores.

El fingerprint de credencial usa dominio separado local-logs, evitando reutilizar accidentalmente estado de heartbeat o simulador. También se fija orden de fuentes e identidad del directorio de entrada. Un cambio obliga a revisión y nueva configuración con activo de aula dedicado; no borrar el estado ni restaurar manualmente sólo el cursor. La MAC protege el índice y la cola en receptor, no el archivo de cursor privado contra un usuario local malicioso. La pérdida de estado no se recupera automáticamente.

**Semántica:** retransmisión idempotente del último lote aceptado por servidor, con confirmación durable en ambos lados bajo supuestos de filesystem y DB. No prometer exactly-once extremo a extremo: el productor puede repetir una línea, dos exportaciones pueden solaparse, la rotación puede incumplir el contrato o perderse el estado.

## 10. Rotación y recuperación

Para rotación coordinada rename/create, el productor debe cerrar el escritor viejo, conservarlo sin modificaciones como nombre.1 y crear nuevo nombre. El colector valida la identidad y ancla del .1, drena por páginas hasta EOF y sólo entonces propone cursor 0 del nuevo archivo. Si se pierde el ACK, la propuesta se reenvía sin cambios. Una vez confirmado, se puede considerar finalizada la rotación en el lector; **no** borrar .1 antes de comprobar respaldo y confirmación. No encadenar una segunda rotación mientras el agente no confirme la anterior. No se renombra ni elimina desde el colector.

| Escenario | Conducta |
|---|---|
| Append normal | Continúa desde offset |
| Línea parcial al final | Espera completar LF |
| Rename con .1 válido, cerrado | Drena anterior y transfiere cursor tras ACK |
| .1 termina en línea incompleta | HOLD, preservar y revisar productor |
| Copytruncate o ancla distinta | HOLD, no inferir posición |
| Archivo faltante, permiso inválido, enlace | HOLD, revisar preparación |
| Segunda rotación que pierde inode anterior | HOLD, incidente de cobertura |
| Respuesta 429 o desconexión | Mantener bytes de lote y candidatos |

El criterio EOF es seguro sólo si el escritor anterior está cerrado según el contrato. Una escritura tardía tras EOF puede perderse; el colector no puede probar que ningún escritor mantenga el inode abierto. Para operación productiva estudiar spool de segmentos inmutables, manifiesto de fin, checkpoints por segmentos y pruebas de caída/consistencia. Copytruncate tiene una ventana intrínseca de pérdida y no se intenta adivinar. No usar logrotate real del host como parte del ejercicio.

## 11. Cobertura, gaps y SOC

El checkpoint local prueba solamente que se aceptó una tanda de un agente; no prueba que todos los productores estén habilitados, que no haya backlog, que el journald tenga retención completa o que el spool esté al día. En v1.6 una señal local puede ser present cuando hay evidencia suficiente de una regla. En ausencia de evidencia, la señal es unknown, incluso con checkpoint fresco. No se declara clear automáticamente para observaciones locales; el cierre de caso por recuperación queda bloqueado (retiro del activo es una categoría distinta y explícita). No usar el retiro como atajo para cerrar un incidente. Próxima etapa: contrato explícito por fuente, lag y secuencia de segmentos, checklist de recuperación y señal de salud confiable.

collector_gap representa líneas descartadas por perfil (aviso, no incidente nuevo de seguridad). La falta de comunicación no genera un gap local remoto porque el receptor no pudo recibirlo; correlacionar con salud del activo y monitorizar la cola. El número de checkpoints no es horas de cobertura ni número de fuentes verificadas. Una alerta sigue siendo heurística.

## 12. Capacidad y presupuesto operacional

La cuota v1.5 sigue siendo 128 tandas pendientes y 2.000 filas retenidas por tenant, con límite por edad 24 h y 8 batches por tick. Ritmo mínimo de envío 5 s/canal; con 14 observaciones, techo nominal 2,8 observaciones/s por canal, sin contar avisos y checkpoint. En realidad el throughput depende del volumen, E/S, espera de red y frecuencia del tick. A 1 observación/s más 0,2 checkpoint/s, 2.000 filas duran alrededor de 1.667 segundos (27,8 min); no prometer 24 h de evidencia. A 10 EPS de una infraestructura, se superarían rápidamente cuota y ritmo; esa demanda corresponde a arquitectura posterior con almacenamiento dedicado.

Estimación de capacidad: EPS pico × tamaño por evento × días × 86.400 × factor de sobrecarga. Si un escenario hipotético de 20 EPS tiene 300 bytes de representación, genera 518,4 MB/día sin índices, WAL, réplicas o compresión. Para 30 días aproximadamente 15,55 GB; factor 2–4 significa un rango de 31–62 GB sólo de ese componente. No constituye benchmark. Guardar logs crudos junto con índice multiplica riesgos y volumen; definir qué se necesita conservar y por cuánto tiempo. Esta versión utiliza modelo acotado de aula, no esos volúmenes.

Cuando el receptor devuelve HTTP 429 se mantiene el pendiente; no realizar bucle rápido. Esperar intervalo definido con jitter en una futura ejecución manual; procesar cola de aula con tick explícito. El equipo operador debe distinguir cola de receptor y cola implícita de archivos del productor. Un productor que crece más que el ritmo de consumo acumula atraso incluso si la cola central es cero. Medir bytes sin confirmar y antigüedad del primer registro pendiente en futuro: no exponer rutas o texto libre como etiquetas de métricas.

## 13. Migración, verificación y rollback

Detener el servidor propio de aula. Preservar copia cifrada verificada y ledger independiente según [runbook 04](04-backup-restore.md); consultar también el [runbook 01](01-local.md). No sobrescribir la DB de origen. Comprobar que el backup se puede restaurar como candidato en cuarentena y que se conserva la versión del software necesaria para leerlo. Restauración antigua debe abrirse con la versión compatible y migrarse en candidato separado, nunca manipular la tabla de versiones para forzar acceso.

~~~bash
# RUTA es la carpeta de instancia SQLite de aula existente, no una DB productiva.
python -m app.cli --dir "$RUTA" migrate
python -m app.cli --dir "$RUTA" migrate
~~~

Resultado esperado: version 7, changed true en primera ejecución sobre v6; changed false en segunda. Nuevas instalaciones inicializan v7 mediante el migrador. Repetir audit y pruebas. Los scripts PostgreSQL 13-v7-siem-origin.sql y 14-v7-origin-contract.sql son candidatos no ejecutados; comprobar permisos, RLS, índice, restricciones y rollback antes de habilitar. No ejecutar DDL contra clusters externos. SQLite autentica filas con MAC; PostgreSQL añade una frontera RLS que necesita verificación real independiente.

## 14. Instalación local reproducible

Partir de checkout propio, dependencias de aula ya instaladas, sin privilegios. Server local con CA efímera según runbook 01/13. Crear **nuevo activo** llamado vm-logs-aula en Activos y agentes; la credencial se entrega una sola vez, guardar exclusivamente en archivo privado fuera del repositorio siguiendo runbook 11. Evitar pasar token por comando, variable exportada, URL, salida o historial. Separar los estados sintético, heartbeat y local.

~~~bash
umask 077
mkdir -m 700 "$RUTA/exports"
mkdir -m 700 "$RUTA/collector-state"
# APP_LOG: evento ficticio de práctica, no realiza intentos de acceso.
python -m app.app_log "$RUTA/exports" auth_failure
python -m app.app_log "$RUTA/exports" auth_failure
python -m app.app_log "$RUTA/exports" auth_success
python -m app.agent_logs \
  --authorized-isolated-linux-vm \
  --input-dir "$RUTA/exports" \
  --state-dir "$RUTA/collector-state" \
  --source application.jsonl \
  --token-file "$AGENT_TOKEN_FILE" \
  --ca "$TLS_CA"
~~~

Variables RUTA, AGENT_TOKEN_FILE y TLS_CA apuntan a archivos/carpetas de fixture ya creados; nunca imprimir valores secretos. Usar exactamente la CA propia y endpoint fijo 9443/8443, no desactivar verificación. Resultado esperado inicial: sequence=1, seen=3, records=4, ignored=invalid=rotations=0, duplicate=false. El cuarto registro es checkpoint. Repetir respetando 5 s: seen=0, records=1, sin duplicar los tres originales. Si la carpeta ya existe, no sobrescribir ni limpiar para repetir el ensayo; crear una instancia y activo ficticio nuevos.

Procesar cola en Explorador SIEM o CLI:
~~~bash
python -m app.cli --dir "$RUTA" siem-tick
~~~
Filtrar origen Exportación local, fuente Aplicación y ventana 1 h. Verificar tres observaciones y un checkpoint (página/filtro por fuente). Buscar sólo synthetic: no deben aparecer las locales. Revisar detalle, timestamps, MAC y etiqueta de procedencia. Dos auth_failure no alcanzan el umbral de cinco; emitir tres nuevas observaciones ficticias y procesarlas dentro de 120 s para observar caso (no realizar fallos reales de autenticación). A partir de que la ventana venza, la señal será unknown, no clear.

## 15. Dos prácticas de programación guiada

### Práctica A: proyección privada y prueba de contratos

Lee app/log_adapters.py. Comienza por object_line: el hook unique rechaza duplicados. Después sigue project, que decide por nombre de perfil, selecciona campos, valida tipo y reloj, y finalmente crea WireEvent. Ejecuta:
~~~bash
python -m unittest tests.test_log_collection.AdapterTests -v
~~~
Los fixtures incluyen PRIVATE_FIXTURE_DO_NOT_FORWARD y direcciones documentales sólo artificiales. Comprueba en las pruebas que el canary no aparece en la salida. Modifica un fixture de aula para devolver 200, 404, 503 y un valor de tipo incorrecto. Predice None, 4xx, 5xx y ParseError respectivamente. Agrega prueba para un caso de estado desconocido de aplicación: no se debe inferir severidad. No añadir un campo de mensaje para «facilitar debugging»; en su lugar usar códigos constantes.

### Práctica B: recuperación ante confirmación ambigua

Lee app/agent_logs.py: load valida estado y bindings; run persiste pending y candidatos, transmite, valida ACK y confirma. app/log_reader.py conserva cursor confirmado y lee por identidad. Ejecuta:
~~~bash
python -m unittest tests.test_log_collection.DurableReader -v
~~~
El test test_lost_ack_exact_retry_commit utiliza HTTPX MockTransport y simula pérdida de respuesta. En el primer intento, verifica pending existe y cursor confirmado vacío; añade otra línea al archivo; en el segundo intento, comprueba que los bytes enviados son iguales, no contienen la nueva línea y que sólo entonces se avanza. En el tercero se lee lo que quedó. Propón un fallo justo después del os.replace: ¿por qué fsync del directorio importa en un reinicio? No manipular el estado real. El test usa directorios temporales privados; no simula pérdida física de alimentación ni verifica garantía ante fallo de cualquier filesystem.

### Práctica C: integración HTTP auténtica y reglas

~~~bash
python -m unittest tests.test_web_loopback.WebTLS.test_local_logs_real_https -v
python -m unittest tests.test_log_collection.ProvenanceTests -v
~~~
La primera prueba levanta Uvicorn TLS en puerto asignado por el sistema, ejecuta una solicitud anónima de lectura contra su API propia, verifica 401 y registra access_denied mediante helper. Lee desde archivo local, transmite con CA válida, procesa y filtra por modo; no prueba servidores externos. Las segundas prueban modo inmutable por generación, MAC frente a alteración, migración desde v6, edad de eventos y cobertura unknown. No se realiza fuerza bruta, no se usan credenciales ajenas.

## 16. Operación y diagnóstico por síntomas

| Síntoma | Verificación | Decisión |
|---|---|---|
| HTTP_401 | Credencial de activo habilitado, generación vigente; no mostrar token | Detener y revisar enrolamiento |
| HTTP_409 | Estado de secuencia/modo; procedencia del activo | Preservar outbox; no reiniciar secuencia |
| HTTP_422 | Timestamp, formato cerrado y antigüedad del pendiente | Conservar y revisar; no cambiar hora de evidencia |
| HTTP_429 | Ritmo mínimo, cola central, último tick | Esperar y procesar acotadamente |
| SOURCE_MISSING | Nombre permitido y exportador | Confirmar ruta/permiso; no crear archivo vacío para ocultar pérdida |
| SOURCE_REPLACED_OR_TRUNCATED | inode, offset, ancla; .1 | Mantener evidencia; restaurar segmento válido o investigar pérdida |
| ROTATED_SOURCE_INCOMPLETE | escritor anterior cerrado y línea final LF | No saltar segmento; solicitar recuperación |
| SOURCE_LINE_TOO_LONG | tamaño de línea y perfil | Aislar exportación y revisar formato |
| STATE_BINDING_MISMATCH | activo, generación, lista ordenada, inode directorio | Usar activo nuevo dedicado sólo tras preservar estado anterior |
| AGENT_BUSY | único proceso unidad/operador | Evitar ejecución concurrente |
| PRIVATE_* | propietario y permisos; no enlaces | Preparar spool propio, no conceder permisos amplios |
| SIEM_INTEGRITY | fila o lote alterado / clave incoherente | HOLD; preservar DB y backup, investigación |
| Unknown tras expiración | cobertura local no certificada | No cerrar por recuperación automáticamente |

No imprimir contenido de raw logs en tickets o terminal. Sólo contadores, permisos, bytes, códigos, estado del servicio y referencias a activos ficticios. Al escalar, documentar hora UTC, última secuencia, versión de agente, fuente autorizada, expected/actual, resultado de controles y decisión. No pegar el estado JSON íntegro: contiene fingerprints y metadatos privados.

## 17. Amenazas y controles

| Riesgo | Mitigación actual | Brecha pendiente |
|---|---|---|
| Reenvío tras ACK perdido | Cuerpo inmutable, digest y secuencia | Pérdida física de estado / productor repetitivo |
| Suplantación de productor | Credencial agente, modo fijo | Atestación, mTLS, autenticación de exportador, rotación distribuida |
| Manipulación de evento SQL | MAC local + tenant | Ancla externa, verificación de completitud, claves en HSM/KMS |
| Inyección de registro | Enum, tipos, parser cerrado | Compatibilidad semántica y validación independiente de productores |
| Exfiltración desde mensaje | Proyección local, ausencia de texto libre | Ciclo de vida del spool, permisos reales, evaluación de privacidad |
| Saturación de lector | Presupuestos y HOLD | Backoff autónomo y fair scheduling completo |
| Cruce de datos tenant | Contexto, ACL, pruebas SQLite | PostgreSQL/RLS y alta concurrencia nativos |
| Pérdida de rotación | .1 + ancla + HOLD | Segmentos inmutables con fin firmado, reinicios y múltiples rotaciones |
| Falso «resuelto» | local sin clear, modo de primera evidencia, verificación humana | Cobertura de fuente cuantificada y flujo de cierre defendible |
| Falsa causalidad | Regla temporal acotada | Enriquecimiento de causa y análisis multiactivo autorizado |

Una solución futura debería tener identidad fuerte de agentes, canal con servidor dedicado y un plano de administración separado; revisar threat model, evaluación de privacidad, retención y recuperación antes de diseñar receptores no-loopback. No remover restricciones de localhost para «probar» con servidores de clientes.

## 18. Criterios de aceptación y SLO

Criterios locales: parser con positivos, negativos y canary; archivo parcial; tamaño; permisos; replay idéntico; cursor atómico; modo/rango temporal; mutación MAC; v6→v7; integración HTTPS; regresión. Criterios de staging pendientes: comprobar al menos una exportación generada por cada productor nativo dentro de VM desechable, permisos reales de usuarios y servicios; validar rotación coordinada y toda ventana de pérdida bajo carga, crash/restart, disco lleno y recuperación; PostgreSQL con roles/RLS; browser completo y accesibilidad; retención y archivo; autorización documentada y supervisión permanente.

Propuesta de evaluación experimental (no SLO demostrado): tasa de envío aceptado, p95 de recepción a indexación, tamaño/antigüedad de backlog, tasa de parse_error por fuente, latencia del productor a recepción, registros perdidos verificados con oráculo, cantidad de incidentes confirmados y falsos positivos, tiempo humano hasta reconocimiento y resolución. Un presupuesto de pérdida objetivo cero requiere reconciliación con el productor, no sólo contar eventos de SIEM. A nivel global, disponibilidad y detección tienen distintos SLO.

## 19. Perspectiva de evolución

La siguiente fase será worker autónomo con lease, clock y backoff, observabilidad de cola y salud por fuente, gestión de rotación/segmentos a escala, y pruebas de recuperación. Después reglas parametrizables, correlación temporal avanzada, explicabilidad, exposición de activos, integración defensiva CTI y analítica de anomalías, con procedimientos SOAR de aprobación explícita. Ninguna modernización sustituye el modelo de amenaza, un benchmark reproducible y una auditoría independiente. Para competir con proyectos empresariales maduros, medir con criterios verificables en vez de acumular funcionalidades; la ventaja potencial es control de código, minimización y diseño específico para pymes multiempresa.

## 20. Anexo de comandos: consultas y ejercicios

**Etiquetas:** E = ejecutado en esta entrega (o prueba automatizada equivalente); R = referencia para VM propia aislada, no ejecutada aquí; M = cambio acotado al fixture. Todas las rutas deben estar previamente autorizadas. No usar sudo, no leer contenido de archivos privados, no copiar claves ni publicar resultados sensibles.

| Objetivo | Comando | Interpretación / precaución |
|---|---|---|
| Python | `python --version` E | Runtime de referencia |
| JavaScript | `node --version` E | Herramienta de sintaxis y smoke |
| Sintaxis Python | `python -m compileall -q app` E | Sintaxis; no valida ejecución |
| Sintaxis frontend | `node --check app/web_static/app.js` E | No renderiza |
| Sintaxis smoke | `node --check tests/browser/smoke_logs.cjs` E | No inicia Chromium |
| Contratos de parsing | `python -m unittest tests.test_log_collection.AdapterTests -v` E | Formatos y canary |
| Cursor y rotación | `python -m unittest tests.test_log_collection.DurableReader -v` E | Archivos propios |
| Provenance | `python -m unittest tests.test_log_collection.ProvenanceTests -v` E | SQLite y MAC |
| TLS real | `python -m unittest tests.test_web_loopback.WebTLS.test_local_logs_real_https -v` E | HTTPS local |
| Regresión | `python -m unittest discover -s tests -v` E | Suite íntegra |
| Ayuda agente | `python -m app.agent_logs --help` E | Parámetros cerrados |
| Ayuda emisor | `python -m app.app_log --help` E | Eventos ficticios |
| Versión journald | `journalctl --version` R | Seleccionar manual compatible |
| Versiones Nginx | `nginx -v` R | No inicia servidor |
| Ayuda Syslog | `man logger` R | Sólo sintaxis |
| PostgreSQL | `psql --version` R | Cliente no conecta |
| Docker | `docker --version` R | Cliente, no daemon |
| Permisos spool | `stat -c '%a %u %F' "$RUTA/exports"` R | 700, UID y directorio |
| Identidad fuente | `stat -c '%d:%i %s' "$RUTA/exports/application.jsonl"` R | inode, bytes; no texto |
| Filesystem | `df -T "$RUTA/exports"` R | Tipo y capacidad |
| Espacio fixture | `du -s "$RUTA/exports"` R | Tamaño, no contenido |
| Reloj UTC | `date -u +%FT%TZ` R | Sin cambiar hora |
| Política tiempo | `timedatectl status` R | Sólo VM con systemd; no modificar |
| Migración | `python -m app.cli --dir "$RUTA" migrate` E/M | Detener y backup; v7 |
| Generar práctica | `python -m app.app_log "$RUTA/exports" error` E/M (helper) | No falla app real |
| Procesar cola | `python -m app.cli --dir "$RUTA" siem-tick` E/M | Transacción acotada |
| Exportar | `python -m app.cli --dir "$RUTA" siem-export lab-a origin-review.json` E/M (contrato) | Archivo sensible normalizado |
| Verificar archivo | `python -m app.cli --dir "$RUTA" siem-verify origin-review.json` E | MAC local; no cifrado |
| Auditoría | `python -m app.cli --dir "$RUTA" audit` R | Revisar evidencia |
| Smoke browser | `node tests/browser/smoke_logs.cjs` R | Requiere proceso TLS local, pin y binario |
| PG migración | `psql -f infra/postgres/13-v7-siem-origin.sql` R/M | Sólo clúster de fixture seleccionado por configuración previa |
| PG contrato | `psql -f infra/postgres/14-v7-origin-contract.sql` R | Sólo rol y clúster de fixture; rollback |

## 21. Ejercicio de revisión y soluciones razonadas

1. **¿Se debe aumentar el offset cuando HTTP falla?** No: el servidor podría no haber recibido el lote; un ACK exitoso/duplicado de esa secuencia es el punto de commit. Si se perdió el ACK tras commit remoto, reintentar los mismos bytes.
2. **¿Qué sucede si .1 cambia de inode antes de acabar?** HOLD: preservar el archivo y buscar evidencia de pérdida; un nuevo archivo no equivale a continuidad.
3. **¿Se puede guardar el mensaje completo para más investigación?** No desde este curso; se requiere una decisión explícita de finalidad, minimización, retención y acceso. Un repositorio público jamás es un almacén de evidencias.
4. **¿Por qué no cerrar un caso por 10 minutos de silencio?** Silencio puede ser falta de fuente. En local la cobertura no está acreditada; unknown es el resultado correcto.
5. **¿Qué ocurre con una alerta local y posterior simulación?** La procedencia se fija por generación y la política no permite cierre clear de modo distinto; separar activo y no usar rotación para mezclar fuentes.
6. **¿Los eventos del ejemplo son incidentes reales de terceros?** No; son registros de aula de formato nativo y una respuesta de API propia. No confundir compatibilidad de parser con despliegue nativo verificado.
7. **¿Qué impacto tiene el límite 2.000?** Capacidad en filas y tiempo no son lo mismo: si el caudal es alto, la cuota poda antes del plazo de 24 h. Revisar gap y usar archivo privado autorizado.
8. **¿Qué objetivo tendría un benchmark?** Caudal sostenido y pico con oráculo, p95 de lag e integridad bajo reinicio; medir desde productor, no sólo API. Debe correr en fixtures, no infraestructura de clientes.

## 22. Referencias primarias y alcance

Consultadas para contrastar campos y comportamiento, no copiadas como implementación; perfiles propios parciales. Fechas de consulta editorial: 27-12-2026. Confirmar versión instalada en la VM antes de usar.

- [systemd.journal-fields, versión 251](https://www.freedesktop.org/software/systemd/man/251/systemd.journal-fields.html): semántica de campos y reloj de journal.
- [journalctl, versión 247](https://www.freedesktop.org/software/systemd/man/247/journalctl.html): exportación JSON, cursor nativo.
- [RFC 5424 (marzo 2009)](https://www.rfc-editor.org/rfc/rfc5424): formato Syslog estructurado.
- [Nginx ngx_http_log_module](https://nginx.org/en/docs/http/ngx_http_log_module.html): log_format, escape=json, access_log.
- [PostgreSQL 16, Error Reporting and Logging](https://www.postgresql.org/docs/16/runtime-config-logging.html): campos de jsonlog, logging_collector, configuración.
- [PostgreSQL 16, Error Codes](https://www.postgresql.org/docs/16/errcodes-appendix.html): SQLSTATE.
- [Docker Engine events](https://docs.docker.com/reference/cli/docker/system/events/): acciones, formato y alcance.
- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html): selección de eventos, exclusión de secretos, protección de logs.
- [NIST SP 800-92, 2006](https://csrc.nist.gov/pubs/sp/800/92/final): planificación de log management.

**Resultado:** aplicación de aula con lectura real de archivos propios y proyección de seis perfiles, no un agente desplegado en servidores existentes. Ensayos nativos de productores, PostgreSQL, navegador, worker continuo, alta disponibilidad, carga y aceptación independiente siguen pendientes. Ver [registro de pruebas](../registro-pruebas.md).
