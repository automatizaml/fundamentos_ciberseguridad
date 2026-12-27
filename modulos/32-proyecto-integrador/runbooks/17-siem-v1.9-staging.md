# LAB32 v1.9 · Staging reproducible, recuperación operativa y aceptación

**27-12-2026 · Aceptación nativa y regresión Ubuntu PASS en CI (ambos jobs); producción HOLD.** Este runbook extiende [v1.8](16-siem-v1.8-escala.md). No cambia el protocolo de agente ni el esquema SQLite 8/PG 9. Separa explícitamente la evidencia local obtenida, los contratos estáticos y las pruebas que sólo pueden acreditarse en un entorno nativo.

## 1. Por qué una fase de staging no es simplemente ejecutar Docker

El SIEM no es un único proceso. La recepción puede confirmar un lote antes de que el worker lo transforme en eventos; la persistencia duradera constituye un compromiso diferente de la visualización. El diseño debe distinguir cuatro hechos: el lote recibió un ACK sin error; el lote está en cola; el índice contiene todos los eventos del lote verificados por HMAC; las reglas evaluaron evidencia y produjeron un caso cuando correspondía. Ni la respuesta HTTP 200 por sí sola ni un gráfico verde prueban las cuatro condiciones.

Staging permite comprobar contratos de ejecución, dependencias, secretos, redes, migraciones, privilegios y fallo/recuperación. En este laboratorio se usan seis usuarios ficticios, dos tenants, activos sintéticos y eventos artificiales; no se conecta ningún SaaS, agente real, servidor ajeno ni entorno productivo. Ubuntu dedicado y descartable, sin datos, usuario no root, Docker y permisos autorizados. El grupo docker normalmente equivale a control amplio del host: **no** agregar usuarios a dicho grupo automáticamente y no montar el socket Docker dentro de un contenedor. No usar Docker remoto, redes compartidas, puertos expuestos a Internet ni carpetas de aplicaciones reales.

## 2. Arquitectura de ejecución

```mermaid
flowchart LR
  A[Cliente sintético / navegador local] -->|HTTPS CA efímera :8443| E[Nginx edge]
  E -->|HTTP en red edge| API[API FastAPI]
  API -->|rol runtime| DB[(PostgreSQL 17 / lab32)]
  W[Worker PG / 4 conexiones] -->|rol worker limitado| DB
  W -->|snapshot privado| S[Directorio metrics]
  S -->|sólo lectura| X[Exporter]
  P[Prometheus] -->|scrape 5s| X
  P -->|scrape privado| API
  G[Grafana] -->|consulta datasource| P
```

| Componente | Red | Exposición al host | Material autorizado | Cota de RAM |
|---|---|---|---|---:|
| PostgreSQL 17 | data interna + db_host | 127.0.0.1:55432 (aceptación) | volumen PG y contraseña admin de fixture | 768 MiB |
| API | data, edge, monitor | ninguna directa | DSN runtime y keyring de instancia sólo lectura | 384 MiB |
| Edge | edge | 127.0.0.1:8443 TLS | certificado y clave TLS efímeros | 128 MiB |
| Worker | data interna | ninguna | DSN worker, exclusivamente clave audit, metrics escritura | 384 MiB |
| Exporter | monitor interna | ninguna | metrics sólo lectura; sin DB ni credenciales API | 96 MiB |
| Prometheus | monitor interna + prom_host | 127.0.0.1:19090 | reglas, config, TSDB aislada | 384 MiB |
| Grafana | monitor interna + graf_host | 127.0.0.1:13000 | password admin local, datasource y dashboard provisionados | 384 MiB |

