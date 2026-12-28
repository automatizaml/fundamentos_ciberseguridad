# Módulo 32 · Proyecto integrador de ciberseguridad empresarial

**Libro final y aplicación de referencia LAB32.** Un SaaS documental multitenant sintético: arquitectura, implementación, pruebas, infraestructura candidata, operación, continuidad, auditoría y gobierno. La aplicación de aula es funcional en entorno local; **no es un producto listo para producción**.

50 capítulos · 11.051 palabras de teoría · 32 laboratorios (29 comprobados + 3 staging pendientes) · 412 pruebas locales superadas · 28 runbooks · 24 plantillas · 12 talleres · 80 comandos de referencia · 50 recetas.

## Edición 3.0 RC1 · Laboratorio local

[Guía Ubuntu y primer recorrido](runbooks/28-lab32-3.0-ubuntu.md) · [Lanzador](scripts/lab32.sh) · [Validación](registro-pruebas.md#lab32-30-rc1) · [Revisión del curso](../../docs/revision-3.0.md)

Empezar por la guía para probar las dos empresas de demostración. El perfil local es independiente del entorno Docker de aceptación avanzada. Las secciones siguientes registran hitos anteriores.

## Ampliación LAB32 v2.4 · Resiliencia criptográfica y PITR coordinado

[Runbook 22](runbooks/22-siem-v2.4-resiliencia-criptografica-pitr.md): generaciones de clave append-only con ancla SQL, blobs V1/V2, rotación offline y resume, recibos por versión y réplica, detección de sombreado incluso con bytes idénticos, panel de salud con cobertura y retención. 348 pruebas locales. Aceptación nativa SQLite/S3: 54 eventos mixtos y recuperación offline. PG17/S3: backup físico anterior a la rotación, WAL hasta restore point, 54 filas y 9 tablas exactas, 4 objetos verificados, 6 filas posteriores excluidas en candidato pausado. [CI final](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52200724206): 4 jobs PASS, incluida la validación visual móvil corregida. Gate producción HOLD: sin KMS, WAL cifrado/offsite, HA física, promoción o SLA.

## Ampliación LAB32 v2.3 · Custodia distribuida

[Runbook 21](runbooks/21-siem-v2.3-custodia-distribuida.md): contrato dual S3 con PUT condicional, retención por versión COMPLIANCE, binding persistente, escritura con dos copias obligatorias y lectura degradada sólo ante transporte. Backup coordinado SQLite (snapshot, objetos cifrados y manifiesto anclado) y restore en cuarentena sin S3. [CI final](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52191711294): 4 jobs PASS (339 regresión, Chromium real, S3 SQLite y PG; 48 eventos exactos por backend, restore SQLite offline de 48 filas y PG en cuarentena de 7 tablas y 2 objetos). 339 pruebas locales, 10 nuevas. No HA física, rotación de claves ni respaldo PG genérico. Gate producción HOLD.

## Ampliación LAB32 v2.2 · Historia continua

[Runbook 20](runbooks/20-siem-v2.2-historia-continua.md): extensión opt-in con outbox transaccional, worker cifrado recuperable, política caliente por tenant y consulta unificada hot/pendiente/archivo. SQLite: aceptación exacta de 48 eventos sintéticos, pruebas de caída de proceso y carrera concurrente; backup sólo-DB bloqueado si historia activa. 329 pruebas locales; PostgreSQL 17: 48 filas exactas, RLS y privilegios verificados; Chromium 151: política, búsqueda, pendientes/archivo, filtro, lector restringido, móvil sin desbordamiento y cero errores JS. [Workflow de validación](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52187184441). No hay WORM, S3, HA ni restore coordinado. Gate producción HOLD.

## Ampliación LAB32 v2.1

[Ingeniería de evidencia histórica y PITR](runbooks/19-siem-v2.1-evidencia-historica-pitr.md). Snapshot consistente del SIEM, warm cifrado y segmentado con ancla, consulta selectiva y cold copy de ciphertext con scrub preservando HMAC originales. Millón de filas sintéticas offline: 1.000 segmentos, 55,91 MB cifrados frente a 429,75 MB JSON (sin manifiesto), 37,8434 s local, 100.000 copias cold comprobadas; no es EPS de API. Aceptación SQLite/PG real de 48 filas exactas y hot intacto. PITR aislado PG 17 con 1.100 filas recuperadas, 99 posteriores excluidas y digest exacto. Inventario Python CycloneDX parcial y gate de advisories, bootstrap pip 26.3.1 con wheel/hash fijado; escaneo final 23/23 componentes, 0 avisos conocidos, 0 omitidos, imagen reconstruida y pip check PASS. [Cinco jobs CI PASS](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52176805136). No hay poda coordinada, custodia externa, servicio API de archivo ni failover automático. Gate producción HOLD.

## Ampliación LAB32 v2.0

[Rendimiento, resiliencia y aceptación visual](runbooks/18-siem-v2.0-rendimiento-resiliencia.md). Pool PostgreSQL limitado y separado por rol con limpieza de sesión y backpressure, carga sintética controlada 3.456 eventos/MAC por modo, 1.152 lotes, 288 reenvíos, cero pendientes. **294 pruebas aprobadas**, [cuatro jobs PASS en CI](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52169061355): 357,23 frente a 173,42 lotes/s PG pool/directo (corridas distintas; no SLA). Caída deliberada DB, readiness 503/liveness 200, alerta Prometheus disparada y recibida por Alertmanager interno, 202 filas preservadas por recuento y 8 nuevas verificadas tras recuperación. Chromium real PASS en ocho contratos. Compose ocho servicios; esquema sin cambio; no HA/PITR, escaneo de release ni carga sostenida; gate producción HOLD.

## Ampliación LAB32 v1.9

[Staging reproducible, recuperación y aceptación](runbooks/17-siem-v1.9-staging.md): orquestador por fases, Compose de siete servicios, instalador Ubuntu sin sudo, perfiles de red interna y secretos mínimos, PostgreSQL de fixture con contratos y restore aislado, Prometheus y Grafana preaprovisionados. Ensayo local real en procesos separados con TLS, 16 activos/2 tenants, 32 lotes únicos/16 reenvíos, 112 filas verificadas, 32 casos, recuperación tras SIGKILL sin pérdida de lotes sintéticos y copia cifrada restaurada en cuarentena. **284 pruebas aprobadas** (13 nuevas); [Aceptación nativa en GitHub Actions](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52166687656) PASS en job acceptance: PG 17 esquema 9, 64 lotes/194 filas, aislamiento y rollback, restore en cuarentena, siete servicios Compose, HTTPS real, Prometheus y seis paneles Grafana provisionados, smoke de 8 filas. Sin certificación de producción. Gate HOLD producción.

## Ampliación LAB32 v1.8

[SIEM de escala empresarial: PostgreSQL, concurrencia y observabilidad](runbooks/16-siem-v1.8-escala.md): candidato PG 17, esquema 9, particiones diarias UTC de índice, registro global de claves y conservación HMAC, worker con rol dedicado y clave audit limitada, claim no bloqueante por tenant compatible con API, ejecución paralela acotada; scripts SQL 17–20 y harness de aceptación nativa (no ejecutados). Exporter HTTP loopback independiente con snapshots privados, métricas y dashboard Prometheus/Grafana candidatos. **271 pruebas aprobadas** en entorno local (incluye mocks PG), benchmark SQLite real de hasta 16 tenants y 6.144 filas por corrida, cero pendientes. SQLite permanece en esquema 8. PostgreSQL, Prometheus/Grafana nativos, navegador, despliegue y carga sostenida pendientes. Gate HOLD.

## Ampliación LAB32 v1.7

[Operación autónoma, supervisión y recuperación](runbooks/15-siem-v1.7-operacion.md): worker SQLite continuo o de una vuelta, programación y backoff persistentes por tenant, exclusión con transacción, SAVEPOINT, recuperación abrupta, emisor local continuo, contrato v2 de progreso compatible con spool v1, informes HMAC y dashboard de estados. Esquema 8; **250 pruebas aprobadas** incluidas caída real y caso abierto sin tick manual por HTTPS loopback. Microbenchmark sintético reproducible; no representa capacidad productiva. Migrar offline; worker PostgreSQL, productores nativos, navegador, proxy, HA y staging pendientes. Gate HOLD.

## Ampliación LAB32 v1.6

[Ingeniería de recolección SIEM](runbooks/14-siem-v1.6-recoleccion.md): seis perfiles nativos de exportación, lectura real acotada, proyección sin texto libre, cursor atómico ligado al ACK, rotación coordinada, separación de procedencia, ventana local por observación y recepción, filtro de origen, archivo HMAC v2 compatible con v1. SQLite esquema 7, 226 pruebas y trayecto de HTTPS real sobre fixture. Productores nativos, navegador, PostgreSQL y worker continuo pendientes. No se conectan servidores productivos; gate HOLD.

## Ampliación LAB32 v1.5

[SIEM propio](runbooks/13-siem-v1.5.md): cola durable, emisor HTTPS con secuencia separada, 14 códigos normalizados sintéticos de seis fuentes, índice y búsqueda por tenant, cuatro reglas temporales integradas al SOC, referencias HMAC, exportación privada, retención y latencias operativas. SQLite esquema v6, migración offline; 203 pruebas. No lee logs del host ni instala worker; gate HOLD.

## Ampliación LAB32 v1.4

[Centro SOC](runbooks/12-soc-v1.4.md): nueve reglas declarativas, correlación por activo, casos agrupados, señales independientes del flujo, responsables, HMAC de evidencia y cronología, notificaciones internas y dashboard. Gestores administran; editores sólo casos asignados. SQLite esquema v5; migración explícita offline. 178 pruebas; gate HOLD. No envía notificaciones externas ni ejecuta remediación.

## Ampliación LAB32 v1.3

[Inventario y agentes Python](runbooks/11-activos-agentes-v1.3.md). Inventario por tenant, credencial de máquina revocable, heartbeat HTTPS, secuencia idempotente, retención y reglas de hallazgos; nueva pantalla Activos y agentes. El colector es sintético por defecto. Migración a esquema 4 offline; SQL PostgreSQL, proxy y prueba visual pendientes. No se conecta infraestructura productiva ni se habilitan órdenes remotas.

## Ampliación LAB32 v1.2

[Identidad MFA, recuperación y migración v3](runbooks/10-identidad-mfa-v1.2.md). TOTP mediante biblioteca criptográfica, anti-replay persistente, alta y sustitución confirmadas, recuperación de un solo uso y revocación de sesiones. **Migrar las instalaciones existentes offline, no reinicializar.** PostgreSQL, Docker, IdP/WebAuthn y prueba visual permanecen pendientes.

## Ampliación LAB32 v1.1

[Identidades, configuración, migración y aceptación](runbooks/09-ampliacion-v1.1.md). Nuevas funciones: alta de cuentas ficticias, gestión limitada de roles/estado, revocación propia y del tenant, configuración TOML, esquema SQLite v2 y prueba HTTP real. PostgreSQL/RLS v2 y Compose siguen candidatos. Si ya instalaste v1, **no reinicialices**: sigue la migración explícita offline del runbook 09.

## Interfaz web LAB32

[Guía de arranque y catorce pantallas](runbooks/08-frontend.md) · [Código frontend](app/web_static/) · [Contratos de seguridad web](tests/test_web.py). Interfaz local en https://127.0.0.1:9443/ después de iniciar Uvicorn y configurar TLS de aula; prueba visual Chromium real aprobada en v2.0 (ocho contratos); Safari, Firefox y auditoría de accesibilidad pendientes.

## Empezar

Desde carpeta del módulo, en entorno Python 3.12 con dependencias verificadas:

~~~bash
python3 -m unittest discover -s tests -v
python3 -m app.demo
python3 -m app.ops
python3 -m app.supply
~~~

Para preparar entorno vea [runbook local](runbooks/01-local.md). El entorno editorial tenía dependencias instaladas; consultar requirements-test.txt y revisar versiones/lock si se instala en otro host. Los tests crean temporales e identidades ficticias; no se intercambia información con servicios externos. TLS únicamente loopback, puerto efímero. Nunca publicar archivos privados.

### Arquitectura y madurez

| Capa | Ejecutado localmente | Candidato / pendiente |
|---|---|---|
| API/seguridad | FastAPI, DTO, validación, tokens opacos, scrypt, revocación, ACL, administración de identidades, TOTP y recuperación, frontend web y contratos TLS | IdP/WebAuthn, validación visual y protección distribuida |
| Transporte | HTTPS real loopback y CA efímera | Nginx y TLS de staging, DNS, certificados reales |
| Datos | SQLite WAL esquema 8, CAS concurrente/rollback, AES-GCM AAD | PostgreSQL 17 esquema 9, roles/RLS, particiones y worker implementados como candidatos no ejecutados |
| Documento/IA | versionado, intención simulada, filtrado lexical | PDF, FES real, entrega, vector store/LLM, agentes |
| Operación | auditoría HMAC, exporter HTTP real, benchmark SQLite, restore sellado, ledger y quarantine | Prometheus/Grafana, Nginx/Compose, KMS, PITR y DR multidominio |
| DevSecOps | tests, manifest, inventario versiones, Ed25519 efímera | build/SBOM/provenance/CI, aprobación release |

## Índice del libro

### I · Arquitectura, objetivos, amenazas e infraestructura

- [01 · Del conocimiento fragmentado a un sistema verificable](01-del-curso-al-sistema.md)
- [02 · Requisitos, límites y criterios de aceptación](02-objetivos-alcance.md)
- [03 · Inventario y clasificación de activos](03-activos-flujos.md)
- [04 · Modelado de amenazas y fronteras de confianza](04-modelo-amenazas.md)
- [05 · Arquitecturas local, staging y producción](05-arquitectura-objetivo.md)
- [06 · Dimensionamiento VPS y límites medibles](06-vps-capacidad.md)
- [07 · Host Linux: baseline y seguridad de administración](07-linux-y-hardening.md)
- [08 · Redes, direccionamiento y segmentación](08-red-segmentacion-dns.md)
- [09 · TLS real, PKI y gestión de certificados](09-dns-tls-pki.md)
- [10 · Reverse proxy, validación de origen y límites](10-proxy-y-headers.md)
- [11 · Contenedores, aislamiento y runtime](11-contenedores.md)
- [12 · Secretos, llaves y ciclo de vida](12-secretos-y-llaves.md)

### II · Desarrollo seguro de la aplicación y la identidad

- [13 · Preparación local y recorrido inicial](13-instalacion-reproducible.md)
- [14 · Capas de software y contrato API](14-capas-y-contratos-api.md)
- [15 · DTO, JSON y control de recursos](15-validacion-entrada.md)
- [16 · Identidades, almacenamiento de contraseñas y onboarding](16-identidad-y-passwords.md)
- [17 · Sesiones opacas, expiración y revocación](17-sesiones-revocacion.md)
- [18 · Autorización por rol, tenant, objeto y propósito](18-autorizacion.md)

### III · Datos, criptografía y lógica de negocio

- [19 · Modelo relacional: identidad, tenant y claves compuestas](19-modelo-relacional.md)
- [20 · Transacciones, bloqueo, CAS y rollback](20-transacciones-y-concurrencia.md)
- [21 · PostgreSQL: roles, RLS y contexto por transacción](21-postgres-rls.md)
- [22 · Conexiones, pools y migraciones sin ampliar privilegios](22-pool-y-migraciones.md)
- [23 · Cifrado autenticado: AES-GCM aplicado a documentos](23-cifrado-documentos.md)
- [24 · Versiones inmutables, almacenamiento y límites de archivo](24-documentos-y-versiones.md)
- [25 · Intención de firma: versión, idempotencia y expediente](25-intencion-firma.md)
- [26 · RAG: filtrado antes de recuperación, no censura posterior](26-rag-y-permisos.md)
- [27 · Workers, outbox, tareas diferidas e idempotencia](27-colas-tareas-idempotencia.md)

### IV · Privacidad, operación, respuesta y continuidad

- [28 · Privacidad por diseño y ciclo de vida](28-privacidad-minimizacion.md)
- [29 · Auditoría transaccional y evidencia de integridad](29-auditoria-y-ancla.md)
- [30 · Observabilidad: métricas, logs, trazas y privacidad](30-logs-y-metricas.md)
- [31 · SLI, SLO y presupuesto de error](31-slo-error-budget.md)
- [32 · Detección defensiva, SIEM y respuesta escalonada](32-deteccion-y-soc.md)
- [33 · Backup consistente, WAL y cifrado de copias](33-diseno-backup.md)
- [34 · Restaurar sin reactivar datos ni identidades antiguas](34-restore-cuarentena.md)
- [35 · BIA, objetivos de recuperación y prueba funcional](35-bia-rto-rpo.md)
- [36 · Respuesta a incidentes, responsabilidades y comunicación](36-incidentes-runbook.md)

### V · DevSecOps, auditoría y gestión de cambios

- [37 · DevSecOps y el pipeline como sistema de control](37-devsecops.md)
- [38 · Dependencias, SBOM, VEX y contexto de vulnerabilidad](38-dependencias-sbom.md)
- [39 · Manifiesto de fuente, integridad y firma de artefacto](39-manifiesto-y-firma-release.md)
- [40 · Estrategia de pruebas, contratos, oráculos y cobertura](40-estrategia-pruebas.md)
- [41 · Evaluación autorizada y gate de despliegue](41-auditoria-y-gate.md)
- [42 · Releases, canary, rollback y deriva](42-gestion-cambios.md)

### VI · Casos de negocio y defensa final

- [43 · Arquitectura de referencia para gestor documental y firma](43-implementacion-firmatraza.md)
- [44 · Arquitectura de referencia para RAG y agentes](44-implementacion-deepquery.md)
- [45 · Arquitectura de referencia para ERP, nómina y BI](45-erp-y-nomina.md)
- [46 · Cumplimiento aplicado: responsabilidades, terceros y fechas](46-privacidad-legal-proveedores.md)
- [47 · Riesgo residual, controles e integración con SGSI](47-gestion-riesgos-sgsi.md)
- [48 · Evolución: de single-node a mayor escala](48-multitenancy-escala.md)
- [49 · Roadmap operativo de 90 días](49-plan-30-60-90.md)
- [50 · Proyecto integrador y defensa técnica](50-proyecto-final.md)

## Código y configuración

- [Aplicación Python](app): API, dominio, DB, criptografía, TLS, backup, CLI, cliente, operaciones, manifiesto.
- [Pruebas](tests) y [registro de ejecución](registro-pruebas.md).
- [Compose base](compose.yaml), [override PostgreSQL](compose.postgres.yaml), [SQL candidato](infra/postgres), [Nginx](infra/nginx), [Prometheus](infra/observabilidad), [CI candidato](infra/ci).

## Laboratorios
- [L01-arranque](laboratorios/L01-arranque.md)
- [L02-contratos](laboratorios/L02-contratos.md)
- [L03-tls](laboratorios/L03-tls.md)
- [L04-limites](laboratorios/L04-limites.md)
- [L05-host](laboratorios/L05-host.md)
- [L06-identidad](laboratorios/L06-identidad.md)
- [L07-rate](laboratorios/L07-rate.md)
- [L08-sesion](laboratorios/L08-sesion.md)
- [L09-revocacion](laboratorios/L09-revocacion.md)
- [L10-tenant](laboratorios/L10-tenant.md)
- [L11-roles](laboratorios/L11-roles.md)
- [L12-rotacion](laboratorios/L12-rotacion.md)
- [L13-cifrado](laboratorios/L13-cifrado.md)
- [L14-versiones](laboratorios/L14-versiones.md)
- [L15-concurrencia](laboratorios/L15-concurrencia.md)
- [L16-rollback](laboratorios/L16-rollback.md)
- [L17-firma](laboratorios/L17-firma.md)
- [L18-reintento](laboratorios/L18-reintento.md)
- [L19-rag](laboratorios/L19-rag.md)
- [L20-supresion](laboratorios/L20-supresion.md)
- [L21-auditoria](laboratorios/L21-auditoria.md)
- [L22-metricas](laboratorios/L22-metricas.md)
- [L23-slo](laboratorios/L23-slo.md)
- [L24-recuperacion](laboratorios/L24-recuperacion.md)
- [L25-bia](laboratorios/L25-bia.md)
- [L26-incidente](laboratorios/L26-incidente.md)
- [L27-contenedores](laboratorios/L27-contenedores.md)
- [L28-cadena](laboratorios/L28-cadena.md)
- [L29-gate](laboratorios/L29-gate.md)
- [L30-compose-staging](laboratorios/L30-compose-staging.md)
- [L31-postgres-staging](laboratorios/L31-postgres-staging.md)
- [L32-dr-staging](laboratorios/L32-dr-staging.md)

## Runbooks

- [Runbook 01 · Arranque y validación local](runbooks/01-local.md)
- [Runbook 02 · Compose, Nginx y monitoreo (candidato no ejecutado)](runbooks/02-compose.md)
- [Runbook 03 · PostgreSQL 17, roles, RLS y API (candidato no ejecutado)](runbooks/03-postgres.md)
- [Runbook 04 · Copia y restore en cuarentena (SQLite)](runbooks/04-backup-restore.md)
- [Runbook 05 · Ejercicio simulado de respuesta a incidentes](runbooks/05-incidente.md)
- [Runbook 06 · Release y rollback](runbooks/06-release-rollback.md)
- [Runbook 07 · Custodia y rotación de claves](runbooks/07-claves.md)
- [Runbook 08 · Interfaz web](runbooks/08-frontend.md)
- [Runbook 09 · Ampliación v1.1](runbooks/09-ampliacion-v1.1.md)
- [Runbook 10 · Identidad MFA v1.2](runbooks/10-identidad-mfa-v1.2.md)
- [Runbook 11 · Inventario y agentes v1.3](runbooks/11-activos-agentes-v1.3.md)
- [Runbook 12 · Centro SOC v1.4](runbooks/12-soc-v1.4.md)
- [Runbook 13 · SIEM propio v1.5](runbooks/13-siem-v1.5.md)
- [Runbook 14 · Ingeniería de recolección SIEM v1.6](runbooks/14-siem-v1.6-recoleccion.md)
- [Runbook 15 · Autonomía y supervisión SIEM v1.7](runbooks/15-siem-v1.7-operacion.md)
- [Runbook 16 · Escala SIEM v1.8](runbooks/16-siem-v1.8-escala.md)
- [Runbook 17 · Staging y recuperación v1.9](runbooks/17-siem-v1.9-staging.md)
- [Runbook 18 · Rendimiento, resiliencia y browser v2.0](runbooks/18-siem-v2.0-rendimiento-resiliencia.md)
- [Runbook 19 · Evidencia histórica, PITR y supply chain v2.1](runbooks/19-siem-v2.1-evidencia-historica-pitr.md)
- [Runbook 20 · Historia continua y búsqueda unificada v2.2](runbooks/20-siem-v2.2-historia-continua.md)
- [Runbook 21 · Custodia distribuida y restore coordinado v2.3](runbooks/21-siem-v2.3-custodia-distribuida.md)
- [Runbook 22 · Resiliencia criptográfica y PITR coordinado v2.4](runbooks/22-siem-v2.4-resiliencia-criptografica-pitr.md)

## Anexos y proyecto

- [Comandos ejecutados](anexos/A-ejecuciones.md) · [Regresión](anexos/B-regresion.md) · [80 comandos de referencia](anexos/C-catalogo-comandos.md) · [50 recetas](anexos/D-recetas.md)
- [48 criterios staging](anexos/E-staging.md) · [12 talleres](anexos/F-talleres.md)
- [Despliegue por niveles](anexos/J-despliegue.md) · [Aplicaciones de negocio](anexos/K-arquitecturas-negocio.md) · [Traza de 31 módulos](anexos/L-matriz-curso.md)
- [24 plantillas](plantillas/README.md) · [Glosario](glosario.md) · [Fuentes](referencia/fuentes.md) · [Evaluación](evaluacion.md) · [Soluciones](soluciones.md)

**Estado:** redactado y probado localmente, pendiente de aprobación editorial. Gate HOLD para staging/producción. Las pruebas no son certificación, ni acreditación legal, ni evaluación de ningún SaaS real. Las configuraciones de staging v1.9 y v2.0 se desplegaron en runner efímero de CI; no se desplegaron en infraestructura propia ni productiva. Revisar requisitos, dependencias, versiones, roles, secretos y controles en sandbox propio. No usar datos reales. No se asigna licencia.

Anterior: [Módulo 31](../31-legislacion-privacidad/README.md). Fin del itinerario de 32 módulos; siguiente paso recomendado: revisión editorial, staging autorizado y mantenimiento continuo.


### v2.5 candidato: vigilancia autónoma

[Runbook 23](runbooks/23-siem-v2.5-vigilancia-custodia.md) · 356 pruebas locales PASS (348 previas + 8 nuevas). Snapshot, exportador y reglas; [CI 2/2 PASS](https://github.com/automatizaml/fundamentos_ciberseguridad/actions/runs/52204087272); aceptación nativa S3/PG v2.5 pendiente. Gate HOLD.

### v2.5.1 candidata

[Runbook 24](runbooks/24-siem-v2.5.1-auditoria-versiones.md) · Auditoría de versiones por empresa con referencia externa y hasta 128 lotes SQL. 46/46 pruebas focalizadas, incluidas 9 nuevas. SQLite real y metadatos S3 simulados. Producción en HOLD.

### v2.6 candidata

[Runbook 25](runbooks/25-siem-v2.6-inventario-reanudable.md) · Recorrido reanudable por empresa, prioridad por retención y detección de cambios de versión. 62/62 pruebas focalizadas, 16 nuevas. Se verificaron 129 lotes en cinco páginas con SQLite y metadatos S3 simulados. Aceptación nativa pendiente. Producción en HOLD.

### v2.7 candidata

[Runbook 26](runbooks/26-siem-v2.7-operacion-incidentes.md) · Operación programable por empresa, incidentes con reconocimiento y cierre verificado, métricas agregadas, tablero y canales locales de ensayo. 77/77 pruebas focalizadas, 15 nuevas. Aceptación nativa pendiente. Producción en HOLD.

### v2.8 candidata

[Runbook 27](runbooks/27-siem-v2.8-rendimiento-y-recuperacion.md) · [Mediciones](evidencias/v2.8-laboratorio.json) · Dos productores concurrentes, recuperación tras fallo de réplica y comparación de páginas de 4 y 16 lotes. 405 pruebas locales en dos ejecuciones. SQLite y copias locales con metadatos simulados. Aceptación nativa pendiente. Producción en HOLD.
