# Módulo 24 — Monitoreo, logs, sincronización y detección de amenazas

[Curso](../../README.md) · [Programa](../../docs/programa.md) · [Anterior: seguridad cloud/VPS](../23-seguridad-cloud/README.md)

**Versión 0.24 · 22 de diciembre de 2026 · disponible para revisión.** 48 lecciones, 32 laboratorios Python, 176 pruebas, 297 comandos ejecutados, 138 consultas y preflight adicionales de referencia, 74 recetas, 32 controles de staging pendientes, 8 talleres integradores, 18 plantillas y 64 fuentes nuevas.

La protección preventiva no basta si no puedes detectar anomalías ni reconstruir decisiones. Este módulo desarrolla el camino de una señal desde su fuente hasta una alerta accionable: tiempo, contrato, almacenamiento, entrega, consultas, correlación, privacidad, integridad y evaluación. Énfasis en VPS Ubuntu, Compose, Prometheus, Grafana, Loki, Alloy, OpenTelemetry, Wazuh, SIEM y arquitecturas pequeñas/escalables. Los casos Firmatraza, Deepquery, Odoo y Softland son hipotéticos y no evalúan sistemas reales.

## Competencias medibles

- Interpretar señales, definir fuente, esquema, reloj, autoridad y custodia; validar contratos y datos mínimos.
- Explicar journald, syslog, rotación, inodes, colas, replay, dedup, integridad y FIM.
- Normalizar telemetría de Nginx, PostgreSQL, Windows y Docker; identificar límites de métrica y de registro.
- Diseñar series y consultas PromQL, reset, histogramas, cardinalidad, matching, SLI/SLO, no-data y burn rate.
- Diseñar rules y pruebas, Alertmanager/Grafana, LogQL/Loki/Alloy, trazas/OTel, con seguridad de consultas.
- Comprender SIEM/Wazuh/Sigma/IDS, ventanas, alertas, evaluación de detección y meta-monitoring.
- Definir capacidad, continuidad y criterios de staging con casos propios ficticios.

## Ruta de estudio

| Bloque | Lecciones | Entregable |
|---|---|---|
| I. Fundamentos y evidencia | 01–13 | Contrato/tiempo, transporte, custodia |
| II. Fuentes y métricas | 14–24 | Normalización, instrumentación, consultas |
| III. Alertamiento y stacks | 25–32 | SLI/alerta, dashboard, logs y trazas |
| IV. Detección y calidad | 33–42 | Regla, ventanas, SIEM, cobertura y capacidad |
| V. Arquitecturas y proyecto | 43–48 | Firmatraza, Deepquery, Odoo, runbook y gate |

Prerrequisitos módulos 03–08, 10–11, 14–23; Python 3, JSON/YAML y lectura Linux. Estimación propuesta 75–100 h según experiencia. Todas las prácticas ejecutadas son locales sin privilegios. Python 3.12 y PyYAML verificados; no instalar automáticamente. Para ejercicios posteriores de plataforma, sólo sandbox propio con autorización, sin datos reales; no consultar logs de sistemas personales/empresas ni desplegar agentes en producción. Ver [registro](registro-pruebas.md) y [seguridad](../../docs/seguridad-laboratorios.md).

## Lecciones (48)

