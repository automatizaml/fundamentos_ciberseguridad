# Runbook 16 · SIEM de escala empresarial: PostgreSQL, concurrencia, particiones y observabilidad

**LAB32 v1.8 — candidato a staging, no producción.** La rama SQLite conserva esquema 8 y funcionamiento de aula. El backend PostgreSQL 17 se amplía a esquema 9: migración temporal del índice, registro de identidad global, rol worker separado, claims transaccionales y ejecución concurrente entre tenants. El código y los contratos están implementados; PostgreSQL, psycopg, Docker, Prometheus y Grafana **no estaban disponibles** en el entorno editorial. Por tanto, las pruebas unitarias de coordinación PG son mocks explícitos, los SQL y la aceptación PG real quedan pendientes y no se afirma rendimiento ni seguridad nativos. El exporter HTTP independiente y los ensayos de escala SQLite sí fueron ejecutados. Gate **HOLD**.

## 1. Problema y objetivos medibles

El objetivo no consiste en sustituir SQLite porque PostgreSQL sea más conocido, sino en eliminar una frontera física: dos escritores SQLite no pueden confirmar simultáneamente transacciones independientes en una misma base. En una plataforma para varios clientes, una ráfaga de un tenant puede retrasar a los demás. Debemos separar el almacenamiento, la exclusión de trabajo, la retención y la observabilidad; preservar identidad de un evento y evidencias, aunque el almacenamiento se distribuya físicamente en tablas distintas.

Al finalizar puedes explicar y practicar:
- Cómo un lock transaccional por organización permite paralelismo entre organizaciones sin duplicar un ciclo de la misma organización.
- Cómo RLS, privilegios por columna, identidad de servicio y contexto de transacción se complementan; por qué ninguno basta solo.
- Cómo particionar eventos por día sin perder las restricciones de unicidad global.
- Cómo migrar datos con igualdad exacta de filas y rollback si la transformación no conserva evidencias.
- Cómo diferenciar worker activo, exporter activo, trabajo completado, contención y fuente sin cobertura.
- Cómo diseñar un experimento de throughput y latencia, y leer su resultado sin extrapolar a producción.

Prerrequisitos: [runbook 15](15-siem-v1.7-operacion.md), módulos 18, 21, 24 y 26. Todas las prácticas tienen datos inventados y VM propia aislada, no acceso a Firmatraza, Deepquery, Odoo, Softland o servidores reales.

## 2. Arquitectura y fronteras de confianza

~~~mermaid
flowchart TD
  A[Colector de exportaciones autorizadas] -->|HTTPS loopback| B[API LAB32]
  B --> Q[Cola por tenant]
  Q --> W1[Worker rol limitado 1]
  Q --> W2[Worker rol limitado 2]
  W1 --> L[Claim transaccional por tenant]
  W2 --> L
  L --> I[Índice particionado día UTC]
  I --> K[Registro de identidad global]
  L --> C[SOC y evidencia HMAC]
  L --> R[Programación por tenant]
  W1 --> M1[Snapshot privado 1]
  W2 --> M2[Snapshot privado 2]
  M1 --> E[Exporter independiente /metrics]
  M2 --> E2[Exporter 2]
  E --> P[Prometheus candidato]
  E2 --> P
  P --> G[Grafana candidato]
  I --> B
  C --> B
~~~

La API mantiene el contrato HTTP y el frontend v1.7: no conoce el número de procesos que atiende la cola. El worker reclama una empresa, realiza indexación, correlación y registro de estado únicamente en la misma transacción; no ejecuta comandos remotos ni integra acciones externas dentro de ella. El registro de métricas no contiene eventos originales, rutas, tokens, usuarios o etiquetas de tenants. El host Python de aula usa loopback 127.0.0.1:55432 para PostgreSQL. No se admite DSN arbitrario; el agente no conecta al motor. Los procesos pueden multiplicarse sólo sobre **un mismo clúster candidato**. No hay replicación ni HA multi-clúster.

## 3. Concurrencia física y lógica

Un motor relacional puede admitir escrituras en filas diferentes sin que eso haga correcto un algoritmo concurrente. En este producto, la identidad de evento se genera mediante un cursor monotónico por tenant; el SOC agrupa casos por activo y regla; la auditoría tiene un eslabón anterior por tenant. Dos escritores que sólo bloquearan un lote podrían competir por cursor, SIG o hash anterior. La unidad de exclusión debe abarcar todos los efectos, no sólo la fila de cola.

