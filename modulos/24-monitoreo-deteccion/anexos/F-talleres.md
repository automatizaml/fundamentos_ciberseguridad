# Anexo F — Ocho talleres integradores con soluciones razonadas

[Índice](../README.md). Todas las fuentes, identidades y escenarios ficticios. Resuelve primero y compara. No usar servidores reales.

## 1. Instrumentación sin fuga de información

Diseña evento document.read con event_id, source, action, outcome, origen/ingesta UTC, actor/tenant ficticios y trace_id. ¿Qué pasa si campos extra incluyen un documento ficticio? Ejecuta evento.py y redaccion.py: entrada cerrada rechaza extras, función minimizadora toma campos permitidos, pseudonimiza actor por tenant y nunca imprime clave. Mismo actor en distinto tenant da referencia distinta. No prueba anonimización/identidad. Propuesta de producción: emitir evento mínimo desde aplicación, autoridad tenant derivada de sesión, esquemas versionados, logs de consultas y retención.

## 2. Cronología y rotación con pérdida de enlace

Dos relojes: tiempo A 100ms, offset100 ±50; B80ms offset0 ±50, intervalos se solapan, no orden causal. Ejecuta reloj.py. rotacion.py muestra evt-2 en inode anterior y evt-3 en nuevo. Cola 200eps×450B×3600=324MB brutos; si entrega 250/s, producción200, se drenan 720k en4h. spool.py persiste pendientes y FULL; dedup.py diferencia repetido/conflicto. Solución: mantener offsets de generación y ack durable; no concluir entrega por ACK red, monitorear oldest age y coverage.

## 3. Métricas de disponibilidad y errores

A 10 requests/1 error, B990/1 error. Global 2/1000=.2%, no 5,05% media de tasas. SLO 99,9% burn2. 30d/720h, persistencia2 por1h consume ≈.278% presupuesto. Con 1% malas burn10, ventanas corta/larga ≥6 → firing en modelo, total0 unknown. counter.py reset e histograma.py p80. Diseña PromQL sum rate por env/job, volumen y no-data separados; motor no verificado. No contar 403 esperado como fallo de seguridad o disponibilidad sin definir población.

## 4. Prometheus, Grafana y Alertmanager

Lee archivos referencia. Preflight no ejecutado; las pruebas YAML sólo parsing local. Target down for2m, eval15s: si condición desde t0, t1m45 pending, t2m firing; ausencia activa regla separada. Usa alerta.py para condición y no-data, agrupacion.py para prod/api sin inhibir dev/api. Panel ratio/volumen/up/absent; variable no ACL. Valida hipotéticamente en sandbox con promtool y receptor no real, alerta accionable sin documento. Prueba que recovery cierra alerta, no expediente automáticamente.

## 5. Loki, Alloy y trazas Deepquery

Selecciona env/service stream, json outcome exacto; cuenta 3 eventos en fixture, una denegación; jq se ejecutó, LogQL no. Trace root120ms, children80 y70 solapados, no sumar150. Parser/worker egress fuera matriz REVIEW. Diseñar SLI TTFT/finalización y cola ingesta, spans sin prompts/respuestas/embedding, audit completo de decisión. Añadir canary sin datos reales. Probar pérdida posición de colector ficticio y no-data, detectar duplicados/tardíos sin alterar infraestructura.

## 6. Detección de acceso y FIM para Firmatraza

Misma identidad tenant-a 3 denied en 5m y success: match de revisión, no incidente. Otro tenant/mismo actor no match. FIM cambia configuración y elimina política; compara ticket/versión. La cadena SHA256 rechaza truncado y recomputado con checkpoint anterior; no es WORM. pipeline.py produce dos accepted, duplicate, conflict, invalid, una alerta y campos mínimos. Solución: preserve original firma en almacén adecuado, no mandar documento a SIEM; rol auditor separado, contraseña/tokens excluidos. Test Wazuh/Sigma real pendiente.

## 7. Odoo y costo

DB calls delta20/10s=2/s, 1600ms/20=80ms media; reset no negativo. Correlaciona proxy, locks, workers/cron, almacenamiento y restore. 100eps×500×30d=129.6GB bruto; .4 compresión,2 replicas=103.68GB + WAL/índice/backup. 6000 series/15s=34.56M muestras/día. No datos nómina ni SQL. Si reprocesar tras outage, volumen replay se suma al normal, no confiar en media. Diseña alertas sobre backup stale y cola, no costo real.

## 8. Expediente, calidad y meta-monitoring

quality expected4 unique2 duplicate1→coverage50%, fresh=True. No confundir frescura con completitud. watchdog heartbeat99 probe70 now100 limit10→PIPELINE_STALE. Matriz confusión TP1 FP1 FN1 TN2, precisión .5, recall .5, FPR .333. Define caso positivo, benigno y desconocido, separar detección y notificación, canal independiente. Gate 31/63 local, 32 pendientes; PENDIENTE. En vez de marcar éxito, asigna criterio, responsable y evidencia al control real.

Rúbrica común: 25% explicación técnica, 25% cálculos y evidencia local, 25% control negativo, 25% límites/criterio staging. Si falta autorización/datos sintéticos detener.
