# Glosario técnico — módulo 24

[Índice](README.md)

| Término | Definición |
|---|---|
| Telemetría | Señales emitidas por sistema |
| Observabilidad | Capacidad de investigar estados a partir de salidas |
| Auditoría | Registro de decisiones/acciones y autoridad |
| Event-time / ingest-time | Ocurrencia / recepción |
| UTC | Referencia temporal; no reloj monotónico |
| Monotónico | Reloj local para duración sin saltos civiles |
| NTP / chrony | Sincronización / implementación y herramientas |
| PRI | Facility×8+severity en syslog |
| Journal cursor | Posición opaca para lectura journal |
| Inode / offset | Identidad filesystem / posición de lectura |
| Backpressure | Presión del consumidor al productor |
| ACK | Confirmación cuyo alcance debe definirse |
| At-least-once | Entrega con posible repetición |
| Idempotencia | Reintento sin efecto adicional |
| Watermark | Límite estimado de avance en event-time |
| Checkpoint | Punto de integridad confiable |
| FIM | Monitoreo de cambios de archivo |
| Counter / gauge | Acumulación / valor instantáneo |
| Histogram / summary | Distribución agregada / cuantiles cliente según implementación |
| Serie | Nombre de métrica y labels |
| Scrape | Obtención de muestras |
| Exporter | Adaptador de fuente a métricas |
| TSDB / WAL | DB series temporales / registro previo escritura |
| PromQL | Lenguaje de consultas Prometheus |
| Label / cardinalidad | Dimensión / cantidad de combinaciones |
| Churn | Rotación de series/streams a lo largo del tiempo |
| SLI / SLO / SLA | Indicador / objetivo / acuerdo |
| Burn rate | Tasa relativa de consumo presupuesto de error |
| Recording rule | Expresión evaluada y almacenada |
| Pending / firing | Condición pendiente / alerta activa |
| Inhibición | Supresión de notificación por otra alerta |
| Silence | Supresión temporal según matchers |
| Loki / LogQL | Backend logs / lenguaje de consulta |
| Alloy | Recolector configurable |
| Trace / span | Operación distribuida / segmento |
| Context propagation | Transmisión de contexto de observación |
| Sampling | Selección de subconjunto de trazas |
| OTel | OpenTelemetry, instrumentación y transporte señales |
| SIEM | Gestión de información y eventos de seguridad |
| SOC | Capacidad organizacional de operaciones de seguridad |
| Wazuh | Plataforma de telemetría/análisis y seguridad |
| Sigma | Formato portable de reglas de detección |
| IDS | Detección de intrusión |
| EPS | Eventos por segundo |
| FP / FN | Falso positivo / falso negativo |
| Precision / recall | TP/(TP+FP) / TP/(TP+FN) |
| Dead man's switch | Alerta por falta de señal esperada |
| Canario | Evento benigno de prueba end-to-end |
| Runbook | Procedimiento autorizado de diagnóstico y escalamiento |