| Unidad de exclusión | Consecuencia |
|---|---|
| Base SQLite | Un escritor, modelo simple y comprobado |
| Tenant en PostgreSQL | Distintos tenants pueden avanzar en paralelo; mismo tenant serializado |
| Lote aislado | No basta para cursor, auditoría y consolidación SOC |
| Lease fuera de la transacción | Requiere vencimiento, fencing, recuperación y protocolo externo |
| Lock de proceso local | No coordina instancias distintas |

El worker candidato usa el mismo espacio de claves de la API: hashtextextended de la cadena "tenant:" más ID, semilla cero, y pg_try_advisory_xact_lock. Es un lock cooperativo: todo escritor que cambie estado compartido debe respetar esta convención. API y tick manual toman pg_advisory_xact_lock bloqueante en Connection.tenant(write=True). El worker usa intento no bloqueante y devuelve busy si existe dueño. La colisión improbable del hash serializaría dos tenants, no debe perder registros ni conceder acceso ahorrando RLS. La toma de lock no autentica, autoriza ni valida tenant.

### Línea temporal de dos procesos

~~~text
A: BEGIN | RLS A | lock A = true | índice + SOC + runtime | COMMIT
B: BEGIN | RLS A | lock A = false | COMMIT sin indexación
C: BEGIN | RLS B | lock B = true | índice + SOC + runtime | COMMIT
~~~

A y C pueden escribir en paralelo en un motor PostgreSQL real, sujeto a bloqueos internos, páginas, disco y otros recursos. Una vez que A confirma el estado, otro A puede obtener el lock pero relee next_due y no ejecuta otro tick prematuramente. Si A desaparece sin commit, los efectos no confirmados son revertidos por el motor, liberando el lock; no hay lease separado que esperar. Esto requiere validación nativa con procesos reales, no sólo hilos de Python. La aceptación opt-in incluida reproduce el escenario.

El dispatcher usa hasta ocho conexiones de trabajo de manera concurrente por proceso y lotes de hasta ese tamaño de tenants. Primero enumera con una conexión separada, que cierra antes de despachar. Una vuelta atiende cada tenant a lo sumo una vez (máximo 100 del laboratorio); una cola caliente no monopoliza todos los ticks. Ante parada no se envían nuevos grupos, se dejan terminar las transacciones ya iniciadas. Los locks de escritura no cubren el tiempo de sueño ni la emisión hacia observabilidad.

## 4. Rol de máquina: mínimos privilegios y RLS

Se crea lab32_worker (NOLOGIN) y un login lab32_worker_runtime separado. No pertenece a lab32_app, lab32_seed ni lab32_owner; el código rechaza también afiliaciones adicionales y atributos superuser, BypassRLS, CreateRole, CreateDB, Replication. Verifica sesión efectiva y versión del esquema. Rechaza permisos directos inesperados sobre documentos, credenciales y gate de restauración. La comprobación es defensa complementaria, no auditoría exhaustiva de todos los grants presentes y futuros.

| Tabla o grupo | Worker permitido | No necesita |
|---|---|---|
| tenants, system_state, schema_migrations | Leer inventario, gate y versión | Cambiar gate, crear tenant, migrar |
| assets, agent_samples, soc_policy | Leer para evaluación | Modificar configuración |
| agent_credentials | Leer tenant, asset, generation, last_seq, last_received | token_hash, cambiar credencial |
| siem_stream | Leer | Insertar stream o cambiar secuencia |
| siem_queue | Leer, retener por integridad, consumir | Encolar |
| siem_events, siem_event_keys | Leer, insertar, eliminar por retención | Editar eventos |
| siem_stats, siem_runtime, siem_collector_report | Leer y actualizar progreso | Cambiar configuración humana |
| audit | Leer tenant, seq, hash; insertar eslabón | Edición o borrado |
| SOC | Leer, crear caso, actualizar señales/evidencia, escribir timeline | Cambiar responsable o workflow existente |
| users, sessions, docs, versions, intents, MFA | Ninguno | Acceso a RRHH, documentos, sesiones |

En la transacción se establece el GUC lab32.tenant local, equivalente a SET LOCAL. Las políticas worker_guard exigen que la fila pertenezca al contexto. Un contexto ausente o vacío niega filas protegidas. El rol no recibe excepción de autenticación global que tiene la API para resolver digest de agente antes de conocer tenant. No se heredan privilegios de API. Se mantiene FORCE ROW LEVEL SECURITY para las tablas protegidas y los hijos de partición; se revocan permisos directos a hojas. Los grants de tabla siguen siendo necesarios: RLS no revoca obligaciones/privilegios DDL.

