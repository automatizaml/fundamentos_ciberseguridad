# Registro de validación técnica

## LAB32 3.0 RC1

28-12-2026 · [Instalación y demostración](runbooks/28-lab32-3.0-ubuntu.md) · [Evidencia agregada](evidencias/v3.0-rc1.json).

- Regresión completa de esta copia del módulo con el lanzador Bash, 412 pruebas en 137,764 s, sin errores. Incluye siete [pruebas adicionales](tests/test_lab30.py). Entorno Debian 13 x86_64, Python 3.12.16, SQLite 3.55.0, FastAPI 0.141.1, Uvicorn 0.52.1. Se verificó la sintaxis Bash, compilación Python y sintaxis JavaScript con Node 24.24.0.
- Lanzador con entorno virtual privado y paquetes previamente instalados accesibles mediante system-site-packages. Preparación, arranque en 127.0.0.1:9443, comprobación de HTTPS y del trabajador, detención y rechazo de instalación sobre datos previos. Se procesaron ocho eventos recientes. La prueba automatizada de reinicio sobre puerto efímero verificó dos sesiones, siete eventos por empresa, tres archivados en cada una, activos disjuntos y conservación del archivo de claves. El primer ensayo del nuevo test omitió el JSON exigido por logout y recibió 415. Se corrigió el cliente de prueba y se repitió la regresión.
- Diagnóstico con procesos independientes de prueba, ocho activos, 16 lotes nuevos y ocho repetidos, caída deliberada del trabajador propio, API disponible, detección de observación vencida, 56 filas verificadas, cero pendientes, 16 casos y restauración en cuarentena. Recuperación de cola tras reinicio en 0,64 s en esta ejecución. La prueba de archivo separada conservó 48 filas y rechazó dos consultas cruzadas.
- Se comprobó la resolución local de las dependencias de prueba sin índice. No se descargaron paquetes ni se ejecutó la instalación limpia en Ubuntu. Siguen pendientes validación visual en Chromium, PG/MinIO, temporizador y observabilidad integrada en esta revisión. Sin promoción de copias ni despliegue productivo. HOLD.

## Registro histórico

Corte editorial: 27-12-2026. Entorno de ejecución Linux x86_64, Python 3.12.16, SQLite 3.55.0; FastAPI 0.141.1, Uvicorn 0.52.1, HTTPX 0.28.1, Pydantic 2.13.4, cryptography 50.0.0, PyYAML 6.0.3. No instalar dependencias externas en el entorno editorial; las versiones observadas se registran, no son lock con hashes.

## Resultados
- 94 tests de regresión pasaron (incluyen API ASGI, SQLite disco temporal/WAL, scrypt, AES-GCM, CAS concurrente, rollback, sesiones, tenant, intención y recuperación; TLS real loopback; modelos y YAML; firma Ed25519 de manifiesto).
- Prueba TLS: socket 127.0.0.1 puerto efímero, certificado/CA propia, rechazo sin CA, logout; segundo recorrido manual CLI TLS 127.0.0.1:9443 en temporal, cliente, auditoría, backup, ledger, restore; procesos cerrados y temporales retirados.
- 29 laboratorios locales y 69 invocaciones individuales pasaron; 3 laboratorios staging no ejecutados.
- 20 de 20 versiones de paquete listadas coincidieron con observación del entorno. No se comprobó disponibilidad de ruedas en índice ni ausencia de CVE. Ed25519 efímera verificada, manifiesto parcial de fuentes; no SBOM ni firma de release acreditada.
- YAML parseado y política estática base sin findings del conjunto cerrado. No se dispone en este entorno de Docker, Nginx, PostgreSQL/psycopg ni Prometheus; no se validó daemon, SQL nativo, regla PromQL con promtool ni build.
- 48 verificaciones staging pendientes. No se desplegó VPS, no se conectó cuenta o proveedor, no se procesó información personal, no se firmaron documentos, no se ejecutó IA externa ni envío de correos/reportes. No se prueba cumplimiento normativo ni certificación.
- El gate de ejemplo devuelve HOLD. La evidencia de un fixture no es evidencia de sistemas reales. No se autoriza pasar del aula a producción.

| Suite | Tests |
|---|---:|
| test_integrator.py | 59 |
| test_loopback.py | 1 |
| test_ops.py | 26 |
| test_supply.py | 8 |

Ver [comandos y casos ejecutados](anexos/A-ejecuciones.md), [regresión](anexos/B-regresion.md), [pendientes](anexos/E-staging.md).

## Ampliación frontend (27-12-2026)

