# Lección 32 — OpenTelemetry, spans, context propagation, sampling y Tempo

[Índice](README.md) · [Anterior](31-alloy.md) · [Siguiente](33-siem.md)

## Desarrollo técnico

Traza ejecución distribuida; span operación con trace_id/span_id/parent (o links), timestamp/status/atributos. Context propagation vincula llamadas (W3C Trace Context). Trace ID externo no autoridad tenant; validar frontera y baggage, sin secretos. No traceID label métrica. Root 0..120ms, retrieval10..90, B30..100 paralelo. Suma child80+70=150 supera root120 por solape. End-to-end no suma. trazas.py valida grafo/ciclo/parent ausente/mismo trace/tiempos, no SDK ni límites reloj remoto. Asíncrono parent puede acabar, links; waterfall no prueba autenticación.

Collector receivers (OTLP), processors (batch, memory limiter, atributos, sampling según distribución), exporters backend. Convenciones según versión. Head sampling decide temprano barato pero pierde anomalías raras; tail tras observar spans requiere buffer/afinidad/límites. Evento seguridad crítico no muestrear como traza normal. Tempo backend; Grafana correlaciona; proteger endpoints. Staging propagate traceparent en sandbox, sin PII, errores export y delivery. Modelo local no endpoint. Evitar enviar request, response, prompts o atributos sensibles. Explora parent inexistente y ciclo; no añadir spans para inflar cobertura.

## Práctica y evidencia

- [Laboratorio 24: trazas](laboratorios/24-trazas.md) · [Código](codigo/trazas.py)
- [Laboratorio 02: evento](laboratorios/02-evento.md) · [Código](codigo/evento.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R742, R743, R744, R745, R746 en el [catálogo de fuentes](../../docs/referencias.md).