**Límite crucial:** el worker recorre tenants en virtud de su rol de servicio. Puede seleccionar un GUC distinto por transacción. Si un actor logra ejecutar SQL arbitrario con esa credencial, puede cambiar contexto y afectar varios tenants; RLS no convierte una credencial confiable de procesamiento global en identidad aislada de un cliente. Para producto comercial deben evaluarse roles de worker por ámbito, mediación de asignaciones, pools saneados, rotación, autenticación, red, pruebas negativas y aislamiento físico para clientes de mayor riesgo.

### Claves separadas

WorkerService sólo carga una clave audit de 32 bytes, necesaria para preservar HMAC del índice, reportes y timeline existentes. No recibe claves de cifrado de documentos, limiter de agentes, backup ni ledger. pg_prepare worker extrae material audit de un keyring privado por acto explícito del operador y genera un archivo exclusivo, no imprime valores. Esta clave puede producir MAC de evidencias: **compromiso del worker afecta integridad**; no equivale a una clave por tenant o por propósito completamente separada. En una futura transición separar dominios de claves y preservar compatibilidad de verificación y rotación; no regenerar audit a ciegas. Aunque un ensayo local usa un mismo UID, en staging probar cuentas distintas y permisos reales.

## 5. Particionamiento temporal y claves globales

En PG el índice siem_events se convierte en padre RANGE(received), donde received es segundo Unix asignado por la API en el momento de aceptación. Particionamos por recepción y no observación: un agente podría reportar una fecha histórica o cambiada, y el índice de retención/búsqueda se basa en recepción. Las hojas son días UTC, límites semiabiertos: [00:00 UTC, siguiente 00:00 UTC). Evita días de 23/25 horas de cambios de horario local. La visualización traduce la hora cuando corresponda.

El día de migración se crea horizonte desde 2 días atrás hasta 14 días adelante y hoja default. Default recibe registros fuera de los límites, conserva continuidad y evita que una fila válida falle sólo por carencia de partición. Es una reserva, no almacenamiento infinito: revisar y ampliar horizonte offline. Un registro con received exactamente en el final del día cae en el siguiente día.

### El problema de unicidad

Una restricción UNIQUE en una tabla particionada debe incluir la clave de partición para que el motor garantice unicidad mediante índices locales. Si se convirtiera simplemente la PK antigua (tenant,event_no) en (tenant,event_no,received), podrían coexistir el mismo evento 17 de una empresa recibido a las 23:59 y el evento 17 a las 00:01: son distintos según la nueva clave, pero duplicados semánticamente. También pueden duplicarse asset,generation,batch_seq,offset_no entre días. No queremos resolverlo utilizando sólo la disciplina del código de aplicación.

Solución candidata: siem_event_keys no particionada y estrecha. PK (tenant,event_no), UNIQUE (tenant,asset,generation,batch_seq,offset_no), y restricción única completa referenciada por la FK del índice. Un trigger BEFORE INSERT, invoker, agrega la identidad. La FK obliga a que identidad, origen, secuencia y received coincidan. PK del índice incluye received. Dos filas con igual event_no en otra partición chocan con PK del registro; dos filas con distinta numeración pero misma identidad de lote chocan con UNIQUE natural. La inserción de índice y registro se confirma o revierte junto con cola y SOC. El trigger AFTER DELETE elimina la identidad cuando se poda individualmente una fila. El registro es metadata de **eventos retenidos**; no garantiza deduplicación histórica infinita. El cursor monotónico y la secuencia de agente siguen impidiendo replay aceptado por contrato; no resetearlos.

~~~mermaid
flowchart LR
 A[INSERT evento en padre] --> B[BEFORE INSERT invoker]
 B --> K[(Registro global)]
 K --> C{Unicidad}
 C -->|Conflicto| F[Rollback]
 C -->|Correcto| D[FK al registro]
 D --> P[(Hoja del día UTC)]
 P --> E[Commit junto a cola y SOC]
~~~

Dropping/detaching una partición no ejecuta un DELETE por fila. Por eso no se automatiza DROP de hojas no vacías: dejaría identidades huérfanas o evidencias sin referencia. En v1.8 la poda conserva las políticas por fila de v1.7, 24h y 2.000 registros retenidos/tenant. Mantener límite enseña invariantes; **no** es retención masiva. Para escala real diseñar operación transaccional de archivo/expurgo de claves y de particiones, copias independientes, hold legal, estado del cursor y validación de igualdad. Los triggers añaden escritura/indexación: medir amplificación frente a beneficios de pruning. La tabla pequeña global también será cuello a gran volumen; no prometer escalado ilimitado.

