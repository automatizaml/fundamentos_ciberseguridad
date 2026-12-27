# LAB32 v2.0 · Ingeniería de capacidad, resiliencia y aceptación visual

**27-12-2026 · Cuatro jobs de aceptación CI PASS; gate de producción HOLD.** Continuación del [runbook 17](17-siem-v1.9-staging.md). No requiere cambio de esquema (SQLite 8, PostgreSQL 9) ni protocolo de agentes. Todo ensayo se realiza con identidades, organizaciones, activos y eventos ficticios en recursos propios descartables; no se usan VPS reales ni credenciales productivas.

## 1. Objetivos y límites de esta etapa

Un SIEM de clase empresarial debe preservar la evidencia bajo carga, recuperar operación tras fallos y hacer observable su degradación, sin sacrificar separación de clientes. Una respuesta HTTP exitosa no demuestra que una alerta se haya generado: recepción duradera, indexación, evaluación, investigación y notificación son hechos distintos. Una cola temporal es normal; una cola que crece de manera indefinida, no. La capacidad máxima es la tasa de llegada sostenible que mantiene la latencia, calidad, aislamiento y presupuesto de errores acordados, no el máximo instantáneo que acepta un socket.

En esta versión se implementan y verifican: pool PG acotado por rol, limpieza de sesión entre usos, rechazo explícito de saturación, carga controlada real sobre SQLite y PostgreSQL nativo, caída controlada de DB con alerta entregada al Alertmanager interno, recuperación explícita y aceptación visual Chromium. No se afirma HA, SLA, almacenamiento inmutable externo, PITR ni almacenamiento de millones de filas sostenidas. La carga directa del motor y el ensayo completo HTTPS son dos pruebas distintas. El inventario de dependencias, SBOM relacional/imagenes, firmas digest y el escaneo de CVE como gate de release siguen pendientes de evidencia específica de esta versión.

## 2. Arquitectura, planos y presupuesto

```mermaid
flowchart LR
  AG[Agentes / navegador sintéticos] -->|HTTPS loopback| NG[Nginx]
  NG --> API[API FastAPI]
  API --> PA[Pool runtime: máximo 4]
  PA --> PG[(PG 17 / esquema 9)]
  W[Worker paralelo: máximo 4] --> PW[Pool worker: máximo 4]
  PW --> PG
  W --> S[Snapshot privado]
  S --> X[Exporter]
  P[Prometheus] -->|Scrape| X
  P -->|Scrape agregado| API
  P -->|Alertas| AM[Alertmanager interno]
  G[Grafana] --> P
```

Ocho servicios; cotas Compose totales 2.656 MiB (incluyendo 128 MiB de Alertmanager). No equivalen a medición de RSS ni a requisito mínimo de host. Mantener presupuesto adicional para sistema, cache de disco, compilación/actualización de imágenes, respaldos y crecimiento. Una instancia de API y una de worker tienen una cota conjunta de ocho conexiones de pool, no ocho más por solicitud. Con A réplicas API, W workers y M conexiones de migración/administración, el máximo reservado debe calcularse como 4A + 4W + M más el margen explícito para monitoreo, operaciones y otros consumidores. No elevar max_connections arbitrariamente: cada backend consume recursos, y saturar disco o CPU con demasiadas consultas paralelas puede reducir rendimiento.

El pool es local por proceso y por rol; no usar la misma credencial ni el mismo pool para administradores, API y worker. RLS se activa dentro de transacciones con las reglas ya descritas en [capítulo 21](../21-postgres-rls.md). No protege ante un adversario con ejecución SQL arbitraria bajo una credencial autorizada a recorrer todos los tenants. Nginx termina TLS para el cliente; las redes Compose internas no son cifrado PG. La prueba usa nombre de host/IP privada fijados y perfil explícito, no DSN remoto. El operador Docker es de alta confianza. No abrir puertos a Internet.

## 3. Pool de conexiones explicado desde la transacción

### 3.1 El problema de abrir y cerrar