Se conservan las 94 pruebas originales. Se añadieron seis pruebas ASGI de autenticación, cookies, CSRF, CSP, separación Bearer, autorización, consultas, intenciones, auditoría y restauración aislada, más un recorrido real por HTTPS con CA propia en loopback. Total: 101 pruebas. El JavaScript pasó comprobación sintáctica Node. El smoke automatizado Playwright quedó incluido, pero el lanzamiento de Chromium falló antes de abrir una página (binario ausente); no se hicieron pruebas visuales ni de interacción en navegador. No se probó Next.js: se eligió ES modules nativo para evitar dependencias no disponibles. Persisten las limitaciones de staging.

| Suite adicional | Tests |
|---|---:|
| test_web.py | 6 |
| test_web_loopback.py | 1 |

## Ampliación v1.1 (27-12-2026)

- Regresión completa: 121 tests aprobados (101 anteriores, 20 adicionales); incluye los contratos web originales y real TLS con administración de usuarios ampliada.
- test_identity.py: 19 pruebas (alta/login, payload cerrado, aislamiento, gestor protegido, revocación, CAS, límites/duplicados, migración v1→v2, rollback DDL, rechazo futuro, preservación de cuarentena, política y gate de arranque).
- test_web_loopback.py: dos tests HTTPS reales, uno nuevo de aceptación web con CA explícita y contrato de alta, cambio de rol y revocación. Sin ejecución de JS.
- Validación sintáctica Node de app.js y smoke.cjs; compilación Python; análisis YAML base, PG y policy. Chromium no dispone de binario; Firefox/WebKit, accesibilidad y layout pendientes. SQL PostgreSQL 03/04 y script staging preparados, no ejecutados por falta de PostgreSQL/psycopg. Docker/Nginx/Compose/Redis no disponibles. No se instaló ORM/Alembic/Next.js/IdP.
- No se usaron datos efectivos ni cuentas de terceros. El gate sigue HOLD. Ninguna aprobación de producción.

Ver [runbook 09](runbooks/09-ampliacion-v1.1.md).

## Ampliación v1.2 (27-12-2026)

- Regresión: 141 pruebas aprobadas (121 anteriores + 20 de v1.2). 19 en test_mfa.py: 18 vectores RFC 6238 en un test, ventana/anti-replay, AAD, alta, confirmación/revocación, sustitución, recuperación/renovación, carreras, CSRF, política gestora, límites, migración v2->v3, cuarentena. Prueba adicional web MFA sobre HTTPS real con CA verificada.
- Nuevo smoke visual smoke_mfa.cjs y SQL 05/06 preparados; sintaxis JS/Python revisada. Chromium, PostgreSQL/psycopg, Docker e IdP/WebAuthn no disponibles para aceptación nativa. No se introduce proveedor de identidad de producción ni se afirma resistencia al phishing.
- Revisión y gate HOLD. Sólo datos sintéticos, no se conectó infraestructura de terceros ni sistemas productivos. Ver [runbook 10](runbooks/10-identidad-mfa-v1.2.md).

## Ampliación v1.3 (27-12-2026)

- Regresión completa: **157 pruebas aprobadas** (141 de v1.2 + 16 nuevas); 54,240 segundos en el entorno editorial, sin fuentes externas.
- test_assets.py: 11 contratos ASGI/SQLite: aislamiento, rol, secreto, Origin, separación de credencial, contrato y tamaño, secuencia, replay, límite temporal, rotación, baja, cuota, concurrencia, retención, stale, hallazgos, cuarentena, migración y política MFA.
- test_agent.py: 4 pruebas unitarias de parsers sobre fixtures y sender, incluyendo pérdida de respuesta, reenvío canónico, persistencia privada, error/ACK inválido, corrupción y cambio de generación.
- test_web_loopback.py: una prueba adicional con Uvicorn real, CA propia, rechazo de CA no confiable, enrolamiento por cookie y reporte autenticado del agente Python sobre HTTPS real, detalle web recibido. No ejecuta JavaScript.
- Node --check y compileall aprobados. SQL 07/08, proxy Nginx, PostgreSQL real, Docker/Compose y aceptación visual no ejecutados. El modo de recolección real Linux no se ejecutó sobre el host editorial; parsers y sender se probaron usando únicamente fixtures y loopback.
- [Runbook 11](runbooks/11-activos-agentes-v1.3.md). Gate HOLD. No se conectaron VPS, máquinas productivas ni servicios externos.

## Ampliación v1.4 (27-12-2026)