## 6. Migración PostgreSQL v8→v9

SQL 17 usa una única transacción de DDL, exige v8 exacta y gate LAB_READY. Debe ejecutarse en ventana exclusiva con copia nativa y restore independiente probado. El administrador crea rol NOLOGIN y opera como dueño para migración; el acceso de owner a tabla histórica se habilita transitoriamente únicamente en esa transacción, tras lock exclusivo. Renombra tabla vieja, crea padre, registro, hojas, índices y triggers. Copia columnas explícitas, incluida tag sin recálculo. Compara recuentos y ambos sentidos de EXCEPT ALL, valida claves/FK, y sólo entonces elimina tabla anterior, concede permisos y fuerza RLS. Al fallar, toda la transacción se revierte. No dejar la aplicación conectada durante esa ventana ni confiar en rollback SQL como único respaldo; una migración confirmada es irreversible sin restauración o migración inversa probada.

SQLite permanece en 8; no convertir archivo de SQLite con scripts PG. assert_schema distingue backend: la API PG exige 9, SQLite 8. Los contratos PG de versiones antiguas aceptan 9; el trigger mantiene compatibilidad de las inserciones anteriores. Nunca modificar manualmente schema_migrations ni ejecutar dos veces una migración de roles. No se hizo dump/restore nativo en entorno editorial.

### Mantenimiento de particiones (candidato)

SQL 20 amplía próximos 14 días, bloqueando el padre; verifica esquema y gate. Si una hoja del horizonte existe, comprueba que pertenece al padre. Si faltan hojas e intervalos correspondientes contienen filas en default, aborta sin mover ni borrar; investigar en ventana offline y planificar migración explícita. Default exige revisión del propietario mediante procedimiento controlado, no dar lectura directa a runtime. No hay daemon de mantenimiento ni borrado automático. Registrar horizonte UTC y revisar diariamente en staging. Para eliminar una hoja vacía futura, demostrar que intervalo expiró, no hay referencias ni necesidad de investigación y validar backup. No usar DROP por fecha como sustituto de política de custodia.

## 7. Conexiones y presupuesto de recursos

Una instancia worker usa de una a ocho conexiones simultáneas, un grupo por vuelta, una conexión breve para enumeración. Dos instancias con paralelismo 4 pueden consumir hasta ocho conexiones de trabajo, más API, diagnóstico, migración y otros servicios. El adaptador abre y cierra conexión por transacción, no reutiliza pool aún. Los timeouts actuales son connect 5s, statement 5s, lock 3s; ajuste basado en medición, no incremento indiscriminado. Para una hipótesis de empresa de 50 tenants activos:

- Capacidad de cola: 128 lotes por tenant; tope 6.400 lotes si todos saturan.
- Índice de aula: 100.000 filas retenidas como máximo nominal para 50 tenants; la retención real puede ser menor por edad/cuota.
- Si cada tenant requiere en promedio dos segundos por tick, 8 hilos tienen límite teórico 4 ticks/s antes de overhead/contención. No es tasa de eventos; multiplicar por eventos por tick sólo si se mide distribución de lotes.
- Con 50 tenants, una vuelta completa requiere al menos 7 grupos con 8 hilos; si cada grupo tarda dos segundos, ~14 s, superando la cadencia deseada de 2 s para backlog.

Capacidad depende de latencia disco, WAL, índices, longitud de correlación, casos abiertos, vacuum, conexiones y límites CPU/memoria. Al sumar workers el lock por tenant sigue serializando esa organización; escalar un solo tenant requeriría particionar también la operación de cursor y detección con consistencia. No es lo mismo paralelismo intertenant que particionamiento intra-tenant o HA.

## 8. Plan de almacenamiento y retención

Calcular con distribución de bytes observada, no asumir que 1 evento equivale a 1 KB. Ejemplo didáctico: 100 eventos/s × 86.400 s = 8.640.000/día; si fila+índices+registro promedian 600 bytes (supuesto a medir), ≈5,184 GB/día decimal antes de WAL, backup, crecimiento y réplicas. 30 días ≈155,52 GB sin margen. Agregar overhead medido, snapshot, retención de backup, IO y reservar espacio de emergencia. La escritura del registro añade un segundo conjunto de índices; el tamaño real se obtiene con pg_relation_size / pg_total_relation_size por partición. La cuota del aula de 2.000 filas impide sostener el ejemplo; primero cambiar y validar algoritmo de ventanas, búsquedas, exportación acotada, eliminación y política de PI.