En una conexión directa, el proceso cliente negocia con PostgreSQL, autentica, configura el backend, ejecuta la operación y lo libera. Si una aplicación hace cientos de operaciones breves, esta preparación puede consumir una parte importante de la duración total. Un pool mantiene una cantidad limitada de backends disponibles; un solicitante toma temporalmente uno, completa su unidad transaccional y lo devuelve. Si los cuatro están ocupados, una solicitud espera de manera acotada.

En [db_pool.py](../app/db_pool.py) se usa psycopg_pool, no un pool artesanal. El constructor dispone de mínimo 1, máximo parametrizable entre 1 y 8, espera por defecto de 2 s, máximo 8 solicitudes esperando, verificación al adquirir, expiración de ociosidad de 60 s y vida máxima de 600 s. Conexiones no saludables vuelven al mecanismo de reposición de la biblioteca. El arranque tiene espera de 15 s; los parámetros de sesión incluyen statement_timeout=5000 ms y lock_timeout=3000 ms. Estas son políticas de aula, no valores universales.

### 3.2 Qué sucede al devolver la conexión

El contrato usa un contexto transaccional: se hace COMMIT al completar sin error, ROLLBACK cuando se propaga una excepción. La devolución del backend no debe transportar estado accidental del cliente anterior, especialmente en una aplicación multitenant. Además de confiar en el scoping de cada transacción, el callback de reset usa autocommit temporal y DISCARD ALL; repone search_path explícito y timeouts. DISCARD ALL no puede ejecutarse dentro de una transacción. La preparación automática de statements se desactiva para que el cache del cliente no conserve referencias a statements que la sesión del servidor descartó.

El fragmento conceptual que vale la pena estudiar es:

```python
with pool.connection() as raw:
    # El código de servicio define tenant dentro de la transacción.
    # El contexto confirma o revierte, no reintenta por su cuenta.
    yield Connection(raw, True)
# El pool limpia la sesión antes de otro préstamo.
```

En PG nativo se verificó reutilización del mismo backend, limpieza de GUC/sesión, search_path y timeouts restaurados, liberación de lock de sesión, rollback y rechazo por espera agotada. Limpiar sólo una variable sería insuficiente: existen locks de sesión, tablas temporales, roles, caches y otras formas de estado. DISCARD ALL tiene un costo medible; jamás omitirlo únicamente para mejorar un gráfico.

Un error de conexión al hacer COMMIT puede dejar resultado ambiguo: el servidor quizás confirmó y se perdió la respuesta. No se puede reintentar una transacción genérica sin duplicar sus efectos. La solución de recepción es conservar lote y misma identidad de replay, consultar/reintentar por el protocolo idempotente, y confirmar el estado. El pool traduce indisponibilidad a error cerrado; la API devuelve 503 con Retry-After: 2, sin emitir DSN, tokens o información de driver. No todos los consumidores son idempotentes: diseñar cada operación lateral (correo, webhook, archivo) con su propio contrato.

### 3.3 Modelo cuantitativo

La ley de Little vincula concurrencia promedio, tasa de operaciones y duración promedio: L = lambda × W, bajo estabilidad de la cola y una población observada consistente. Ejemplo didáctico: 100 operaciones/s con ocupación media de backend de 20 ms implican unas 2 operaciones simultáneas en promedio. Cuatro conexiones dan margen, pero no garantizan p99. Si la ocupación crece a 80 ms, se necesitan 8 backends en promedio y el mismo pool de cuatro se saturaría. No sustituir W media por p95 sin declarar que se trata de otra aproximación. La ocupación del backend no es idéntica al tiempo de ACK de una solicitud.

Dimensionar midiendo llegada, tiempo de ocupación, número de espera, error por espera, IOPS y presión de CPU. Un pool lleno con cola constante puede indicar consultas lentas, locks, índices deficientes, CPU limitada o saturación del almacenamiento. Más conexiones no solucionan ninguna de estas causas por sí mismas.

## 4. Experimento de capacidad reproducible

[performance.py](../app/performance.py) contiene tres perfiles cerrados de dos organizaciones; cuatro hilos de ingestión y tres eventos por lote. Cada cuarta ola contiene replay del lote sin crear nuevas filas. Los perfiles son:

| Perfil | Activos por organización | Olas | Lotes únicos | Replays | Filas |
|---|---:|---:|---:|---:|---:|
| smoke | 2 | 4 | 16 | 4 | 48 |
| medium | 8 | 32 | 512 | 128 | 1.536 |
| standard | 12 | 48 | 1.152 | 288 | 3.456 |

Se drena entre ventanas; límite permanente de 128 pendientes por tenant y 2.000 filas retenidas por tenant no se relaja. El perfil standard llega a 48 pendientes por tenant. Se usa reloj lógico para secuencias y cuotas, y reloj monotónico para medir latencia. El oráculo verifica recuentos por tenant, MAC de cada fila, replay, cola vacía y, en PG, RLS nativo. No aprovechar la prueba para superar controles, disparar tráfico a terceros o cargar datos reales.

Definiciones: p95 es percentil empírico de latencia de recepción (milisegundos); ACK/s divide lotes únicos por tiempo de fase de recepción que incluye reenvíos; filas/s de drenaje divide filas indexadas por duración acumulada de drenaje. No sumar directamente velocidades ni compararlas como métricas de la misma etapa. La duración total incluye verificación final, no sólo ingestión. El benchmark no incluye serialización HTTPS, espera real de agente, costo de red remota o latencia de alertas.

### 4.1 Evidencia real del 27-12-2026

Ejecución local: Python 3.12.16, SQLite 3.55, perfiles 48/1.536/3.456 filas. Standard local: 840,64 lotes/s, 3.425,18 filas/s de drenaje, p95 19,361 ms, tiempo total 2,5831 s. El CI en runners Ubuntu independientes produjo los siguientes resultados; no comparar como hardware controlado.

| Indicador | SQLite CI | PostgreSQL 17 directo CI | PostgreSQL 17 pool CI |
|---|---:|---:|---:|
| Filas indexadas / MAC verificadas | 3.456 / 3.456 | 3.456 / 3.456 | 3.456 / 3.456 |
| Lotes únicos / reenvíos | 1.152 / 288 | 1.152 / 288 | 1.152 / 288 |
| Pico cola por tenant | 48 | 48 | 48 |
| Pendientes finales | 0 | 0 | 0 |
| ACK p50 (ms) | 0,917 | 21,280 | 10,348 |
| ACK p95 (ms) | 36,357 | 30,242 | 15,923 |
| ACK p99 (ms) | 81,464 | 35,618 | 25,783 |
| ACK/s | 364,41 | 173,42 | 357,23 |
| Filas/s durante drenaje | 1.885,63 | 408,50 | 595,02 |
| Ingestión (s) | 3,1613 | 6,6430 | 3,2248 |
| Drenaje (s) | 1,8328 | 8,4602 | 5,8082 |
| Total (s) | 5,2801 | 18,1553 | 9,8462 |
| Consulta overview p95 (ms) | 3,516 | 27,053 | 17,445 |
| RLS SQL comprobada | no aplica | sí | sí |

PG driver 3.3.11, pool 3.3.4. El pool API creó 4 conexiones físicas, atendió 1.593 solicitudes de conexión y encoló 1.012; worker creó 2, atendió 217 y encoló 73; errores de conexión/solicitud reportados cero durante la carga. Una solicitud de conexión no equivale a un lote: hay varias transacciones internas. El cociente de ACK/s pool/directo observado es 2,06; no atribuir todo el cambio al pool porque son runners distintos, una corrida por modo y no se controló variabilidad. Para comprobar causalidad: repeticiones alternadas en misma VM, warmup, recursos idénticos, carga fija y una captura de percentiles por repetición; nunca seleccionar sólo el mejor resultado.

### 4.2 Capacidad y retención que aún deben probarse

Ejemplo de dimensionamiento, no resultado: 50 EPS sostenidos × 86.400 s = 4.320.000 eventos/día. Si el tamaño efectivo fuera 600 bytes/evento incluyendo los índices, serían 2,592 GB/día (decimal), 77,76 GB para 30 días, sin WAL, backups, réplicas ni overhead extra. Medir distribución real del peso de fila, índices, registros de idempotencia, casos y actividad WAL; no confundir tamaño bruto del JSON con ocupación de almacenamiento. Con llegada de 500 EPS y capacidad de servicio 600 EPS, una interrupción de 10 min genera 300.000 eventos que tardarían 3.000 s en salir del backlog si la llegada continúa a 500 EPS. Si llegada >= servicio no hay recuperación estable. Estas cifras ilustran planificación futura: las cuotas actuales del fixture impiden este ensayo.

