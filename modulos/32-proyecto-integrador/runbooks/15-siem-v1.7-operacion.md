# Runbook 15 · SIEM autónomo, supervisión y recuperación · LAB32 v1.7

> Versión histórica v1.7. El desarrollo v1.8 conserva SQLite v8 y añade candidato PostgreSQL v9, exporter independiente y escala. Véase [runbook 16](16-siem-v1.8-escala.md); PG sigue sin aceptación nativa.

**Ámbito:** laboratorio funcional en VM Linux propia, aislada, autorizada, sin privilegios y con datos ficticios. No es un SIEM listo para producción; no instala servicios ni conecta VPS productivos. Gate **HOLD**. Prerrequisitos: [SOC](12-soc-v1.4.md), [SIEM](13-siem-v1.5.md), [lector de exportaciones](14-siem-v1.6-recoleccion.md), módulos 21, 24 y 26.

## 1. Objetivo pedagógico

Un SIEM no es sólo un buscador de eventos: debe seguir funcionando aunque ningún analista tenga abierto el navegador. Antes los lotes se aceptaban por HTTPS, pero exigían procesamiento explícito para ser indexados y correlacionados. Ahora hay dos procesos autónomos e independientes: emisor continuo y worker central; y un tercer componente conceptual, el supervisor, que consulta el progreso. Aprende a distinguir durabilidad del ACK, visibilidad en índice, frescura de observación y seguridad. Reproduce concurrencia, caída abrupta, backoff y reanudación. Mide capacidad sin extrapolar un ensayo a un servicio comercial.

## 2. Arquitectura

~~~mermaid
flowchart LR
  subgraph Equipo autorizado
    A[Exportaciones privadas] --> B[Colector periódico]
    B --> C[Outbox local durable]
  end
  C -->|HTTPS autenticado| D[API]
  D --> E[Cola durable]
  E -. ACK .-> C
  subgraph Servidor SQLite de aula
    E --> F[Worker periódico]
    F --> G[Índice y reporte HMAC]
    F --> H[Correlación SIEM y evaluación SOC]
    F --> I[Programación por tenant]
  end
  G --> J[Dashboard y explorador]
  H --> J
  I --> J
~~~

El cliente almacena el lote pendiente antes de enviar. El receptor confirma cuando la cola durable ha aceptado la identidad, generación, secuencia y cuerpo del lote. El worker confirma a nivel SQL cuando índice, correlación, evidencias, estado de cola y supervisión se completan. No confundir ACK con caso abierto. El plano de datos no contiene instrucciones remotas, shell, ejecución de comandos, remediación ni lectura arbitraria ordenada por el servidor. El agente sólo lee exportaciones explícitas propias bajo nombres fijos, sin privilegios.

## 3. Tres relojes y dos demoras

| Marca | Quien la declara | Uso |
|---|---|---|
| observed | Formato normalizado | Instante atribuido a la actividad |
| received | API | Aceptación de lote |
| indexed | Worker o procesamiento manual | Visibilidad |
| last_success | Worker | Última vuelta exitosa |
| next_due | Worker | Próxima oportunidad |

Para un evento cuya observación no está en el futuro, retraso de entrega = received − observed; procesamiento = indexed − received. Un lote antiguo puede llegar ahora sin representar una medición actual. Por eso la edad del informe es el máximo entre cero, edad de recepción y edad de observación del checkpoint. No rejuvenecer cobertura por replay tardío. Un checkpoint más de 30 segundos en el futuro se considera inconsistente. El reloj retrocedido del servidor no habilita ejecución; duración de ciclo usa reloj monotónico, no reloj de calendario. Una marca temporal de origen tampoco acredita que el evento realmente sucedió.

## 4. Lote v2: progreso cuantificable

El contrato v1 sigue compatible con spool existente. Un cuerpo pendiente v1 se reenvía idéntico, sin transformar antes de determinar su identidad. La primera lectura nueva produce schema_version 2, modo local_vm, eventos e informes. El emisor sintético sigue usando v1.