Retención debe definirse por propósito: detección operativa, investigación activa, incidentes con preservación aprobada y eliminación ordinaria. No guardar todo indefinidamente. Las fuentes minimizan texto antes de enviar, no habilitan recuperación de lo que no se recolectó. Mantener inventario, segregación, política de acceso, custodia y respaldos con límite.

## 9. Exporter independiente: monitorizar el monitor

Worker escribe snapshot JSON privado, reemplazo atómico y fsync del archivo/directorio; el writer mantiene flock exclusivo por directorio. Cada vuelta suma estados conocidos, sin etiquetas de tenant, error libre ni datos originales. Un segundo proceso no puede publicar en el mismo directorio: se usarán un directorio y puerto propios por instancia. Reiniciar reinicia los contadores locales; los de siem_runtime siguen persistidos. Es observabilidad de proceso, no un registro inmutable.

Exporter independiente HTTP local, puerto 9464–9471, sólo /metrics. Lee el snapshot protegido y compara reloj. Si worker cae, el exporter puede seguir disponible y devolver snapshot_fresh=0 cuando pasan 30 s o fecha futura. Snapshot corrupto/ausente produce valid=0 y fresh=0; no emite un contador inventado. Si exporter cae, Prometheus verá up=0. Un snapshot fresco significa que el worker completó una vuelta, no que todos los tenants, agentes o fuentes estén bien; incluso una vuelta busy puede estar fresca.

| Métrica | Tipo | Significado |
|---|---|---|
| lab32_siem_snapshot_valid | gauge | 1 si forma válida |
| lab32_siem_snapshot_fresh | gauge | 1 si edad 0 a 30 s |
| lab32_siem_snapshot_timestamp_seconds | gauge | Epoch última vuelta |
| lab32_siem_snapshot_age_seconds | gauge | Edad actual, negativa indica incoherencia |
| lab32_siem_worker_rounds_total | counter | Vueltas de este proceso |
| lab32_siem_worker_results_total{result=...} | counter | ok, failed, busy, clock, not_due |
| lab32_siem_worker_events_total | counter | Filas indexadas por proceso |
| lab32_siem_worker_cases_opened_total | counter | Casos abiertos por proceso |

Prometheus interpreta contadores con reinicios mediante rate/increase; no sumar dos scrapes del mismo proceso como si fueran independientes. No crear labels de identidad ilimitada, documentos, IP, activos, tenant, regla arbitraria. Grafana se prepara con seis paneles: disponibilidad, frescura, edad, tasa de resultados, filas y casos. Configuración YAML y JSON revisada sintácticamente, no se ejecutó PromQL/promtool ni render Grafana. No hay notificación externa.

## 10. Práctica A · Exporter real en SQLite

Instancia ficticia en VM propia y venv según runbook 01/15. Crear directorio privado separado antes de crear procesos, no usar ruta de claves ni spool:
~~~bash
mkdir -m 700 .lab32-metrics
python -m app.siem_worker --dir .lab32 --authorized-isolated-linux-vm --continuous --metrics-dir .lab32-metrics
~~~
Otra terminal:
~~~bash
python -m app.siem_metrics --dir .lab32-metrics --port 9464 --authorized-isolated-linux-vm
curl http://127.0.0.1:9464/metrics
~~~
Detener sólo worker con Ctrl-C; esperar 31 segundos sin detener exporter, volver a consultar. Esperado: HTTP 200 y snapshot_fresh 0, mientras el scrape responde. Si no existe snapshot, valid 0; si reloj futuro, fresh 0. No usar la URL fuera de la VM. El test HTTP real reprodujo avance de reloj inyectado, sin esperar 31 s de pared:
~~~bash
python -m unittest tests.test_siem_scale.Metrics -v
~~~