Arquitectura a evaluar: hot para análisis interactivo y casos, warm para consulta menos frecuente, cold cifrado/archivado con catálogo y manifiesto verificable; las referencias al caso deben sobrevivir a transición, y la eliminación legítima debe verificarse contra política. Particionar por UTC no reemplaza índice selectivo por tenant/tiempo, mantenimiento de metadatos, retención ni gestión de prueba legal. No se implementa archivado externo ni almacenamiento inmutable. Las siguientes pruebas deben medir payloads y cardinalidades heterogéneas, ráfagas, carga sostenida y mezcla de consulta/ingestión, efectos de checkpoints y autovacuum, recuperación y espacio, sin cambiar cuotas silenciosamente.

## 5. Fallo real y observabilidad

El ensayo `resilience` sólo opera sobre el proyecto Compose privado que creó el orquestador. Se registra cardinalidad, se detiene DB deliberadamente, y se exige que /ready responda 503 y /live 200. Readiness significa aptitud para servir; liveness, proceso vivo. Reiniciar la API por falta de DB puede agravar el incidente. El exporter puede seguir disponible sirviendo una métrica de frescura 0: ausencia de señal nueva no es una constatación de seguridad. Prometheus evalúa la regla Lab32SiemWorkerSnapshotStale con ventana `for: 30s`, y se comprueba que el Alertmanager interno recibió la alerta. La ruta es deliberadamente un receptor local sin envío exterior. El ensayo extrae código/booleanos, no logs de credenciales.

| Resultado nativo CI | Medición |
|---|---|
| Readiness 503 durante caída | sí |
| Liveness 200 durante caída | sí |
| Regla stale en estado firing | sí |
| Alertmanager recibió evento | sí |
| Caída intencional (hasta instrucción de recuperar) | 65,720 s |
| Desde instrucción de recuperar hasta nueva prueba exitosa | 15,326 s |
| Intervalo completo observado | 81,047 s |
| Filas previas antes / tras recuperar | 202 / 202 |
| Nuevo smoke HTTPS | 8 filas, 8 MAC verificadas, cero pendientes |
| Failover automático / entrega exterior | no / no |

El recuento preservado no demuestra por sí solo igualdad fila a fila ni un RPO contractual; el smoke comprueba integridad de las nuevas filas. El intervalo completo incluye espera deliberada para constatar alerta; no es un RTO de producción. El RTO debe empezar en una condición definida de interrupción y terminar en recuperación funcional validada. El RPO exige probar qué compromisos de evidencia estaban confirmados y qué estado realmente se restaura. Restore de v1.9 es una réplica aislada, no recuperación point-in-time de un clúster HA.

Alerta adicional Lab32ApiPoolWait detecta espera sostenida durante 30 s a partir de métricas permitidas del pool. Esta regla se configuró, no se demostró que disparara bajo carga sostenida. No registrar identificador de tenant, endpoint de alta cardinalidad, token, DSN o contenido original. Las métricas permiten observar salud agregada; los permisos y el diagnóstico SOC mantienen el detalle por organización.

### 5.1 Interpretación y respuesta

| Señal | Hipótesis | Siguiente verificación de operador |
|---|---|---|
| requests_waiting > 0 + latencia creciente | ocupación/contención | pool disponible, latencia DB, consulta y lock |
| up=0 | exporter o scrape inaccesible | ruta de monitor, estado del servicio |
| snapshot_fresh=0 y up=1 | worker no publica datos nuevos | estado worker, salud DB, reloj |
| /live 200, /ready 503 | dependencia degradada | conexión DB, no reiniciar por reflejo |
| errores de recepción y crecimiento de spool | backpressure | replay idéntico, preservación de cursor |
| cola baja, latencia de alertas alta | evaluación o entrega lenta | regla, evaluación, recepción interna |