| Campo | Contrato |
|---|---|
| source | linux, nginx, postgres, application, docker |
| state | drained, backlog, partial, not_sampled |
| seen | Líneas completas examinadas, 0–128 |
| ignored | Fuera del catálogo, 0–128 |
| invalid | Líneas completas inválidas, 0–128 |
| remaining_bytes | 0–2.000.000.000, null si no examinada |
| rotations | 0 o 1 transición coordinada |

Seis perfiles de exportación representan cinco familias: journald y Syslog son alternativas excluyentes para Linux. Uno a cinco informes únicos y exactamente un checkpoint por lote v2. Si una fuente indica 18 leídas, 6 ignoradas y 2 inválidas, deben existir exactamente 10 observaciones normalizadas de esa fuente. Se rechaza incongruencia. Si hay inválidas, collector_gap lleva el total acotado a 100. No es estimación de todos los registros perdidos, sólo errores en líneas examinadas.

Un final parcial no se cuenta como inválido: podría completarse después. El cursor no confirma bytes de esa línea. Los bytes pendientes representan el snapshot examinado, no escrituras futuras ni cantidad de eventos. Drained exige cero bytes restantes; not_sampled, contadores cero y bytes desconocidos. Si se agota presupuesto, se informa not_sampled en vez de omitir silenciosamente la fuente. Sin texto original, rutas arbitrarias ni nuevos identificadores personales.

## 5. Declaración de progreso no es atestación

Supón que el agente lee 25 líneas, 20 rutinarias, cinco relevantes, cero inválidas, 2.400 bytes pendientes. Backlog es correcto aun si ninguna regla coincide: falta información. Drained significa que la fuente declarada agotó el snapshot, no prueba cobertura de todos los productores. Un productor puede dejar de escribir, ser manipulado o cambiar su ubicación. La lista configurada no es necesariamente el inventario esperado. coverage_certified permanece false. No se cierran casos por progreso.

El informe se autentica mediante HMAC que liga activo, generación, secuencia, recepción, observación y cuerpo; se guarda junto al índice en la misma transacción. Sólo la generación vigente puede renovar reporte y una secuencia anterior no reemplaza una posterior. Una MAC protege coherencia con clave local, no veracidad, no repudio ni completitud; por sí sola no detecta truncado consistente de toda la base.

## 6. Diseño del ciclo transaccional

Cada vuelta enumera tenants de aula (máximo 100) y concede un tick por tenant. El tick procesa hasta ocho lotes; índice acotado a 2.000 filas y cuota de cola 128 entradas por tenant. No hay buffer ilimitado. Cada tenant tiene una transacción independiente de escritura; no se mantiene el bloqueo entre tenants ni durante esperas.

~~~python
# Pseudocódigo didáctico: ver app/siem_worker.py para ejecución
with transaccion_escritura():
    verificar_gate_y_tenant()
    estado = cargar_programacion()
    if reloj_en_retroceso() or not esta_vencido(estado):
        return
    savepoint("work_cycle")
    try:
        tick_siem()
        barrido_soc()
    except Exception:
        rollback_to("work_cycle")
        release("work_cycle")
        persistir_fallo_y_backoff()
    else:
        release("work_cycle")
        persistir_exito_y_proximo_vencimiento()
~~~

RELEASE elimina el punto de regreso, pero no confirma independientemente la transacción exterior. Si falla el SOC después de indexar, se revierten índice, cola, casos, evidencias, pruning e informes; la transacción exterior puede guardar diagnóstico y backoff. Si el motor falla al hacer rollback/commit o el disco no está disponible tampoco se promete guardar diagnóstico. Etiquetas de fallo cerradas integrity o processing, sin mensajes de origen ni secreto. Integrity exige investigar evidencia, no recalcular MAC sobre contenido desconocido. Scheduling es observabilidad operativa, no auditoría criptográfica inmutable.

## 7. Exclusión: claim, lock, lease y fencing

Supón A y B leyendo la lista de tenants. Si ambos consultan vencimiento fuera de transacción, pueden competir. SQLite usa BEGIN IMMEDIATE, toma lock antes de consultar programación. A completa y actualiza next_due; B relee al obtener lock y encuentra que no corresponde otro ciclo. No es un ciclo por proceso, sino uno por vencimiento. Si el proceso cae antes del commit, los cambios no confirmados se revierten y el lock se libera por el motor. No existe lease persistente huérfano que expirar; nunca borrar journal ni WAL para liberar lock.

