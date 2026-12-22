# Lección 23 — Cardinalidad, churn y presupuesto de series/streams

[Índice](README.md) · [Anterior](22-histogramas.md) · [Siguiente](24-exporters.md)

## Desarrollo técnico

Cada combinación labels serie. 8 rutas ×5 códigos ×4 instancias ×3 entornos=480 combinaciones potenciales por counter. Histogram 12 buckets incluido +Inf más sum/count multiplica14→6720. Producto cota, no todas existentes. Aula 100 llamadas service=api/status=2xx producen 1 serie sin request ID y 100 con UUID. Churn crea nuevas series aunque concurrentes pocas; TSDB retiene historial.

Evita labels usuario, tenant ilimitado, IP, URL/path, error detallado, hash documento o traceID. Detalles minimizados en logs/metadata protegida; trazas/exemplars según soporte. SaaS por clase instancia/plan/región acotada, reporte tenant en backend autorizado con costo. Dashboard variable no acceso. Métricas introspección series activas, samples ingested, scrape duration, dropped targets, WAL/remote queue (nombres versión). Presupuesto por job y revisión previa. Label controlado por cliente puede generar cardinalidad; limita dominio emisor. Loki streams costo diferente de samples. Cambia dimensiones y cuenta, nunca carga real. Si series bajan súbitamente, investigar pérdida de etiquetas antes de felicitar ahorro.

## Práctica y evidencia

- [Laboratorio 19: cardinalidad](laboratorios/19-cardinalidad.md) · [Código](codigo/cardinalidad.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R717, R718, R719, R732 en el [catálogo de fuentes](../../docs/referencias.md).