Suma de cotas de memoria: **2.528 MiB**; no representa el consumo real. El host requiere memoria adicional para kernel, daemon, red y construcción de imágenes. Para laboratorio inicial, evaluar VM de 4 vCPU y 8 GB RAM (hipótesis de planificación, no mínimo medido), disco 25 GB libre, y medir antes de adquirir un VPS. Prometheus: retención máxima objetivo 2 días/256 MB (no es una cuota rígida para todo el espacio de disco). No comparte Grafana, Postgres ni certificados con otras aplicaciones. Las redes internas reducen alcance, no son sustituto de firewall verificable ni cifrado PG. Tras observar fallo de conexión desde el host en CI, se añadió un bridge normal dedicado a cada servicio publicado (db_host, prom_host, graf_host), con sólo un servicio en cada bridge y NAT local. Esto conserva redes internas data/monitor y evita compartir una red de entrada entre DB y monitor; los bridges normales permiten rutas de salida y no prueban restricción de egress. Sólo VM descartable con controles de host. Se verifica conexión TCP loopback antes de seed, sin credencial en diagnóstico. Nginx termina TLS; comunicación entre contenedores HTTP/PG de laboratorio, no TLS mutuo de producción.

### 2.1. Privilegios y secretos

Los secretos se generan aleatoriamente, nunca se escriben en el repositorio, ni en argumentos de shell, ni en resultados. La carpeta privada `.lab32-stage` está excluida de Git; modo 0700 para directorios y 0600 para archivos. El admin PG crea el esquema y roles NOLOGIN, después los tres logins de ejecución. Se inicializan tenants con rol bootstrap y luego se deshabilita su login, retira la membresía seed y elimina el archivo DSN seed. El rol worker no posee la clave de cifrado documental ni acceso a sesiones, contraseñas, token hash de agentes o cambios de workflow humano. Role verification y RLS son contratos de defensa en profundidad, no una barrera contra cualquier SQL arbitrario bajo una credencial multi-tenant comprometida. El rol admin local y el operador Docker son altamente privilegiados.

El worker PG conserva el perfil loopback previo; sólo el flag explícito y la marca de entorno de Compose permiten el nombre fijo `db:5432/lab32` y una única IP IPv4 RFC1918 resuelta, fijada mediante hostaddr. No utiliza DSN remota. El exporter hace bind 0.0.0.0 únicamente con el perfil interno, sin puertos publicados. Las demás ejecuciones conservan loopback. La marca de entorno no demuestra por sí sola la topología; revisar Compose y aislamiento nativo. El almacenamiento de snapshots es compartido exclusivamente entre worker y exporter.

### 2.2. Estados del instalador

| Estado | Significado | Acción válida |
|---|---|---|
| prepared | carpetas, credenciales, TLS fresco, dashboard | bootstrap |
| bootstrapping | migraciones y seed en curso | si falla, HOLD |
| bootstrapped | esquema y roles instalados | native, restore-check y up si ambos se comprobaron |
| validating | contratos o restore en curso | si falla, HOLD |
| starting | Compose start/build/wait | verificar posteriormente |
| started | stack arrancado, aún no necesariamente funcional | verify, smoke, stop |
| stopped | servicios detenidos, volúmenes conservados | up después de autorización |
| hold | falla parcial; no reintento destructivo automático | preservar, diagnosticar y crear otro fixture autorizado |

El marcador de estado se escribe de forma atómica, un lock exclusivo evita dos operadores simultáneos y sólo el patrón de carpeta local permitido es aceptado. El proyecto Compose usa un nombre aleatorio, que evita colisión de nombres de recursos, **no** colisión de puertos del host. Si los puertos están ocupados no modificar servicios ajenos. `up --wait` valida condiciones básicas de arranque, no el flujo de negocio; el operador debe pasar native, restore-check, verify y smoke antes de considerar la aceptación. El gate de arranque exige native=true y restore=true antes de iniciar el stack completo. El estado del marcador registra contratos native/restore/smoke, no certifica producción. Los errores reportan fase, clase y SQLSTATE acotado cuando existe; nunca el mensaje de excepción crudo.

## 3. Preparación en una VM Ubuntu 24.04