Un lease distribuido sería distinto: owner, expiración, token de fencing creciente y control para impedir que un dueño antiguo confirme después de uno nuevo. FOR UPDATE SKIP LOCKED no resuelve por sí solo efectos externos, equidad o reanudación. PostgreSQL requiere diseño de rol específico, contexto RLS por tenant, pruebas de pool y abortos. El worker actual rechaza ese backend. SQLite sólo admite un escritor simultáneo; más workers no implican más throughput. El orden es determinista y concede una oportunidad por tenant; en contención SQLITE_BUSY/LOCKED registra busy y continúa. No garantiza latencia ni equidad estricta bajo lock sostenido. Tick manual mantiene los contratos SQL, pero no cambia programación autónoma.

## 8. Schedule persistente y backoff

| Resultado | Próxima oportunidad |
|---|---|
| Éxito con pendientes | 2 s desde fin de ciclo |
| Éxito sin pendientes | 10 s |
| Fallo 1 | 5 s |
| Fallos 2–5 | 10, 20, 40, 80 s |
| Fallo 6 o más | 120 s |
| Lock ocupado | Próxima vuelta disponible |
| Reloj retrocedido | Esperar coherencia |

Reiniciar no borra backoff. Éxito reinicia failure_streak a cero y mantiene acumulados. Una vuelta sondea cada segundo sin espera activa. Worker stale si se superan 30 s desde next_due, no de last_success: un backoff de 120 s es intencional. Recent no es ping ni prueba que PID siga vivo. En SIGTERM/SIGINT el proceso acaba intento activo y se detiene; caída abrupta se distingue de parada ordenada. No dormir dentro de la transacción.

## 9. Emisor continuo

Cadencia de éxito 5,5 s; ante fallos reintentables backoff exponencial con jitter, límite 60 s. Conserva bytes pendientes, identidad, cursor y secuencia. Ante ACK perdido, replay exacto y respuesta duplicate. Se valida ACK antes de confirmar cursor.

| Error | Conducta | Acción |
|---|---|---|
| TRANSPORT_FAILURE | Reintento | Verificar CA, hora, endpoint; no desactivar TLS |
| HTTP 429 | Reintento | Examinar cuota, velocidad y retención |
| HTTP 500/502/503/504 | Reintento | Revisar API, gate, almacenamiento |
| AGENT_BUSY | Reintento | Buscar proceso propio concurrente |
| 401/403 | HOLD | Revisar credencial y alta |
| 409 | HOLD | Verificar secuencia/binding, no resetear estado |
| 422 | HOLD | Revisar versión, contrato y reloj |
| ACK/cursor/estado inválido | HOLD | Preservar spool, no editar offsets |

No eliminar datos para que un lote pase. Si se cambia inode, token o conjunto de fuentes, el estado ligado a la identidad anterior no se reutiliza automáticamente; revisar procedimiento de alta. No compartir token, claves o spool en issues.

## 10. Interpretar panel sin falsas garantías

La vista SIEM presenta resumen de worker, colectores y progreso por fuente, manteniendo separación de tenant y roles existentes. El informe indexado puede ser anterior al último lote recibido.

| Estado colector | Interpretación |
|---|---|
| inactive | Activo deshabilitado |
| awaiting | Sin stream de generación activa |
| clock | Marcas temporales inconsistentes |
| stale | Último lote hace más de 120 s |
| held | Lote retenido de generación vigente |
| pending | Trabajo por indexar |
| synthetic | Declaración de simulación |
| unreported | Reporte ausente, secuencia distinta o edad >120 s |
| degraded | Fuente parcial, inválida, backlog o no examinada |
| declared_drained | Fuentes declaradas agotadas sin inválidos |

El orden es intencional: si hay trabajo pendiente, no mostrar drained antiguo como estado actual. Un lote v1 no trae informe v2. La señal local permanece unknown sin cobertura certificada. Worker: not_started, clock, stale, backoff, recent. El estado manual no debe confundirse con prueba de autonomía.

## 11. Migración y continuidad a esquema 8