En host aislado, sólo si se dispone de ejecutables verificados (candidato):
~~~bash
promtool check config infra/observabilidad/prometheus-siem.yml
promtool check rules infra/observabilidad/rules-siem.yml
prometheus --config.file=infra/observabilidad/prometheus-siem.yml --web.listen-address=127.0.0.1:9090 --storage.tsdb.path=.lab32-prom-data
~~~
Prometheus puede consultar exporter loopback porque ambos están en mismo host. Si se ejecutan en contenedores distintos, loopback no apunta al host; no abrir exporter a 0.0.0.0 para compensar. Requiere red privada, TLS/ACL y arquitectura distinta revisada. Importar grafana-siem.json eligiendo datasource Prometheus propia; no copiar contraseñas a JSON. Verificar alertas con caída real, reinicio de contador y reloj. Reglas de alerta candidatas: exporter caído, snapshot obsoleto, ciclos fallidos, reloj y contención. No confundir alertas operativas con ataques o cobertura.

## 11. Práctica B · Aceptación PostgreSQL nativa pendiente

Leer [runbook 03](03-postgres.md) con actualización v9 y revisar seguridad. Usar una VM Linux descartable sin datos, puerto loopback 55432, PostgreSQL 17 independiente, driver compatible y versión registrada. Preparar nuevo esquema desde scripts 00, 01, 03, 05, 07, 09, 11, 13, 15, 17. Crear logins de aplicación/seed/worker separados, contraseñas interactivas distintas. Seed exactamente lab-a y lab-b, seis usuarios ficticios, sin activos ni casos. Deshabilitar bootstrap. Obtener archivos privados:

~~~bash
python -m app.pg_prepare worker --keys .lab32/keys.json
psql -h 127.0.0.1 -p 55432 -U lab32_runtime -d lab32 -f infra/postgres/18-v9-scale-contract.sql
psql -h 127.0.0.1 -p 55432 -U lab32_worker_runtime -d lab32 -f infra/postgres/19-v9-worker-contract.sql
~~~

18 verifica hojas distintas, unicidades globales cruzando día, RLS de padre y registro, denegación directa a hojas, poda de clave; rollback. 19 verifica privilegios de worker, RLS con/sin contexto, runtime propio y cross-insert negativo; rollback. Ejecutar también contratos previos 02–16 según runbook 03. No simular resultado cambiando permisos ante fallo.

Prueba de integración nativa diseñada para una base nueva (modifica fixtures persistentes, no ejecutar si ya tiene activos):
~~~bash
python -m app.pg_siem_acceptance --authorized-disposable-linux-vm \
  --api-dsn-file .lab32-pg-host-dsn --worker-dsn-file .lab32-pg-worker-dsn \
  --key-file .lab32/keys.json --worker-key-file .lab32-pg-worker-audit.json \
  --credentials-file .lab32-credentials.json --batches-per-tenant 32
~~~
El script valida esquema y rol, exige dos tenants exactos sin activos, cola, índice, registros de identidad, runtime ni SOC. Crea dos activos propios, prepara 32 lotes por tenant con último lote auth_burst. La API toma lock de A; worker A debe devolver busy y B debe avanzar mientras A sigue bloqueado. Luego termina intencionalmente proceso hijo dentro del savepoint, no otro proceso. Se comprueba cero indexación parcial/registry/runtime en A y recuperación única con cuatro claims concurrentes. Ciclos paralelos vacían cola y validan HMAC de todos los eventos y evidencia SOC. Esperado: 194 filas, cero pendientes, caso por tenant, tres indicadores de aceptación true. El script imprime diagnóstico cerrado sin credenciales. No es HTTPS y no ejecuta JavaScript; requiere además prueba API/TLS real separada. **No fue ejecutado**; los números anteriores son oráculo esperado, no resultado. No repetir sobre el mismo fixture: crear base descartable nueva y registrar resultado.

Arranque candidato worker permanente:
~~~bash
mkdir -m 700 .lab32-pg-metrics
python -m app.pg_siem_worker --authorized-isolated-linux-vm \
  --dsn-file .lab32-pg-worker-dsn --audit-key-file .lab32-pg-worker-audit.json \
  --parallel 4 --continuous --metrics-dir .lab32-pg-metrics
~~~
Segundo worker en misma base con directorio separado, exporter diferente y presupuesto de conexiones. No compartir DSN de admin. Worker valida rol, endpoint y versión; no acepta root, DSN alternativo, host externo ni schema v8. No iniciar worker antes de pasar contratos. Configuración candidato no probada nativamente.

## 12. Práctica C · Pruebas escalonadas reproducibles