Requisitos: Python 3.12, venv, Docker Engine y plugin Compose v2 con `up --wait`, acceso a dependencias autorizadas, reloj correcto y usuario Docker autorizado; puerto loopback 8443, 55432, 19090 y 13000 libres. No instalar paquetes del sistema con scripts opacos, no ejecutar `curl | sh`, no elevar privilegios dentro del instalador. El script no modifica firewall, daemon, SELinux/AppArmor, servicio Docker ni configuración de seguridad del host. Consultar las guías oficiales de la distribución y Docker para aprovisionar un host descartable.

```bash
git clone https://github.com/automatizaml/fundamentos_ciberseguridad.git
cd fundamentos_ciberseguridad/modulos/32-proyecto-integrador
python3 --version
docker --version
docker compose version
ss -lnt
bash -n scripts/staging-ubuntu.sh
# Revisar requirements, Dockerfile, Compose, workflow y tags antes de la instalación:
sed -n '1,200p' scripts/staging-ubuntu.sh
```

Opciones excluyentes para un fixture nuevo:

**A. Automatizada** (instala dependencias Python en venv nuevo y ejecuta toda la secuencia; requiere autorización para descargas de PyPI y registry). No usar si ya existe `.venv` o `.lab32-stage`.

```bash
bash scripts/staging-ubuntu.sh --authorized-disposable-linux-vm
```