- Regresión completa: **178 pruebas aprobadas**, 157 previas + 21 nuevas (61,944 segundos en el entorno editorial: Python 3.12.16, SQLite 3.55.0, FastAPI 0.141.1 y HTTPX 0.28.1).
- test_soc.py: 20 pruebas; cinco del motor puro (umbrales, estados, correlación, validación y servicios), catorce contratos ASGI/SQLite (agrupación, replay, escalamiento, aislamiento, asignación, workflow, retest, stale, reglas, CSRF, CAS, retención, saturación, revocación/restore, migración, MFA, integridad y atomicidad) y una invocación CLI de sweep sobre fixture temporal.
- test_web_loopback.py: una prueba real adicional HTTPS con Uvicorn, CA explícita, emisor Python autenticado, alta de caso y reconocimiento por sesión humana; HMAC de timeline verificada.
- node --check (app.js y smoke_soc.cjs) y compileall aprobados. Chromium no ejecutable (wrapper sin binario y Playwright sin executable); SQL 09/10, roles/RLS PostgreSQL, Nginx, Docker/Compose, visual y pruebas de carga no ejecutados. Sin instalación de servicios, recolección sobre VPS, notificación externa ni cambios correctivos.
- [Runbook 12](runbooks/12-soc-v1.4.md). Gate HOLD. No se conecta infraestructura real ni se aprueba producción.

## Ampliación v1.5 (27-12-2026)

- Regresión final ejecutada: **203 pruebas aprobadas** (178 anteriores + 25 nuevas), 70,992 segundos. Python 3.12.16, SQLite 3.55.0, FastAPI 0.141.1, HTTPX 0.28.1.
- test_siem.py: 24 pruebas (tres modelos, 19 contratos ASGI/SQLite, dos emisor/CLI); contratos cerrados y pureza, secuencias separadas, ACK e indexado idempotente, aislamiento, filtros/cursor, ventanas, cobertura, métricas, saturación, concurrencia, rollback, retención, alteración HMAC, revocación, migración y restore, exportación.
- test_web_loopback.py: una prueba nueva HTTPS real con Uvicorn y CA explícita, emisor sintético, cola, procesamiento, búsqueda y caso SOC. No ejecuta JavaScript.
- Regresión inicial y repetida tras marca de flujo en estado local, ambas 203 aprobadas; node --check y compileall aprobados. Playwright no dispone del ejecutable Chromium. Smoke visual preparado; PostgreSQL nativo/RLS, Compose, Nginx, carga y worker permanente no desplegados. No logs reales, servicios externos, credenciales de sistemas productivos ni remediación.
- [Runbook 13](runbooks/13-siem-v1.5.md). Gate HOLD.

## Ampliación v1.6 (27-12-2026)

- Regresión final: **226 pruebas aprobadas** (203 previas + 23 nuevas), 74,534 segundos. Python 3.12.16, SQLite 3.55.0, FastAPI 0.141.1, HTTPX 0.28.1, Node 24.24.0.
- Primera regresión completa 226 invocaciones: un error de prueba por versión futura obsoleta (insertaba 7, nueva versión vigente); se corrigió a 8 y se repitió la suite completa sin errores.
- test_log_collection.py: 22 pruebas nuevas (5 adaptadores, 12 lector/outbox/instrumentación, 5 procedencia). Seis perfiles, minimización y canary, duplicados JSON, timestamps, ausencia de inferencia, parcial, FIFO/enlaces/permisos, inode/ancla, rotación .1 completa/incompleta, pérdida de ACK y HTTP inválido, binding y round-robin, cuota de lote, formato de aplicación, MAC, migración v6 con evidencia intacta, modo fijo y ventana de eventos antiguos, señal unknown.
- test_web_loopback.py: una prueba HTTPS real adicional desde archivo propio minimizado, generado tras observar respuesta 401 de API de aula, hasta filtro local por modo del SIEM, con CA explícita y sin red externa. No ejecuta JavaScript.
- Se ejecutaron compileall de app/tests, node --check de frontend y smoke_logs.cjs, ayuda de agent_logs y app_log. Se intentó smoke_logs.cjs con proceso TLS propio: el lanzador /usr/bin/chromium no encuentra /usr/lib/chromium/chromium (exit 127); no hubo renderizado. Playwright disponible, no binario Chromium. Laptop/Safari, Firefox, layout y accesibilidad pendientes.
- Archivos leídos en pruebas: temporales privados con datos ficticios, no journal del host, logs productivos, Docker socket o sistemas ajenos. Nginx, PostgreSQL y Docker nativos no disponibles; las configuraciones de productor, SQL 13/14, RLS, carga, rotación de productores nativos y worker continuo son candidatos no ejecutados. Las pruebas verifican el protocolo de rotación coordinada con ficheros reales, no logrotate ni escritura concurrente del productor. Sin certificación de procedencia, exactamente-una-vez global o cobertura de fuentes.
- [Runbook 14](runbooks/14-siem-v1.6-recoleccion.md). Gate HOLD.

## Ampliación v1.7 (27-12-2026)