~~~bash
python -m app.siem_scale_bench --repeats 3
~~~
Cada corrida crea base temporal nueva, 1 agente por tenant de fixture, tres filas por lote; no usa sesiones humanas (enrolamiento directo sólo para benchmark), pero respeta contrato real de ingestión, cola, ciclo e HMAC de cada fila. Reloj ficticio avanza para no esperar intervalos; mide con perf_counter tiempo de ingestión, drenaje y distribución de ronda. Oráculo: filas por tenant exactas, HMAC válida y ninguna pendiente. Ronda incluye trabajo de todos los tenants de la vuelta. p95 de rondas es nearest-rank sobre pocas observaciones, no p95 de eventos ni del tráfico real.

Resultados editoriales, tres repeticiones por nivel:

| Tenants | Lotes/tenant | Filas/corrida | Drenaje en s (tres corridas) | Mediana filas/s drenaje | Pendientes |
|---:|---:|---:|---|---:|---:|
| 2 | 16 | 96 | 0,0096 / 0,0100 / 0,0093 | 10.009,7 | 0 |
| 4 | 64 | 768 | 0,0922 / 0,0903 / 0,0925 | 8.326,0 | 0 |
| 16 | 128 | 6.144 | 0,5646 / 0,5825 / 0,5707 | 10.765,7 | 0 |

En nivel alto se acumulan 2.048 lotes, justo 128 por tenant; 16 vueltas procesan 8 por tenant. No excede cuota, no incluye TLS, esperas, lectura de productores, almacenamiento remoto ni PostgreSQL. Las 9 corridas suman 21.024 filas, pero en bases distintas; no afirmar 21.024 filas simultáneas. Variabilidad del entorno y reloj artificial impiden extrapolar a VPS. Usar estos resultados como baseline, no comparativa de marcas ni capacidad contractual. El p95 de ronda en las tres corridas de nivel 16 fue 51,53 / 58,18 / 52,79 ms; observar cómo sube con número de empresas.

## 13. Anexo de comandos y consultas

Sólo VM fixture, roles autorizados. E: ejecutado o directamente cubierto; C: candidato sin motor; R: referencia. Consultas con cambios explícitos marcados; no ejecutar en clusters reales.

~~~bash
# E: verificación y ensayos locales
python -m unittest discover -s tests -v
python -m unittest tests.test_siem_scale -v
python -m unittest tests.test_siem_scale.PgContracts -v
python -m unittest tests.test_siem_scale.Metrics -v
python -m unittest tests.test_siem_worker -v
python -m app.siem_scale_bench --repeats 3
python -m compileall -q app tests
node --check app/web_static/app.js
python -m app.pg_siem_worker --help
python -m app.pg_siem_acceptance --help
python -m app.siem_metrics --help
# R: observación local
python --version
python -c 'import sqlite3; print(sqlite3.sqlite_version)'
id -u
df -h .
date -u
ss -ltn
curl http://127.0.0.1:9464/metrics
# C: verificación de dependencias
psql --version
python -c 'import psycopg; print(psycopg.__version__)'
docker compose version
promtool --version
grafana-server --version
# C: contratos rollback
psql -h 127.0.0.1 -p 55432 -U lab32_runtime -d lab32 -f infra/postgres/18-v9-scale-contract.sql
psql -h 127.0.0.1 -p 55432 -U lab32_worker_runtime -d lab32 -f infra/postgres/19-v9-worker-contract.sql
# C: validación de configuraciones Prometheus
promtool check config infra/observabilidad/prometheus-siem.yml
promtool check rules infra/observabilidad/rules-siem.yml
~~~

Consultas de diagnóstico PG candidato bajo rol autorizado (sin incluir credenciales ni consultas de usuarios reales):
~~~sql
SELECT version();
SELECT current_user, session_user;
SELECT version FROM lab32.schema_migrations ORDER BY version;
SELECT relname,relrowsecurity,relforcerowsecurity
  FROM pg_class WHERE relnamespace='lab32'::regnamespace
  AND relname IN ('siem_events','siem_event_keys','siem_runtime');
SELECT inhrelid::regclass FROM pg_inherits WHERE inhparent='lab32.siem_events'::regclass;
SELECT relid::regclass,pg_get_expr(relpartbound,relid) AS bounds
  FROM pg_partition_tree('lab32.siem_events') JOIN pg_class ON oid=relid
  WHERE isleaf;
SELECT relid::regclass,pg_total_relation_size(relid) AS bytes
  FROM pg_partition_tree('lab32.siem_events') WHERE isleaf;
SELECT locktype,mode,granted,count(*) FROM pg_locks WHERE locktype='advisory' GROUP BY 1,2,3;
SELECT state,count(*) FROM pg_stat_activity WHERE datname='lab32' GROUP BY state;
BEGIN;
SELECT set_config('lab32.tenant','lab-a',true);
EXPLAIN (COSTS ON) SELECT event_no FROM lab32.siem_events
 WHERE tenant='lab-a' AND received>=extract(epoch FROM now())::bigint-3600
 ORDER BY event_no DESC LIMIT 50;