Las tablas nuevas son siem_runtime (una fila por tenant creada al primer ciclo) y siem_collector_report (último reporte por activo). No altera material HMAC histórico. Migrar con API, colectores y worker **detenidos**, backup cifrado verificado y prueba de restauración en cuarentena según [runbook 04](04-backup-restore.md). No ejecutar init sobre instancia existente.

~~~bash
RUTA=".lab32"
python -m app.cli --dir "$RUTA" audit
# Después de respaldo verificado y parada completa
python -m app.cli --dir "$RUTA" migrate
python -m app.cli --dir "$RUTA" migrate
python -m app.cli --dir "$RUTA" audit
~~~

Segunda migración idempotente. Nuevas instalaciones inicializan v8. No degradar editando schema_migrations. Restaurar candidato separado en cuarentena borra programación e informes volátiles y conserva índice; no reutilizar frescura antigua para declarar recuperación. Worker rechaza cuarentena. Separar RPO de evidencias, progreso y objetivo de servicio. PostgreSQL 15/16 son candidatos API/RLS; rol app lectura de runtime, acceso tenant al reporte, sin worker distribuido. No elevar privilegios para pasar un contrato.

## 12. Práctica A · Autonomía HTTPS

Preparar instancia y CA conforme al runbook 01; crear activo ficticio, token privado y exportación propia conforme al 14. Tres terminales con venv, Linux no root. AGENT_TOKEN_FILE es la ruta a archivo privado, no el secreto.

~~~bash
# Terminal 1
python -m uvicorn app.api:factory --factory --host 127.0.0.1 --port 9443 --ssl-certfile .lab32-tls/server.pem --ssl-keyfile .lab32-tls/server-key.pem --no-access-log --no-proxy-headers --limit-concurrency 32
~~~

~~~bash
# Terminal 2
python -m app.siem_worker --dir .lab32 --authorized-isolated-linux-vm --continuous
~~~

~~~bash
# Terminal 3: los directorios privados deben prepararse como en runbook 14
python -m app.agent_logs --authorized-isolated-linux-vm --continuous \
  --input-dir .lab32/exports --state-dir .lab32/collector-state \
  --source application.jsonl --token-file "$AGENT_TOKEN_FILE" --ca .lab32-tls/ca.pem
~~~

Equivalente probado con CA efímera y Uvicorn propio:

~~~bash
python -m unittest tests.test_web_loopback.WebTLS.test_autonomous_worker_https -v
~~~

Cinco eventos de aplicación de aula y checkpoint; se verifican seis filas y un caso SOC sin pulsar Procesar cola. No ejecuta JavaScript. En recorrido manual observar sólo dashboard, parar colector con Ctrl-C y esperar envejecimiento; ausencia de lotes no cierra caso. Detener worker con Ctrl-C, comprobar último estado. Registrar tiempos. El render manual de navegador queda pendiente.

## 13. Práctica B · Atomicidad bajo caída y competencia

~~~bash
python -m unittest tests.test_siem_worker -v
python -m unittest tests.test_siem_worker.Worker.test_process_crash_during_transaction_replays_once -v
~~~

El test usa instancia temporal e hijo propio que termina deliberadamente dentro de transacción (exit 42 esperado). No mata procesos ajenos. Verificar (1) lote pendiente antes de crash, (2) después, sin índice parcial ni lote terminado, (3) ciclo nuevo lo indexa una sola vez. Comparar excepción ordinaria: rollback a SAVEPOINT y backoff persistente. En crash no hay oportunidad de guardar fallo; scheduling puede quedar viejo. No promete efecto exactamente una vez fuera de SQLite. Revisar también competencia de cuatro hilos, aislamiento de excepción por tenant, reintentos HTTP, HMAC alterada, retraso de reporte, migración y SIGTERM. Anotar qué condición prueba cada aserción.

## 14. Práctica C · Medición reproducible

~~~bash
python -m app.siem_bench --help
python -m app.siem_bench --batches-per-tenant 1
python -m app.siem_bench --batches-per-tenant 16
python -m app.siem_bench --batches-per-tenant 64
~~~

Dos tenants temporales, tres filas sintéticas/lote, reloj fixture avanza sin dormir, ocho lotes/tick. Corrida editorial 64/tenant: 128 lotes, 384 filas, ocho vueltas, cero pendientes, ingreso 0,066 s, indexación 0,0453 s (8.474,6 filas/s durante intervalo medido). No mide TLS, esperas, escritor concurrente, espacio sostenido, PG, p99 ni producción.