- Regresión completa: **250 pruebas aprobadas** (226 anteriores + 24 nuevas), 78,853 s. Focalizada: 24 en 8,163 s. Python 3.12.16, SQLite 3.55.0, FastAPI 0.141.1, HTTPX 0.28.1.
- test_siem_worker.py: 23 pruebas nuevas. Contrato v2, reportes por fuente, v1 pendiente, retry y HOLD, competencia concurrente, equidad entre tenants, error y rollback a savepoint, backoff, recuperación tras exit abrupto de subprocess, SIGTERM real, HMAC mutada, reporte tardío, modo, generación, migración v7 y restore en cuarentena.
- test_web_loopback.py: HTTPS real Uvicorn, CA propia, 5 eventos de aplicación y checkpoint; worker autónomo indexa 6 filas y abre caso SOC sin tick manual. Fixture temporal, sin red externa.
- Microbenchmark sintético reproducible: python -m app.siem_bench --batches-per-tenant 64. Dos tenants, 128 lotes, 384 filas, 8 vueltas, 0 pendientes; 0,066 s ingreso y 0,0453 s índice, 8.474,6 filas/s en intervalo de indexación. No mide esperas reales, TLS, PG, carga sostenida ni producción.
- compileall y node --check aprobados; sin binario Chromium para render. SQL 15/16 candidatos no ejecutados, PostgreSQL worker rechazado; systemd no instalado, Nginx/Compose, fuentes nativas y evaluación independiente pendientes. No se conectaron sistemas productivos; no se certifica cobertura. [Runbook 15](runbooks/15-siem-v1.7-operacion.md). Gate HOLD.

## Ampliación v1.8 (27-12-2026)

- Regresión completa: **271 pruebas aprobadas** (250 previas + 21 nuevas), 82,756 s. Python 3.12.16, SQLite 3.55.0, FastAPI 0.141.1, HTTPX 0.28.1. Regresión focalizada test_siem_scale, 21 en 0,303 s tras endurecer comprobación de rol; worker v1.7 focalizado 23 en 6,686 s.
- test_siem_scale.py: 13 contratos PG con mocks o funciones puras (validación DSN, separación clave, rol efectivo y permisos, versión backend, claim ocupado/éxito, clasificación al fallar, dispatch con dos hilos/barrier real y base mock, stop/cap); 6 contratos de métricas (snapshot atomizado, frescura/futuro, errores, lock exclusivo, permisos, HTTP loopback real y observador de vueltas); 2 de benchmark real SQLite y límites/percentil. Las pruebas con mocks no prueban RLS, concurrencia de PG, particiones ni recuperación nativa.
- Benchmark app.siem_scale_bench --repeats 3: nueve bases temporales independientes. Dos tenants/32 lotes/96 filas, mediana 10.009,7 filas/s; cuatro tenants/256 lotes/768 filas, 8.326,0 filas/s; dieciséis tenants/2.048 lotes/6.144 filas, 10.765,7 filas/s. Cero pendientes en las nueve, se validó HMAC de cada evento y recuento por tenant. Drenaje excluye cadencia/espera real y TLS; no compara con PG ni producción. Nivel alto 0,5646 / 0,5825 / 0,5707 s.
- Python compileall, JS node --check, ayuda de pg_siem_worker, pg_siem_acceptance, siem_metrics; parseo YAML de Prometheus/reglas y JSON de seis paneles Grafana (no evaluación de PromQL ni render). PostgreSQL, psql, psycopg, Docker, Prometheus y Grafana no instalados; scripts SQL 17–20 y harness nativo no ejecutados. Navegador, fuentes nativas, TLS PG, HA, backup/restore PG, pool y carga sostenida pendientes. Worker PG y migración se consideran candidatos. No conecta infraestructura productiva. [Runbook 16](runbooks/16-siem-v1.8-escala.md). Gate HOLD.

## Ampliación v1.9 (27-12-2026)

- Regresión local completa **283 pruebas aprobadas**, 80,603 s (271 previas + 12 nuevas; contratos estáticos/mocks de orquestación, no ejecución Compose). Focalizadas staging: 12, 0,112 s. Python compileall y Bash -n. Preflight local: Linux/Python 3.12.16 no root, sin Docker/psycopg/socket.
- Ensayo real de procesos independientes TLS: 2 tenants, 16 activos, 32 lotes únicos y 16 reenvíos, 112 filas, 112 HMAC, 32 casos, cero pendientes, SIGKILL y recuperación worker, API disponible, alerta de frescura observable, CA no confiable rechazada, copia SQLite cifrada 426.019 bytes y restore aislado con 112 pruebas de integridad. Tiempo 33,298 s, p95 ACK 3,79 ms; no SLA. Detalles de recursos en runbook 17.
- Aceptación GitHub Actions en rama de validación; resultado separado del ensayo local. El gate de producción sigue HOLD.