**B. Por fases**, recomendada para aprender; conservar resultados agregados de cada comando y detenerse ante cualquier error. Preparación y descarga de dependencias son operaciones separadas del servicio.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --require-hashes --only-binary=:all: -r requirements-tooling.txt
python -m pip install -r requirements-test.txt -r requirements-postgres.txt
python -m app.staging preflight
python -m unittest discover -s tests -q
python -m app.staging_local --agents-per-tenant 8 --authorized-disposable-linux-vm
python -m app.staging prepare --authorized-disposable-linux-vm
python -m app.staging bootstrap --authorized-disposable-linux-vm
python -m app.staging native --authorized-disposable-linux-vm
python -m app.staging restore-check --authorized-disposable-linux-vm
python -m app.staging up --authorized-disposable-linux-vm
python -m app.staging verify --authorized-disposable-linux-vm
python -m app.staging smoke --authorized-disposable-linux-vm
python -m app.staging status --authorized-disposable-linux-vm
```

Los comandos devolverán estado/contadores JSON o HOLD. El instalador escoge socket Unix local (rootless si existe), elimina variables de contexto DOCKER_/COMPOSE_/LAB32_ heredadas, fija proyecto/ruta explícitos y no emite stdout/stderr de SQL o Compose potencialmente sensible. No pasar DSN como argumento, no usar `set -x`, no imprimir credenciales, no subir directorios `.lab32*` como artefactos. El certificado de servidor dura 3 días; no se instala CA global ni se deshabilita verificación TLS. Para finalizar, detener sólo el proyecto:

```bash
python -m app.staging stop --authorized-disposable-linux-vm
```

No ejecuta `down -v`, no elimina contenedores de terceros ni datos, no rota ni promueve backups. Si se requiere otro experimento, usar VM fresca o ruta `--root .lab32-stage-ensayo2` en todas las fases y liberar primero los puertos propios. No se debe usar la misma ruta para reintentar un bootstrap interrumpido.

## 4. Aceptación PostgreSQL nativa (ejecutada en CI)

1. Arrancar únicamente DB y verificar que namespace LAB32 no existe. Ejecutar SQL versionado 00, 01, 03, 05, 07, 09, 11, 13, 15, 17, en ese orden. No ejecutar contratos entre las migraciones en esta primera fase.
2. Crear runtime, worker_runtime y bootstrap separados; sembrar fixture de seis usuarios y desactivar seed.
3. Ejecutar 9 contratos de API con transacciones y rollback (02–18) y contrato 19 de worker con su login real: contexto vacío sin filas, aislamiento tenanted, permisos mínimos, integridad y colisiones.
4. Ejecutar `pg_siem_acceptance` desde host. Con 32 lotes por tenant, oráculo previsto: 64 lotes, 194 filas (3×32+1 por tenant), 194 claves globales, dos runtime y casos positivos. No confundir filas normalizadas con suma del campo count. El harness mantiene un lock del tenant A y exige que B progrese; mata un hijo propio dentro de savepoint y comprueba rollback de PG; cuatro contendientes intentan obtener claim sobre A y debe existir exactamente uno que procese. Verifica todas las filas por HMAC y cero pendientes.
5. Base de restauración separada, no promovida. `pg_dump -Fc` sintético (límite de 32 MiB) se captura en memoria y se carga vía `pg_restore`; revocar CONNECT público y roles runtime en la base destino; marcar RESTORE_PENDING; comparar cardinalidades de siem_events, siem_event_keys y casos, y comprobar CONNECT bloqueado. El origen sigue LAB_READY. Esto **no** demuestra cifrado de dump PG, recuperación incremental, WAL/PITR, consistencia de un snapshot caliente o restauración de todos los permisos/credenciales; el dump de aula es sólo en memoria, no backup productivo.
6. Levantar API/worker/exporter/monitor/edge y verificarlos por protocolo. El worker debe procesar sin endpoint manual; `smoke` crea un activo por tenant, envía un lote y comprueba 8 filas, aislamiento, casos, HMAC y ausencia de pendientes.

La aceptación PG prueba lógica de SQL y concurrencia real sólo si obtiene resultado nativo. Mocks comprueban el programa, no los permisos efectivos del motor. Ausencia de binario, error de imagen, incompatibilidad de dependencias, problema de red, fallo de contrato o restore son HOLD; no suavizar el test para cerrar la aceptación. El SQL 20 de mantenimiento de particiones requiere una práctica separada, respaldo y rollback demostrados.

## 5. Ensayo ejecutado localmente: recuperación real sin Docker

Código: [staging_local.py](../app/staging_local.py). El padre crea archivos efímeros privados, abre sockets loopback en puertos libres e inicia tres procesos del sistema operativo (API Uvicorn, worker y exporter). La CA se carga exclusivamente en el cliente HTTPX. En el ensayo no se utiliza un transporte simulado ni reloj virtual. Los datos pasan por las rutas reales de login, registro de activo, ingreso de lote y búsqueda, con roles de dos organizaciones. La prueba comprueba que una conexión con confianza estándar rechaza el certificado local.

Secuencia:

1. API y exporter arriba; worker aún ausente. 8 activos por tenant y 16 lotes auth_burst en cola; no hay filas en índice.
2. Arrancar worker; verificar 64 filas, snapshot fresco y guardar recursos del proceso.
3. Terminar exclusivamente ese hijo con señal SIGKILL, esperar salida. API y exporter siguen vivos. Tras el límite de ritmo por agente, enviar 16 lotes normal; reenviar cada lote idéntico, exigir ACK duplicate=true. El índice conserva 64 filas con 16 pendientes.
4. Esperar de verdad que el snapshot supere la frescura de 30 segundos. La lectura del exporter sigue HTTP 200 con fresh=0. Esto distingue un exporter vivo de un worker activo y evita falso verde.
5. Reiniciar worker; verificar 112 filas, cada HMAC, los casos para cada tenant, ninguna visibilidad de activos del otro tenant y pendientes cero. Snapshot nuevamente fresco.
6. Tomar snapshot SQLite consistente cifrado y ledger autenticado, restaurar en archivo nuevo; el destino está en RESTORE_PENDING, sesiones revocadas, tokens de agentes eliminados, activos deshabilitados y los 112 HMAC verificados. Origen continúa listo. No se promueve.
7. Terminar únicamente procesos hijos propios y eliminar directorio temporal del ensayo.

### 5.1. Resultados observados

| Indicador | Resultado observado |
|---|---:|
| Tenants / activos | 2 / 16 |
| Lotes únicos / reenvíos idénticos | 32 / 16 |
| Filas indexadas / HMAC verificados / pendientes | 112 / 112 / 0 |
| Casos SIEM visibles | 32 |
| ACK p50 / p95 / máximo | 1,55 / 3,79 / 4,56 ms |
| Drenaje inicial tras arrancar worker | 0,437 s |
| Espera restante a detección stale (desde después de segunda oleada) | 25,832 s |
| Drenaje después de reinicio | 0,453 s |
| Copia cifrada | 426.019 bytes |
| Backup + restore + comprobación | 0,089 s |
| Duración total | 33,298 s |

| Proceso | RSS al muestrear (KiB) | Pico RSS (KiB) | CPU acumulada (s) |
|---|---:|---:|---:|
| API | 54.036 | 84.512 | 1,200 |
| Exporter | 33.800 | 33.800 | 0,200 |
| Worker previo al SIGKILL | 37.392 | 66.780 | 0,240 |
| Worker reiniciado | 37.388 | 66.784 | 0,390 |

RSS es memoria residente de un proceso, puede incluir páginas compartidas; sumar RSS no equivale a memoria única. VmHWM es el pico registrado por Linux para ese proceso; tiempo CPU es user + system leído de /proc, no porcentaje de CPU. p95 es percentil empírico por rango más próximo en 32 ACK no duplicados, sin tráfico concurrente; no SLA, no rendimiento de red externa, no resultado PG, no prueba de 24h. El dato de stale es espera restante desde la última observación, no umbral configurado; el umbral real es 30 s. El proceso se mata **después del primer commit**; la caída en mitad de transacción corresponde al harness PG comprobado independientemente en CI. No se simula fallo del host, volumen, CA ni corrupción física.

## 6. Observabilidad reproducible

Prometheus scrapea API y exporter cada 5s desde la red monitor; no scrapea logs originales ni etiquetas por tenant/activo. El datasource Grafana usa UID fijo lab32-prometheus y URL interna http://prometheus:9090. El dashboard de seis paneles queda preaprovisionado al arrancar, no es necesario importarlo manualmente. El operador accede a Grafana local 13000 como lab32admin y obtiene la contraseña sólo de su archivo privado; no copiar contraseña a terminal compartida. El dashboard está a [infra/observabilidad/grafana-siem.json](../infra/observabilidad/grafana-siem.json); el instalador resuelve el identificador de datasource antes de escribirlo.

Distinción crítica de señales:
- `up{job="lab32_siem_worker"}`: disponibilidad del scrape, no frescura de trabajo.
- `lab32_siem_snapshot_valid`: estructura válida; un snapshot válido podría estar viejo.
- `lab32_siem_snapshot_fresh`: marca temporal dentro de rango permitido y reloj coherente.
- `lab32_siem_worker_results_total{result="failed"}`: fallos acumulados por proceso; estudiar con increase para gestionar resets, no restar contadores crudos.
- `lab32_siem_worker_events_total`: filas procesadas, no volumen de logs originales ni evidencia de ataque.
- `lab32_siem_worker_cases_opened_total`: casos abiertos por el worker; no equivale al número actual de incidentes activos.

El exportador responde aunque muera el worker; alerta stale exige 30s de condición además del límite de frescura y del intervalo scrape/evaluación. El valor 30s no es entonces el tiempo exacto de alerta. Las reglas existentes se cargan por Prometheus, no suponen que Alertmanager haya enviado una notificación. No hay Alertmanager ni canales externos en esta fase. La aceptación verify exige API/HTML por HTTPS real, snapshot fresco en la API HTTP de Prometheus y dashboard de seis paneles con auth; no demuestra render de JS, consultas individuales ni alertas disparadas. No abrir Prometheus o Grafana a Internet: puertos locales, UI de diagnóstico, no interfaz SaaS multi-tenant.

## 7. CI y evidencia

Workflow: [lab32-staging.yml](../../../.github/workflows/lab32-staging.yml). Sólo Ubuntu 24.04 alojado, en rama lab32-v19-validation por push limitado a módulos/CI, o ejecución manual autorizada de dicha rama o main. Sin runners self-hosted, sin pull_request_target, sin secretos de cuenta, permisos de GITHUB_TOKEN contents:read, checkout con SHA, credenciales de checkout no persistentes, concurrencia por ref, límite de 20 min. Dos jobs independientes: regresión y ensayo real TLS; aceptación con contratos estáticos, fixture nuevo, migraciones y contratos PG, dump/restore, start/verify/smoke. De esa forma no se demora el primer diagnóstico de PG esperando la suite local. El paso final stop preserva volúmenes del runner efímero. No sube artefactos de secrets o bases ni abre puertos públicos. Si falla revisar el paso exacto y evidencia; nunca copiar logs indiscriminadamente (las operaciones externas pueden producir datos sensibles).

## 8. Catálogo de comandos (30 referencias)

Los marcados **L** corresponden a rutas verificadas localmente o contratos Python; **N** requieren sandbox nativo y autorización. No todos se ejecutaron. Los comandos de Docker genéricos son lectura únicamente; ejecutar acciones de escritura sólo vía el orquestador.

| # | Comando | Objetivo | Alcance |
|---|---|---|---|
| 1 | `python --version` | versión Python | L |
| 2 | `python -m app.staging preflight` | disponibilidad prerequisitos | L |
| 3 | `python -m app.staging --help` | operaciones permitidas | L |
| 4 | `python -m app.staging_local --help` | límites del ensayo | L |
| 5 | `python -m unittest tests.test_staging -v` | contratos estáticos | L |
| 6 | `python -m unittest discover -s tests -q` | regresión completa | L |
| 7 | `python -m compileall -q app tests` | sintaxis Python | L |
| 8 | `bash -n scripts/staging-ubuntu.sh` | sintaxis instalador | L |
| 9 | `python -m app.staging_local --authorized-disposable-linux-vm --agents-per-tenant 8` | caída/reinicio real local | L |
| 10 | `git status --short` | cambios antes de ensayo | N |
| 11 | `docker --version` | versión cliente | N |
| 12 | `docker compose version` | soporte plugin | N |
| 13 | `ss -lnt` | listeners locales y colisiones | N |
| 14 | `df -h .` | espacio disponible | N |
| 15 | `free -m` | memoria host | N |
| 16 | `timedatectl status` | reloj de VM | N |
| 17 | `python -m app.staging prepare --authorized-disposable-linux-vm` | preparar secretos y CA | N |
| 18 | `python -m app.staging bootstrap --authorized-disposable-linux-vm` | esquema y roles | N |
| 19 | `python -m app.staging native --authorized-disposable-linux-vm` | pruebas PG reales | N |
| 20 | `python -m app.staging restore-check --authorized-disposable-linux-vm` | restore PG aislado | N |
| 21 | `python -m app.staging up --authorized-disposable-linux-vm` | arrancar servicios | N |
| 22 | `python -m app.staging verify --authorized-disposable-linux-vm` | disponibilidad funcional | N |
| 23 | `python -m app.staging smoke --authorized-disposable-linux-vm` | flujo agente/índice/SOC | N |
| 24 | `python -m app.staging status --authorized-disposable-linux-vm` | estado y resultados anteriores | N |
| 25 | `curl --cacert .lab32-stage/tls/ca.pem https://127.0.0.1:8443/ready` | TLS y readiness | N |
| 26 | `curl -fsS http://127.0.0.1:19090/-/ready` | Prometheus listo | N |
| 27 | `curl -fsS http://127.0.0.1:13000/api/health` | Grafana listo | N |
| 28 | `stat -c '%a %n' .lab32-stage .lab32-stage/tls` | modos privados sin mostrar contenido | N |
| 29 | `python -m app.staging stop --authorized-disposable-linux-vm` | stop preserva volúmenes | N |
| 30 | `git check-ignore .lab32-stage/stage.json` | verificar exclusión previa a commit | N |