SELECT count(*) FROM lab32.siem_event_keys WHERE tenant='lab-a';
SELECT count(*) FROM lab32.siem_events WHERE tenant='lab-a';
ROLLBACK;
~~~
EXPLAIN sin ANALYZE no ejecuta consulta; comprobar partition pruning con límites constantes/parametrizados y plan real de fixture. No leer directamente hojas con runtime ni deshabilitar RLS para obtener volumen cross-tenant. Consultas de mantenimiento sólo con administrador de laboratorio, backup y API/workers detenidos:
~~~bash
# Ejecutado sólo en laboratorio futuro: modificar esquema.
docker compose -f compose.yaml -f compose.postgres.yaml exec -T db psql -U postgres -d lab32 < infra/postgres/17-v9-siem-scale.sql
docker compose -f compose.yaml -f compose.postgres.yaml exec -T db psql -U postgres -d lab32 < infra/postgres/20-v9-partition-maintenance.sql
~~~
No ejecutar TRUNCATE o DROP automático de hojas; no manipular tabla de claves ni secuencias para pasar oráculo. Probar backup PostgreSQL nativo, restaurar candidato independiente, comprobar integridad y cuarentena. La herramienta de backup SQLite no aplica a PG.

## 14. Matriz de riesgo y respuesta

| Riesgo | Control implementado/candidato | Aceptación pendiente |
|---|---|---|
| Duplicado cruzando partición | Registro y FK global, trigger invoker | SQL 18 real y carga |
| Ingesta/worker en mismo tenant | Shared lock xact | Aceptación nativa de bloqueos |
| Crash entre índice y SOC | Savepoint y transacción | Crash de subprocess en PG real |
| Cliente accede datos de otro | RLS y grants | RLS/pool y pruebas independientes |
| Worker lee secretos humanos | Rol limitado y clave audit separada | Revisar role graph y permisos del host |
| Saturación de conexiones | Paralelismo acotado, timeouts | Pool, backpressure, carga sostenida |
| Default crece | Horizonte y guard de mantenimiento | Evacuación/rebalance y backup |
| Monitor sigue vivo, worker caído | Snapshot separado, frescura | Prometheus/Grafana reales |
| Worker tiene audit key | No comparte otras claves | Rotación, separación de dominios |
| Retención recorta evidencia | Cap, gap, no cierre automático | Hold legal y archivo de largo plazo |

## 15. Gate de lanzamiento

PASS local: regresión SQLite, mocks de dispatch/rol/DSN PG claramente identificados, HTTP exporter real, permisos y lock de snapshot, benchmark local escalonado, YAML/JSON parseo, Python/JS sintaxis. PENDIENTE: PostgreSQL 17/psycopg, todos los SQL 17–20, harness nativo, proveniencia nativa, migración respaldada/restauración, Prom/Grafana runtime, navegador, proxy/Compose, métricas p99, pool, límites de almacenamiento, continuidad/HA, revisión de seguridad independiente. Resultado **HOLD**.

Próxima etapa propuesta: ejecutar staging real reproducible sobre VM propia, medir primero 1/4/8 workers nativos con datos crecientes, revisar planes, locks, WAL y vacuums; luego cambiar límites del aula sólo si se demuestra preservación de reglas, evidencia, privacidad y retención, agregar pool explícito y SLO por tenant y fuente esperada. No afirmar superioridad frente a SIEM existente sin una comparación verificable.

Documentación primaria consultada: [PostgreSQL 17, particiones](https://www.postgresql.org/docs/17/ddl-partitioning.html), [RLS](https://www.postgresql.org/docs/17/ddl-rowsecurity.html), [locks administrativos](https://www.postgresql.org/docs/17/functions-admin.html), [Prometheus tipos de métricas](https://prometheus.io/docs/concepts/metric_types/).

Código: [worker PG](../app/pg_siem_worker.py), [aceptación nativa](../app/pg_siem_acceptance.py), [exporter](../app/siem_metrics.py), [escala](../app/siem_scale_bench.py), [pruebas](../tests/test_siem_scale.py), [migración](../infra/postgres/17-v9-siem-scale.sql).

**Continuación:** [v1.9 · staging, recuperación y aceptación](17-siem-v1.9-staging.md).