- Segunda regresión local tras diagnóstico seguro y gate obligatorio: **284 aprobadas** en 78,309 s; 13 focalizadas en 0,109 s. Primer CI [52165615195](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52165615195): 283 PASS, ensayo TLS PASS, preparación PASS, bootstrap FAIL, posteriores SKIPPED, stop PASS. Segundo CI [52166232096](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52166232096) sobre el endurecimiento.

- Segundo CI: 284 PASS (75,115 s), TLS real PASS, seed host OperationalError SQLSTATE=NONE, stop PASS, restantes SKIPPED. Se añadieron bridges host separados y prueba de conexión TCP sin datos sensibles; focalizadas 13 PASS en 0,127 s; tercer CI separado en jobs de aceptación/regresión.

- **Tercer CI [52166687656](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52166687656), job acceptance 161311941568: PASS completo.** Runner Ubuntu 24.04, Python 3.12.3, psycopg 3.3.11. Focalizadas 13 en 0,122 s. Bootstrap esquema 9 y seed deshabilitado, 64 lotes/194 filas nativas, cero pendientes; crash_recovered, single_claim y parallel_isolation true, ingest 0,5261 s, drenaje final 0,1973 s (tres rondas). Restore PG 202.351 bytes, cardinalidad, source_ready y CONNECT bloqueado. Compose up/verify API HTTPS, frontend HTTP, Prometheus fresh y seis paneles Grafana provisionados, visual_render=false; smoke TLS 8 filas/HMAC, 8 casos visibles, cero pendientes, p95 ACK 12,17 ms, 2,397 s; stop PASS. No producción; imágenes por tag, browser real, reglas disparadas, TLS PG, pool, PITR, HA y carga sostenida pendientes.

- Tercer CI job local-regression 161311941180: **PASS**, 284 pruebas en 71,336 s, ensayo TLS real 112 HMAC, 32 casos, cero pendientes, p95 ACK 5,30 ms, recuperación 0,235 s y restore en cuarentena. Ambos jobs del run 52166687656 PASS.


## Ampliación v2.0 (27-12-2026)

- Regresión local: **294 pruebas PASS** en 78,403 s; diez nuevas pruebas de capacidad/pool y contratos. Focalizadas 23 en 1,260 s. Python 3.12.16, SQLite 3.55.0. Perfiles SQLite smoke/medium/standard: 48/1.536/3.456 filas verificadas, cero pendientes. Standard 840,64 ACK/s y 3.425,18 filas/s de drenaje, p95 ACK 19,361 ms. Reloj lógico, motor directo, no red.
- [GitHub Actions run 52169061355](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52169061355), código validado 1abdf15cb5f1365dba41a22b74a8339edfe75932, cuatro jobs PASS. Regression 161319595426: 294 tests en 104,268 s; SQLite standard 3.456 MAC, 364,41 ACK/s, 1.885,63 filas/s drenaje; TLS real 112 filas/MAC, worker SIGKILL y recuperación, 32 casos, restore cifrado en cuarentena.
- Performance direct 161319595870 y pool 161319595775, PG 17 nativo, psycopg 3.3.11/pool 3.3.4: cada modo 24 activos, 2 tenants, 1.152 lotes, 288 replays, 3.456 MAC, pico 48 por cola tenant, cero pendientes, RLS comprobada. ACK/s 173,42 vs 357,23, p95 30,242 ms vs 15,923 ms, drenaje 408,50 vs 595,02 filas/s. Seis contratos pool PASS, incluyendo limpieza de sesión, lock, rollback y timeout. Runners distintos y una corrida por modo; no extrapolar ni afirmar causalidad estadística.
- Resilience 161319595785: native 64 lotes/194 filas, crash recovery y claim único; restore PG aislado; ocho servicios, smoke TLS 8 MAC, Prometheus y Grafana provisionados. DB detenida deliberadamente 65,720 s para comprobar alerta: /ready 503, /live 200, stale firing y recepción Alertmanager interno. Recuperación explícita 15,326 s desde instrucción, total 81,047 s, 202 filas antes/después (recuento), 8 nuevas MAC, cero pendientes. No hay failover automático ni notificación externa.
- Chromium real 151.0.7922.34, Playwright 1.62.0: ocho contratos visual/render y seguridad PASS, sin capturas persistidas; frontend, no render de Grafana. [Runbook 18](runbooks/18-siem-v2.0-rendimiento-resiliencia.md). TLS interno, HA, PITR, carga sostenida, SBOM/escaneo de release, navegador Safari/Firefox, auditoría independiente pendientes. Gate producción HOLD.