1. [Monitorización, observabilidad, auditoría y detección: cuatro problemas distintos](01-observabilidad.md)
2. [Arquitecturas de observabilidad de un VPS a múltiples servidores](02-arquitectura.md)
3. [Modelo de datos de log: timestamp, actor, acción, resultado y versión](03-eventos.md)
4. [UTC, NTP, chrony, reloj monotónico y reconstrucción de cronologías](04-tiempo.md)
5. [Linux journald: campos confiables, persistencia, rotación y consultas](05-journald.md)
6. [Syslog RFC5424, PRI, framing y transporte autenticado](06-syslog.md)
7. [Minimización, pseudonimización, redacción y protección de consultas](07-privacidad.md)
8. [Rotación de logs, inodos, copytruncate, offsets y backpressure](08-archivos.md)
9. [Agentes, colas durables, confirmaciones y reintentos](09-entrega.md)
10. [Identidad, replay, ventanas de deduplicación y conflictos](10-deduplicacion.md)
11. [Cadena de custodia, hashes, checkpoints y conservación independiente](11-integridad.md)
12. [Auditd, autenticación, sudo y configuración](12-linux-audit.md)
13. [File Integrity Monitoring: baseline, hashes, metadata y listas autorizadas](13-fim.md)
14. [Logs Nginx, reverse proxy, latencia upstream y rutas normalizadas](14-nginx.md)
15. [PostgreSQL: logs, pg_stat_activity, pg_stat_statements, locks y WAL](15-postgres.md)
16. [Eventos Windows, Security Log, Sysmon y fuentes](16-windows.md)
17. [Docker: stdout/stderr, logging drivers y salud del colector](17-docker.md)
18. [Series temporales, gauges, counters, histogramas y unidades](18-metricas.md)
19. [Prometheus: targets, scrape, service discovery, relabel y staleness](19-scrape.md)
20. [PromQL I: selectores, instant/range vectors, rate e increase](20-promql.md)
21. [PromQL II: agregación, matching, ratios ponderados y no-data](21-promql-avanzado.md)
22. [Histogramas clásicos/nativos, percentiles y SLO de latencia](22-histogramas.md)
23. [Cardinalidad, churn y presupuesto de series/streams](23-cardinalidad.md)
24. [Node exporter, blackbox exporter, cAdvisor y métricas host](24-exporters.md)
25. [SLI, SLO, SLA, error budget y burn rate multiventana](25-sli-slo.md)
26. [Recording rules, alerting rules, pending/firing y pruebas](26-reglas.md)
27. [Alertmanager: grouping, routing, inhibición, silencios y canal](27-alertmanager.md)
28. [Grafana: dashboards, variables, permisos y diagnóstico](28-grafana.md)
29. [Loki: streams, labels, chunks, storage y multitenancy](29-loki.md)
30. [LogQL: selectores, filtros, JSON, errores y métricas derivadas](30-logql.md)
31. [Grafana Alloy: discovery, procesamiento, posiciones y entrega](31-alloy.md)
32. [OpenTelemetry, spans, context propagation, sampling y Tempo](32-trazas.md)
33. [SIEM: normalización, correlación, indexación, alertas y casos](33-siem.md)
34. [Wazuh: agentes, servidor, indexer, dashboard y seguridad](34-wazuh.md)
35. [Sigma, detección como código y relación con ATT&CK](35-sigma.md)
36. [Event-time, watermark, ventanas y eventos tardíos](36-correlacion.md)
37. [Detección defensiva de autenticación y autorización anómalas](37-deteccion-auth.md)
38. [IDS, Suricata, Zeek, flow logs y límites de visibilidad](38-red-deteccion.md)
39. [Calidad, cobertura, freshness y canarios end-to-end](39-calidad.md)
40. [Matriz de confusión, precisión, recall, prevalencia y evaluación](40-evaluacion.md)
41. [EPS, retención, dimensionamiento y FinOps](41-capacidad.md)
42. [Meta-monitoring, dead man's switch y respuesta escalonada](42-operacion.md)
43. [Caso Firmatraza: firma, auditoría documental y multitenancy](43-firmatraza.md)
44. [Caso Deepquery: RAG, trazabilidad y seguridad de agentes](44-deepquery.md)
45. [Caso Odoo y SQL Server: workers, DB, nómina y continuidad](45-odoo.md)
46. [Taller gradual: Prometheus, Grafana, Loki, Alloy y Wazuh](46-implementacion.md)
47. [Runbooks de diagnóstico: síntomas, evidencia y retest](47-runbook.md)
48. [Expediente de aceptación: observabilidad y detección verificables](48-integrador.md)

## Laboratorios (32)

1. [pipeline](laboratorios/01-pipeline.md)
2. [evento](laboratorios/02-evento.md)
3. [reloj](laboratorios/03-reloj.md)
4. [rotacion](laboratorios/04-rotacion.md)
5. [syslog](laboratorios/05-syslog.md)
6. [redaccion](laboratorios/06-redaccion.md)
7. [spool](laboratorios/07-spool.md)
8. [dedup](laboratorios/08-dedup.md)
9. [integridad](laboratorios/09-integridad.md)
10. [auth](laboratorios/10-auth.md)
11. [fim](laboratorios/11-fim.md)
12. [nginx](laboratorios/12-nginx.md)
13. [db](laboratorios/13-db.md)
14. [windows](laboratorios/14-windows.md)
15. [exposicion](laboratorios/15-exposicion.md)
16. [counter](laboratorios/16-counter.md)
17. [slo](laboratorios/17-slo.md)
18. [histograma](laboratorios/18-histograma.md)
19. [cardinalidad](laboratorios/19-cardinalidad.md)
20. [proc](laboratorios/20-proc.md)
21. [alerta](laboratorios/21-alerta.md)
22. [agrupacion](laboratorios/22-agrupacion.md)
23. [consulta](laboratorios/23-consulta.md)
24. [trazas](laboratorios/24-trazas.md)
25. [sigma](laboratorios/25-sigma.md)
26. [ventana](laboratorios/26-ventana.md)
27. [flujo](laboratorios/27-flujo.md)
28. [calidad](laboratorios/28-calidad.md)
29. [evaluacion](laboratorios/29-evaluacion.md)
30. [capacidad](laboratorios/30-capacidad.md)
31. [watchdog](laboratorios/31-watchdog.md)
32. [gate](laboratorios/32-gate.md)

## Anexos y configuraciones

- [A — 65 comandos de demos, clases y suite](anexos/A-comandos-ejecutados.md)
- [B — 176 ejecuciones de pruebas individuales](anexos/B-regresion.md)
- [C — 138 consultas y preflight NO ejecutados](anexos/C-consultas.md)
- [D — 74 recetas diagnósticas](anexos/D-recetas.md)
- [E — 32 controles de staging NO ejecutados](anexos/E-staging.md)
- [F — 8 talleres integradores razonados](anexos/F-talleres.md)
- [G — PromQL, LogQL y consultas razonadas](anexos/G-consultas-razonadas.md)
- [H — 56 comandos adicionales ejecutados sobre fixtures](anexos/H-comandos-fixtures.md)
- [I — diseño práctico de despliegue gradual en VPS](anexos/I-implementacion-gradual.md)
- [Configuraciones Prometheus, Alertmanager, Grafana, Loki, Alloy, OTel, Sigma, Wazuh de referencia](referencia/README.md)
- [Plantillas CSV](plantillas/README.md) · [Glosario](glosario.md) · [Evaluación](evaluacion.md) · [Soluciones](soluciones.md) · [Registro de pruebas](registro-pruebas.md)
- [64 referencias R692–R755](../../docs/referencias.md)

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/rotacion.py
python3 -B codigo/spool.py
python3 -B codigo/histograma.py
python3 -B codigo/pipeline.py
python3 -B codigo/gate.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -v
~~~

**Resultado observado:** 176 pruebas OK; 241 ejecuciones Python y 56 utilidades sobre fixtures/versiones, total 297. Gate 31/63 PASA_LOCAL y 32 NO_EJECUTADO; PENDIENTE. Los motores y servicios de referencia no se ejecutaron. Pruebas reales de filesystem, SQLite, JSON/YAML/XML, hashes/HMAC, reloj y proc propio; modelos de detección/consulta/alertamiento no certificados ni validados en plataforma. Ninguna cuenta, aplicación, servidor, fuente de logs o sistema real fue evaluado.

**Siguiente unidad:** [módulo 25 — SOC, EDR/XDR e inteligencia de amenazas](../25-soc-edr-inteligencia/README.md).