Evitar respuesta automatizada destructiva: detener o reiniciar sólo recursos propios bajo procedimiento, nunca por inferencia de incidente. El caso y la evidencia se conservan. Una métrica de cero no garantiza que todos los agentes estén enviando datos.

## 6. Frontend: aceptación visual de navegador real

El CI instala Playwright 1.62.0 y ejecuta Chromium 151.0.7922.34 contra HTTPS del fixture. Se valida primero la cadena TLS de CA propia y el navegador confía sólo en la clave pública fijada de ese certificado efímero. Se bloquea toda solicitud fuera del origen autorizado de la aplicación. No se aplica ignore_https_errors global ni se prueba un dominio externo. Ocho contratos aprobados:

- COOKIE_FLAGS: cookie con atributos de seguridad exigidos.
- COOKIE_NOT_SCRIPT_VISIBLE: script no puede leer cookie HttpOnly.
- SIEM_EVENT_HMAC_RENDERED: evento visible, detalle e indicador criptográfico.
- SOC_CASE_RENDERED: existe el caso correlacionado en el frontend.
- MOBILE_NO_PAGE_OVERFLOW: viewport móvil de prueba sin desborde horizontal de página.
- READER_RESTRICTED: cuenta lectora no recibe las acciones restringidas verificadas.
- NO_JS_ERRORS: sin error JS de página observado durante el trayecto.
- NO_EXTERNAL_PAGE_REQUESTS: sin solicitudes de página a terceros.

El render real de frontend no equivale a auditoría de accesibilidad, prueba Safari/WebKit, evaluación WCAG ni verificación visual de cada panel Grafana. No se persistieron capturas ni sesiones. Mantener datos sintéticos; jamás relajar TLS de un navegador personal para reproducir el ensayo.

## 7. Talleres y catálogo de comandos

Sólo VM descartable autorizada Linux, usuario sin root, Docker local e instalación revisada. Revisar el [procedimiento v1.9](17-siem-v1.9-staging.md) para requisitos, versiones, puertos, secretos y preflight. Las instrucciones son dentro de `modulos/32-proyecto-integrador`. No apuntar a un ambiente anterior con registros útiles. Los límites de etapa hold conservan los recursos para diagnóstico; no borrar volúmenes ni matar servicios compartidos.