## Ampliación v2.1 (27-12-2026)

- Regresión local inicial **317 PASS** en 81,028 s, segunda 318 en 80,417 s, final **319 PASS** en 81,932 s. 25 tests incrementales (17 archive y ocho release); Python 3.12.16, cryptography 50.0.0. Focalizadas 17 en 1,428 s y ocho release en 0,002 s. compileall, Bash -n y YAML parse. SQLite real snapshot 48 filas, igualdad warm/cold, hot intacto, dos rechazos cross-tenant.
- Benchmark offline sintético local: smoke 2.000 filas, 2 segmentos, 111.986 bytes cifrados, 0,2451 s total; medium 100.000 filas y copia cold total verificada, 100 segmentos, 5.594.020 bytes, 7,1879 s total; million 1.000.000 filas/MAC, 1.000 segmentos, 429.745.670 bytes canónicos y 55.910.415 cifrados, 215.720 bytes manifiestos, razón 7,686, build 21,7582 s y scrub 15,9365 s, total 37,8434 s, RSS 38.164 KiB. Seis consultas por perfil, máximo dos segmentos en medium/million. Sin copia cold million; no carga SIEM HTTPS ni escritura PG masiva.
- [CI 52175700053](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52175700053): tres jobs PASS (archive-regression 161341082848, 317 tests en 95,482 s; medium 100.000 warm/cold, million 1.000.000 en 43,5213 s; archive-postgres 161341083043 snapshot PG 48 filas exactas, RLS; PITR 161341082719 copia física y WAL target, 1.100 vs 1.199 filas origen, 99 posteriores excluidas, digest total exacto, recuperación pausada, write rejected). Release-inventory 161341082437 HOLD: 23 componentes examinados, 12 entradas de aviso en un paquete.
- [CI 52176531349](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52176531349), diagnóstico job 161343770489: 12 entradas de seis IDs PYSEC distintos, duplicadas; todas de pip 24.0 instalado por ensurepip, versiones corregidas reportadas 25.3, 26.0, 26.1, 26.1.2 y 26.2/26.2.0. No se ignoró versión ni aviso; se corrigió deduplicación/diagnóstico y se fijó pip 26.3.1 wheel hash SHA-256 publicado PyPI. PITR 161343770475 PASS, 297 ms de candidato a oráculo; no RTO.
- [CI final 52176805136](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52176805136), código 8549e5643d2af11fe8876622111086c0f4b44b08. Release-inventory 161344656334 PASS: pip-audit 2.10.1, 23/23 componentes, 0 omisiones, 0 hallazgos conocidos; SBOM parcial sha256 4e5207c8524098a8d9f949386ef794480dab00d4823415e572c4748f03be4627, manifiesto de 124 archivos fuente sha256 a9b0da81d16a5e3b3d538ccf1000303522c14b2103d27c9847e2fc0d5da843c0. Container-tooling 161344656484: Docker build PASS, pip 26.3.1 y pip check sin inconsistencias, imports PASS; no escaneo de SO/imagen. PG archive 161344656407 PASS: RLS y 48 filas exactas, dos rechazos cross-tenant, hot intacto; PITR 161344656343 PASS: 270 ms candidato tmpfs, 1.100 filas/digest, 99 posteriores excluidas, read-only, sin promoción. [Runbook 19](runbooks/19-siem-v2.1-evidencia-historica-pitr.md). Gate producción HOLD: snapshot no garantiza captura previa a poda, cold local no WORM, key custody, API histórica, WAL externo, PITR clúster completo, HA, lock completo/scan de imagen pendientes.
- **CI final cinco jobs PASS**. Regression 161344656088: 319 pruebas en 108,231 s. SQLite aceptación 48 filas exactas, medium 100.000 warm/cold en 10,6627 s, million 1.000.000 filas/MAC, 33,0048 s build, 23,2381 s scrub, total 56,5477 s, 55.913.206 bytes segmentos y 215.720 manifiestos, RSS 49.044 KiB. Distinto de tiempos locales; no EPS del motor ni RTO.

## Ampliación v2.2 · Historia continua

- Aceptación SQLite real en dos tenants: 48 filas exactas, podadas sólo con copia transaccional, consulta de pendientes, interrupción tras publicación, reconciliación y scrub de 48 filas.
- Diez pruebas SQLite adicionales en `tests/test_history.py`, entre ellas terminación real de proceso después de publicar, carreras y cifrado alterado. Regresión local completa: 329/329, 86,608 s. CLI initialize/once/scrub real sobre fixture nuevo PASS.
- [Runbook 20](runbooks/20-siem-v2.2-historia-continua.md). El entorno local no dispone de binario Chromium funcional ni PostgreSQL/Docker; la prueba visual y PG se delegan a CI. No hay garantía de protección ante pérdida física de disco ni backup coordinado; gate HOLD.