No utilizar `docker compose down -v`, `docker system prune`, `curl -k`, exportaciones de entorno o comandos para detener servicios que no pertenecen al fixture.

## 9. Talleres prácticos

**A. ¿Qué pasa cuando el SIEM deja de procesar?** Ejecutar el ensayo local con 1, 4 y 8 agentes por tenant, en secuencia, tres repeticiones por escala, sin otras cargas significativas. Guardar sólo agregados JSON; construir tabla n/ACK p95/filas/cola/recuperación/RSS. Expectativa filas = 14×n, lotes únicos = 4×n, reenvíos = 2×n. Explicar por qué reenviar mismo payload no duplica y por qué HMAC no reemplaza autenticidad de la fuente. Si algún resultado no coincide, HOLD. No extrapolar linealmente a 1.000 activos.

**B. Aceptación de staging en VM nueva.** Ejecutar fases manuales del apartado 3. Para cada una, documentar objetivo, comando, versión, estado, salida agregada, evidencia, explicación de error y responsable. Verificar primero rol, RLS, cola, restore aislado; luego stack completo. Antes de abrir una consola gráfica, comprobar que los puertos son loopback. Contrastar la disponibilidad scrape con frescura del worker; observar dashboard, no manipular señales o contadores para lograr un resultado verde. Escribir una recomendación de GO únicamente para la siguiente prueba descartable, no para producción.

