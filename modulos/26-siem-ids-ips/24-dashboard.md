# 24. Dashboards de investigación y salud

[Índice del módulo](README.md) · [Código relacionado](codigo/medicion.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de dashboards de investigación y salud. **Prerrequisito:** M24-M25 y las secciones anteriores.

Un dashboard responde fuentes faltantes, alertas relevantes, reglas voluminosas, lag, casos vencidos. Gráfico alertas/hora no incidentes/hora; aumento puede ser nueva regla o visibilidad; caída pérdida de sensor, threshold o mejora real.

Panel mínimo: inventario esperado vs observado; último heartbeat/evento; lag p50/p95/p99 y n; EPS/reject por fuente; backlog; reglas por nivel/tenant; casos abiertos prioridad/edad. Fuente de casos diferente del motor de búsqueda; zona UTC y hora local etiquetadas, última ingestión. Pérdida por delta de contadores compatibles.

En fixture cuatro documentos a y uno b: consulta a cuatro; UI podría cero por tiempo, index pattern, timezone, permisos. Resolver con consulta server-side, usuario nominal. Compartir dashboard no puede revelar otros tenants en sugerencias/aggregations. Usuario lectura no cambia reglas.

No mostrar PII ni cuerpos. ID opaco permite expediente protegido. Testear fuente faltante y rol sin permiso, distinguir no hay datos, no autorizado, fallo consulta. Consulta agregada en referencia, no dashboard desplegado.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a medicion.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R797 — [Wazuh 4.14 Architecture](https://documentation.wazuh.com/4.14/getting-started/architecture.html). Arquitectura clásica y puertos.
- R823 — [OpenSearch Query DSL](https://docs.opensearch.org/latest/query-dsl/). Búsqueda y filtros.
- R829 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada con gestión de riesgos.