- PostgreSQL 17 (CI): 48 eventos exactos, 48 podados, 48 scrub, RLS para roles y privilegios de API PASS. Chromium 151.0.7922.34 (HTTPS loopback CI): política, 3 pendientes, 3 confirmados, filtro 1, lector restringido, móvil sin desborde, 0 errores JS, 0 solicitudes externas. Primer ensayo visual rechazó sesión vencida del fixture por avance de reloj de 901 s (TTL 900 s); se corrigió renovando la sesión, sin relajar política. [Validación de revisión corregida](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52187184441).

## Ampliación v2.3 · Custodia distribuida

- Pruebas locales específicas 10/10 en 5,067 s, regresión 339/339 en 90,176 s. Dos directorios físicos locales como dobles de contrato, inyección de fallo de transporte, binding, recuperación de outbox, divergencia, restore de hot+pending+archive sin acceso a las réplicas, ancla y ciphertext alterados. No equivale a ejecución S3.
- [CI primera revisión 52190076005](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52190076005): regresión y Chromium PASS; los dos jobs nativos HOLD al descargar imagen MinIO histórica (PULL_MINIO). Se cambió el fixture a procesos propios, compilación de fuente upstream fijada MinIO RELEASE.2025-10-15T17-29-55Z y mc RELEASE.2025-04-16T18-13-26Z, sin STS; proveedor archivado, no candidato de despliegue.
- [Runbook 21](runbooks/21-siem-v2.3-custodia-distribuida.md). Gate HOLD: endpoints S3 loopback, independencia física y HA no probadas; protección por versión, retención finita; anclas y ledger externos; recuperación PG lógica sólo fixture, rotación/KMS y WAL coordinado pendientes.

- [CI segunda revisión 52190828320](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52190828320): ambas compilaciones upstream, arranque real S3, escritura dual, caída de B y reintento llegaron al control de borrado; regresión y Chromium PASS. Ambos jobs nativos HOLD_CUSTODY_NATIVE: COMPLIANCE_DELETE. La aserción anterior esperaba 403; MinIO diferencia WORM explícito de IAM. La revisión f2e0257e exige InvalidRequest/400 con mensaje WORM y comprueba que versión y bytes sobrevivan, mantiene 403 AccessDenied para permisos de roles.
- [CI tercera revisión 52191379102](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52191379102): regresión y Chromium PASS, ambas pruebas nativas superaron control COMPLIANCE_DELETE pero se detuvieron en RUNTIME_RETENTION. El intento de downgrade no aislaba la decisión IAM de la decisión WORM. La siguiente revisión (8be48350) prueba ampliación válida con checksum explícito, verifica retención sin cambios tras denegación del worker, después exige éxito del mismo comando como administrador y comprueba bytes y VersionId.

- [CI final 52191711294](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52191711294), código validado `8be48350493ed51fa2e2b1de56e4f87f9ca32aac`: **4 jobs PASS**.
  - Regresión 161392741856: 339 tests PASS, 88,170 s; sintaxis JS PASS.
  - Chromium 161392741624: 151.0.7922.34, política, tres pendientes, tres archivados, filtro 1, lector restringido, móvil sin desborde, cero errores JS y cero solicitudes externas.
  - SQLite+S3 161392741989: 48 eventos exactos, dos procesos MinIO reales, 2 lotes y 4 versiones protegidas (una versión por objeto y réplica); B apagado conserva outbox, recuperación con bytes idénticos, carrera, A apagado lectura degradada, scrub íntegro rechazado durante caída; 48 filas restauradas con ambos S3 apagados. Denegación admin WORM 400 y roles 403; extensión válida permitida sólo al administrador con checksum SHA256.
  - PG+S3 161392741957: mismo contrato para 48 eventos y dos réplicas; dump cifrado de 212.714 bytes, restore lógico congelado en DB aislada con igualdad exacta de 7 tablas y 2 objetos verificados, sin CONNECT de roles de ejecución ni promoción, origen LAB_READY. No es PITR coordinado ni restore PG genérico.
  - SDK boto3 1.45.8; MinIO y mc versiones de fuente fijadas. Las cuatro pruebas se ejecutaron el 27-12-2026 hora de Chile (UTC cruza medianoche). Gate producción HOLD: no mide independencia física, HA, RPO/RTO, legal hold ni ciclo de vida de claves.

## Ampliación v2.4 · Resiliencia criptográfica y PITR coordinado