## 10. Gate y siguiente etapa

| Evidencia | Estado |
|---|---|
| Ensayo SQLite real de procesos/HTTPS/SIGKILL, independencia y restauración cifrada | PASS local |
| Contratos estáticos de orquestación y redes/secretos | PASS local |
| Docker build, Docker Compose up, PostgreSQL SQL y roles reales | PASS CI fixture |
| PG crash dentro de transacción, restore de fixture | PASS CI fixture |
| Scrape fresco Prometheus y provisioning Grafana real | PASS CI fixture (no disparo de reglas ni render) |
| Frontend HTTP real local; ejecución JS de frontend y Grafana | JS PENDIENTE |
| Imágenes por digest, lock hashes, SBOM, escaneo de dependencias | PENDIENTE |
| TLS PG, observabilidad multiinstancia, HA, PITR, cargas largas, cuotas/alertas, failover de host | PENDIENTE |
| Producción y uso de datos reales | HOLD |

Las imágenes y dependencias resolvieron y los comandos SQL pasaron en el runner identificado. No se garantiza disponibilidad futura por tag ni reproducibilidad de bytes; fijar digests/lock y repetir. La carrera de acciones CI sólo puede acreditarse con un run identificado y resultado, no con la presencia del YAML. Primera ejecución CI [52165615195](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52165615195): dependencias, 283 pruebas (113,125 s), ensayo TLS con 112 filas verificadas y recuperación en 0,448 s, preparación PASS; bootstrap FAIL, fases posteriores SKIPPED, stop PASS y HOLD. El primer error se reportó en forma genérica; se añadió diagnóstico por fase y SQLSTATE sin datos sensibles, y un gate que exige native y restore. No se afirma causa sin evidencia.