### Taller A · Carga escalonada SQLite

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --require-hashes --only-binary=:all: -r requirements-tooling.txt
python -m pip install -r requirements-test.txt -r requirements-postgres.txt
python -m app.performance --help
python -m app.performance --profile smoke
python -m app.performance --profile medium
python -m app.performance --profile standard
python -m unittest discover -s tests -p test_performance.py -v
python -m unittest discover -s tests -q
python -m compileall -q app tests
node --check app/web_static/app.js
```

Cada prueba usa SQLite temporal nueva. Entregable: comparar p50/p95/p99, ACK/s, cola máxima y MAC. Explicar por qué tres veces más filas no implica tres veces más tiempo y qué costo queda excluido. Falla ante cola final no vacía, cualquier duplicado o MAC inválida. No inferir capacidad HTTPS del resultado.

### Taller B · PostgreSQL directo vs pool

Iniciar una VM nueva para cada modo (los puertos loopback son fijos). El perfil de carga consume el fixture, lo marca HOLD y no permite operarlo como stack de servicio. Las pruebas de carga y resiliencia no deben compartir datos.

```bash
python -m app.staging preflight
python -m app.staging --help
python -m app.staging prepare --authorized-disposable-linux-vm
python -m app.staging bootstrap --authorized-disposable-linux-vm
# VM A únicamente:
python -m app.staging performance --mode direct --profile standard --authorized-disposable-linux-vm
# VM B únicamente, después de preparar/bootstrap su propio fixture:
# python -m app.staging performance --mode pool --profile standard --authorized-disposable-linux-vm
python -m app.staging status --authorized-disposable-linux-vm
python -m app.staging stop --authorized-disposable-linux-vm
```

Entregable: recuentos, seis contratos pool, métricas de espera y tiempos por modo. Plantear cómo reproducir A/B alternado varias veces con mismo hardware, sin cambiar rol, límites o tamaño de lote. No conservar dumps de credenciales ni exportar logs crudos a un informe.

### Taller C · Resiliencia y navegador

En **tercera VM descartable**, instalar dependencias, etapa nueva y ejecutar:

```bash
python -m app.staging prepare --authorized-disposable-linux-vm
python -m app.staging bootstrap --authorized-disposable-linux-vm
python -m app.staging native --authorized-disposable-linux-vm
python -m app.staging restore-check --authorized-disposable-linux-vm
python -m app.staging up --authorized-disposable-linux-vm
python -m app.staging verify --authorized-disposable-linux-vm
python -m app.staging smoke --authorized-disposable-linux-vm
python -m app.staging resilience --authorized-disposable-linux-vm
python -m pip install playwright==1.62.0
python -m playwright install chromium
python -m app.staging browser --authorized-disposable-linux-vm
python -m app.staging status --authorized-disposable-linux-vm
python -m app.staging stop --authorized-disposable-linux-vm
```

Comprobar cada respuesta JSON, no continuar tras HOLD. Los instaladores de dependencias/browsers requieren autorización de descargas. No ejecutar en CI self-hosted compartido ni red de producción. No editar `stage.json` para forzar aprobación. Si falla, preservar evidencia agregada y corregir en un fixture nuevo, sin alterar secretos ni manipular reglas para que parezca exitoso. El comando stop detiene únicamente recursos propios y conserva los volúmenes.

## 8. Evidencia, aprobación y ruta de madurez

[Run 52169061355](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52169061355), código validado en commit 1abdf15cb5f1365dba41a22b74a8339edfe75932, Ubuntu 24.04. Cuatro jobs PASS: regression 161319595426 (294 tests en 104,268 s y HTTPS local real), performance (direct) 161319595870, performance (pool) 161319595775 y resilience 161319595785. Regresión local 294 tests en 78,403 s. El ensayo local de procesos independientes en CI retuvo 112 filas/MAC, dos tenants, 32 casos, 16 reenvíos, cero pendientes, caída real de hijo worker y restore cifrado en cuarentena. Compose hizo bootstrap esquema 9, aceptación nativa 64 lotes/194 filas, restore aislado, A/B independiente, smoke TLS y browser.

| Puerta | Estado |
|---|---|
| Regresión local y CI, PG nativo y permisos | PASS |
| Carga controlada y pool, replay e integridad | PASS |
| Caída controlada, alerta y recuperación, navegador | PASS |
| Carga sostenida y retención extensa con concurrencia de consultas | HOLD |
| HA, réplica, failover automático, PITR y pruebas periódicas | HOLD |
| TLS interno y gestión externa de secretos/claves | HOLD |
| Cadena de suministro, SBOM completa, CVE y artefactos firmados | HOLD |
| Test real de entrega exterior, cobertura efectiva y fuentes productivas | HOLD |
| Prueba multibrowser, accesibilidad y auditoría independiente | HOLD |
| Aprobación de dueño de riesgo y controles operativos | HOLD |

No afirmar superioridad frente a otros SIEM sin mediciones comparables de calidad, costo y carga. No sustituir la evaluación de riesgo por una suite verde. Los resultados están limitados a imagen, condiciones y versión del ensayo; dependencias todavía resueltas por rango y tags, no un build inmutable. No se publica ni despliega un SaaS real. Siguiente prioridad: supply-chain reproducible y escaneo gobernado, cargas prolongadas y almacenamiento por niveles, backup continuo y recuperación PITR, observabilidad de extremo a extremo con SLO medibles y pruebas de aislamiento independientes.

## 9. Referencias técnicas

- [PostgreSQL: DISCARD](https://www.postgresql.org/docs/17/sql-discard.html).
- [Psycopg: Connection pools](https://www.psycopg.org/psycopg3/docs/advanced/pool.html).
- [Prometheus: alerting rules](https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/).
- [Playwright Python: documentación](https://playwright.dev/python/docs/intro).
- [Código de ejecución](../app/staging.py), [contratos](../tests/test_performance.py), [registro](../registro-pruebas.md), [workflow](../../../.github/workflows/lab32-v20.yml).
