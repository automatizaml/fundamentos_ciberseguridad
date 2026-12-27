# L22-metricas · Cardinalidad y privacidad

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../30-logs-y-metricas.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k metrics_no_ids -v
~~~

## Interpretar resultados

**Oráculo:** counter clases HTTP, no ID de doc ni tenant.

Meter sólo suma y contador; no percentiles ni logs de cuerpo.

## Extensión de práctica
Escribe SLI de operación sin etiqueta tenant_id y cómo medir p95 con histograma.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