En operación real el máximo teórico simple con backlog y duración de tick despreciable sería 8 lotes/2 s = 4 lotes/s por tenant, sin locks ni otros tenants. Si tasa de llegada λ > tasa de servicio μ, backlog crece aproximadamente (λ − μ)Δt hasta capacidad. Presión luego pasa a exportaciones del colector; no hay retención ilimitada. Medir 1, 16, 64 lotes; tres repeticiones, dispersión, CPU/disco y versiones; no extrapolar tasa por segundos del día. Separar tiempo de ingreso, tiempo hasta visibilidad y throughput sostenido. No inundar red.

## 15. Métricas y objetivos operativos propuestos (no SLA)

| Indicador | Lectura |
|---|---|
| Lag recepción→índice p50/p95/p99 | Distribuir por fuente/tenant |
| Pendientes y edad del más viejo | Detectar saturación incluso con ingreso alto |
| Último intento y último éxito | Separar backoff de ausencia |
| Fuentes sin informe fresco | Denominador: inventario esperado, no sólo reportado |
| Invalid/seen | Si seen=0 no inventar porcentaje |
| Disponibilidad externa de proceso | No inferirla de registros pasados |
| Casos sin decisión | Separar simulación, telemetría y seguridad |

Worker emite resumen agregado de éxitos, fallos, ocupado, eventos y casos sin secretos ni identificadores tenant. Panel autenticado da detalle. Los contadores SQL no sustituyen monitor independiente. Proponer alerta operacional si pasa next_due+30 s, collector >120 s, backlog aumenta durante varias ventanas o informe degraded/held. Validar carga y responsables antes de SLA.

## 16. Operación endurecida y systemd (candidato)

No se instaló systemd ni Compose. Cuenta no root, directorio de instancia 0700, base y claves 0600, sin enlaces múltiples, origen y spool separados, CA verificada. Worker necesita escritura en base y directorio (journal/WAL/locks), API y worker comparten exactamente misma instancia. Agente no debe leer claves centrales ni secretos humanos.

Para futura unidad systemd revisar User, Group, WorkingDirectory, UMask=0077, ExecStart con rutas absolutas propias, NoNewPrivileges, ProtectSystem=strict con ReadWritePaths específicos, PrivateTmp, RestrictAddressFamilies y límites de reinicio. Worker no necesita acceso remoto; colector usa TLS loopback. Directivas no instaladas ni probadas. Probar SIGTERM, timeout, credenciales fuera de argumentos y permisos. Restart=on-failure debe respetar HOLD, no reiniciar en tormenta ante un fallo permanente. No ampliar permisos a /var/log ni Docker socket.

## 17. Diagnóstico

| Hallazgo | Verificar | Decisión |
|---|---|---|
| Cola crece, not_started | Instancia, esquema, PID propio | Arranque controlado sólo si gate |
| Worker stale | next_due, disco, PID | Incidente operacional, conservar cola |
| Backoff/integrity | Evidencia y auditoría | HOLD, copia verificada; sin editar MAC |
| Unreported | Secuencia de informe vs lote, versión/reloj | Verificar indexación |
| Pending/held | Generación, cola, retención | No saltar secuencia |
| Partial | Línea incompleta | Esperar productor, no truncar |
| Invalid | Perfil generado | Reproducir con fixture |
| Clock | UTC y sincronización | No ampliar ventana para ocultarlo |
| Disco lleno | Capacidad y archivos SQLite | Parar nuevos ensayos, recuperar |
| Cuarentena | Gate y evidencias | No ejecutar worker |

Cierre normal: cesar generación, decidir si drenar cola aceptada, detener emisor, worker y API, preservar archivos. Ante incidente preservar y escalar; no insistir en procesar información desconocida. No publicar exportaciones.

## 18. Anexo: comandos de referencia

E = ejecutado/cubierto en fixture; R = referencia no ejecutada aquí; C = candidato. Ruta de ejemplo .lab32, verificar propietario, identidad, consentimiento, backup antes de cambiar estado.