- 9 pruebas nuevas `tests/test_resilience.py` PASS (5,105 s); legado + 2 generaciones, corrupción de archivo, ausencia, recuperación después de publicación e interrupción de transición, worker obsoleto, AAD, autorización y continuidad/deriva de recibos (metadatos S3 dobles controlados, discos y SQLite reales). Regresión local 348/348 PASS en 99,457 s, Python 3.12.16; compileall y node --check PASS. Chromium local no disponible funcionalmente (TargetClosedError).
- [CI primera revisión 52199987544](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52199987544), código `1e4b966a73869cdef78eb175d19214d92cf896bc`:
  - Regresión 161419328011: 348 pruebas en 90,752 s PASS.
  - S3 SQLite 161419327627: fixture de v2.3 PASS, 54 filas mixtas, gen 0 y 1, lectura y scrub, recibos conservados, acceso a versión fijada, drift con mismo ciphertext detectado, gen obsoleta rechazada. Backup 0,421208 s; restauración y validación 0,204090 s con ambos servidores apagados, 54 filas. Son duraciones del fixture, no SLA.
  - S3 PostgreSQL 161419328006: base backup físico comprobado antes de rotación, tres segmentos WAL, 54 filas hasta target (48 antiguas y 6 nuevas), 6 filas posteriores excluidas, 9 tablas exactas, 4 objetos verificados offline, origen 60 filas, candidato sin TCP pausado y escritura rechazada. Captura inventario/WAL 3,108539 s; restauración y validación 1,580206 s. El base backup y los WAL son privados dentro del contenedor, no cifrados offsite. La duración no corresponde a recuperación completa de servicio.
  - Chromium 161419327917: login, política, pendientes, archivo, panel resiliencia y filtro PASS; HOLD por desbordamiento página móvil. Corrección separó tabla de controles flex, conserva scroll interno y exige no overflow; nueva ejecución pendiente.
- [Runbook 22](runbooks/22-siem-v2.4-resiliencia-criptografica-pitr.md). No KMS ni rotación de credenciales, recibos observados después del commit y no certificados por proveedor, no alta disponibilidad física, no renovación automática ni promoción. Gate HOLD.

- CLI local en directorio temporal propio: `resilience_cli rotate --expected 0` → gen 1; `drill` con 3 registros V1 y 3 V2 → 6 archivados verificados, RESTORE_PENDING, captura 0,238696 s, validación 0,163370 s; sin promoción. SQLite 3.55.0. Las opciones de confirmación de VM propia y procesos detenidos fueron explícitas.

- [CI final 52200724206](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52200724206), código validado `1f462524376da618a287e34c696c40ed340529c4`: **4/4 PASS**.
  - Regresión 161421646913: 348 pruebas, 87,520 s, sintaxis JS PASS.
  - Chromium 161421646184: 151.0.7922.34; panel resiliencia (réplicas locales con metadata sintética de contrato visual), 3 pendientes/3 archivados, filtro 1, lector restringido, página móvil sin desborde, 0 errores JS y 0 solicitudes externas.
  - SQLite S3 161421646524: 54 eventos mixtos y recuperación offline de 54; backup 0,320287 s; restore + verificación 0,213151 s. VersionId antiguo obtenido; sombra con bytes idénticos detectada y versiones previas no modificadas; permisos v2.3 revalidados.
  - PG17 S3 161421646577: 54 filas de target exactas, 6 posteriores excluidas, 9 tablas exactas, 4 objetos offline verificados, 3 segmentos WAL, backup base verificado anterior a rotación; candidato recovery pause sin promoción; captura inventario/WAL 5,018016 s, recovery + verificación 2,275183 s. MinIO fixture y mc fuente fijada, SDK boto3 1.45.8. Ejecución 27-12-2026 hora Chile, UTC 28-12.
  - Ningún tiempo anterior certifica SLA, RTO o RPO empresarial. Gate producción HOLD.

## 28-12-2026 · v2.8 candidata

Dos productores concurrentes, recuperación tras fallo de réplica y comparación de páginas de 4 y 16 lotes. 405 pruebas locales en dos ejecuciones. SQLite y copias locales con metadatos simulados. Aceptación nativa pendiente. Producción en HOLD. Linux x86_64, Python 3.12.16, SQLite 3.55.0. Regresión de 397 pruebas (127,133 s) más 8 de inventario de publicación (0,002 s), incluidas 9 pruebas nuevas en la primera tanda. Cuatro perfiles con tres repeticiones cada uno, tres escalones de cola con tres repeticiones cada uno, aceptación de archivo SQLite de 48 filas. [Método y límites](runbooks/27-siem-v2.8-rendimiento-y-recuperacion.md) y [datos medidos](evidencias/v2.8-laboratorio.json). Sin Chromium ejecutable ni ensayo integrado de S3/PG y observabilidad nativa.