**Reproducibilidad frente a rendimiento:** el primer runner Ubuntu también verificó 112 filas y 32 casos, cero pendientes, 16 reenvíos, snapshot stale y HMAC. Comparación: p50 ACK 3,29 ms (local 1,55), p95 143,19 ms (local 3,79), máximo 232,77 ms (local 4,56), recuperación 0,448 s (local 0,453), duración 34,767 s (local 33,298). El oráculo funcional es reproducible, el rendimiento no necesariamente: la cola de latencia puede variar mucho por hardware, planificación de CPU, carga del runner, disco o runtime. Estas mediciones muestran variación, no prueban cuál fue su causa. Nunca usar una sola ejecución como SLA.

Segunda ejecución CI [52166232096](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52166232096): Docker/psycopg 3.3.11 disponibles, 284 pruebas PASS en 75,115 s, ensayo TLS PASS (112 filas, p95 4,28 ms y recuperación 0,445 s). El diagnóstico reportó `SEED_HOST_CONNECTION_AND_INSERT:OperationalError:SQLSTATE=NONE`; arranque DB, migraciones y creación de logins anteriores llegaron a completarse, pero la conexión/inserción del proceso host no se acreditó. Stop PASS, contratos nativos/restore/observabilidad omitidos. Se planteó ajuste de bridges publicados y prueba TCP explícita; el error no identifica por sí solo la causalidad de red, no se deshabilita autenticación ni se publica fuera de loopback.