~~~bash
# E: pruebas y sintaxis
python -m unittest discover -s tests -v
python -m unittest tests.test_siem_worker -v
python -m unittest tests.test_log_collection -v
python -m unittest tests.test_siem -v
python -m unittest tests.test_web_loopback.WebTLS.test_autonomous_worker_https -v
python -m unittest tests.test_siem_worker.Worker.test_process_crash_during_transaction_replays_once -v
python -m unittest tests.test_siem_worker.Worker.test_subprocess_continuous_and_sigterm -v
python -m compileall -q app tests
node --check app/web_static/app.js
python -m app.siem_bench --batches-per-tenant 64
# R: ayuda y diagnóstico sin secretos
python -m app.siem_worker --help
python -m app.agent_logs --help
python -m app.siem_bench --help
python --version
python -c 'import sqlite3; print(sqlite3.sqlite_version)'
id -u
umask
stat -c '%a %U %h' .lab32/lab.db
df -h .lab32
date -u
timedatectl status
ss -ltn
curl --cacert .lab32-tls/ca.pem https://127.0.0.1:9443/ready
# R: operaciones de aula, algunos contratos E
python -m app.siem_worker --dir .lab32 --authorized-isolated-linux-vm --once
python -m app.siem_worker --dir .lab32 --authorized-isolated-linux-vm --continuous
python -m app.cli --dir .lab32 audit
python -m app.cli --dir .lab32 siem-tick
python -m app.cli --dir .lab32 soc-sweep
python -m app.cli --dir .lab32 siem-export lab-a review.json
python -m app.cli --dir .lab32 siem-verify review.json
# C: sólo base y rol fixture según runbook 03
psql -f infra/postgres/15-v8-siem-runtime.sql
psql -f infra/postgres/16-v8-runtime-contract.sql
# C: unidad propia futura no suministrada
systemd-analyze verify /ruta/unidad-propia.service
# R: checkout de revisión
git diff --check
git status --short
~~~

No ejecutar curl -k, deshabilitar RLS, cambiar permisos indiscriminadamente, borrar journal/WAL o actualizar secuencias a mano.

## 19. Evidencia y gate

250 pruebas aprobadas en 78,853 s: 226 previas + 24 nuevas (23 en test_siem_worker.py y una HTTPS real). Regresión focalizada 24 en 8,163 s. Ver [registro](../registro-pruebas.md). JS comprobado sintácticamente, Python compilado. No se ejecutó navegador por falta de Chromium.

| Puerta | Estado |
|---|---|
| SQLite, migración, lote v1/v2, recuperación | PASS local |
| HTTPS autónomo, caso SOC, SIGTERM | PASS local |
| Exclusión, rollback y crash, equidad acotada | PASS local |
| Reporte HMAC y supervisor de fuente | PASS local |
| Render web, accesibilidad y Safari | PENDIENTE |
| Productores nativos bajo carga/rotación | PENDIENTE |
| PostgreSQL RLS, pool, worker distribuido | PENDIENTE |
| systemd, Compose, Nginx | PENDIENTE |
| Métricas independientes, HA, retención prolongada | PENDIENTE |
| Revisión independiente de seguridad/privacidad | PENDIENTE |

General **HOLD**. 250 tests no prueban ausencia de vulnerabilidades ni superioridad frente a otros SIEM. Próximo desafío: worker PostgreSQL propio, roles y exclusión validados, métricas externas, almacén y retención sostenidos. Antes de conectar VPS: identidad robusta, control de enrolamiento, inventario de fuentes, red aislada, cuotas, retención y revisión de privacidad. No agregar remediación automática sin autorización granular y decisión humana.

Referencias primarias: [SQLite transactions](https://www.sqlite.org/lang_transaction.html), [SQLite savepoints](https://www.sqlite.org/lang_savepoint.html), [systemd.service](https://www.freedesktop.org/software/systemd/man/257/systemd.service.html).

Código: [worker](../app/siem_worker.py), [salud](../app/siem_health.py), [modelo](../app/siem_model.py), [lector](../app/log_reader.py), [emisor](../app/agent_logs.py), [benchmark](../app/siem_bench.py), [tests](../tests/test_siem_worker.py).