**Tercera ejecución CI [52166687656](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52166687656), job acceptance 161311941568: PASS completo**. Ubuntu runner Python 3.12.3, psycopg 3.3.11, Docker local. Evidencia de logs agregados:

| Paso | Resultado observado |
|---|---|
| Orquestación | 13 PASS, 0,122 s |
| Bootstrap | PG esquema 9, bootstrap deshabilitado |
| Native directo (sin TLS) | 2 tenants, 64 lotes, 194 filas verificadas por HMAC, cero pendientes |
| Concurrencia PG | A bloqueado/B progresa, claim único por A, proceso hijo muerto dentro de savepoint y rollback comprobado |
| Medición PG | ingest 0,5261 s, drenaje final 0,1973 s en 3 rondas (reloj lógico del harness; no benchmark sostenido) |
| Restore PG | dump 202.351 bytes, cantidades coinciden, CONNECT runtime denegado, fuente LAB_READY y destino aislado |
| Compose up/verify | API HTTPS/HTML 200, snapshot fresco Prometheus y 6 paneles Grafana provisionados |
| Smoke HTTPS | 8 filas verificadas HMAC, cero pendientes, aislamiento, 8 casos visibles (incluye casos preexistentes del native), 2,397 s, ACK p50 9,44 ms y p95 12,17 ms |
| Stop | servicios propios detenidos; volumen preservado |

El procedimiento nativo completo pasó tras cambiar los bridges de publicación loopback y añadir diagnóstico TCP. La regresión y recuperación local ya habían pasado tanto en la estación de autoría como en el segundo runner; el tercer job local-regression 161311941180 también terminó PASS: 284 pruebas en 71,336 s, recuperación TLS real con 112 HMAC/32 casos/0 pendientes, 16 reenvíos, p95 ACK 5,30 ms, recuperación 0,235 s y restore 112 filas en cuarentena. Ambos jobs concluyeron con éxito. No se promueve una base restaurada ni se afirma HA; el resultado de CI demuestra una única topología efímera sintética, no el servidor del autor ni una configuración endurecida de producción.

El entorno de autoría no dispone de Docker, socket local, psycopg, PG, Prometheus, Grafana ni browser ejecutable. El siguiente paso es repetir la aceptación en VM propia, fijar digests/lock con hashes, escanear dependencias y probar fuentes reales autorizadas, navegador y alertas; recién después optimizar pool/ingestión concurrente/retención. Meta en próxima iteración: pruebas de HA y recuperación documentadas con RPO/RTO medidos, no prometidos.

Referencias de operación: [Compose service reference](https://docs.docker.com/reference/compose-file/services/), [PostgreSQL 17 pg_dump](https://www.postgresql.org/docs/17/app-pgdump.html), [pg_restore](https://www.postgresql.org/docs/17/app-pgrestore.html), [Grafana provisioning](https://grafana.com/docs/grafana/latest/administration/provisioning/), [Prometheus configuration](https://prometheus.io/docs/prometheus/latest/configuration/configuration/), [GitHub Actions workflow syntax](https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions). Revisar documentación de la versión instalada.
