# 12. Bulk API: respuestas parciales, retries y checkpoints

[Índice del módulo](README.md) · [Código relacionado](codigo/bulk.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de bulk api: respuestas parciales, retries y checkpoints. **Prerrequisito:** M24-M25 y las secciones anteriores.

Bulk agrupa acción+documento NDJSON. HTTP exitoso no implica cada elemento indexado; inspeccionar errors/status por item. Incompatibilidad de mapping permanente hasta corregir; 429/503 normalmente temporal según causa/presupuesto. 409 conflicto de ID, no éxito sin comprobar igualdad.

Programa: 201 ok,429 retry,400 reject. No HTTP. Cliente real reintenta sólo recuperables con backoff, jitter, máximo y dedup estable. Timeout deja resultado incierto; no prueba fallo total. Checkpoint tras evidencia durable; replay seguro. No lanzar bulk de históricos reales como test.

Lote500 con 1% rechazado promedio5; vigilar variabilidad. No contar 500 éxitos por status request. Métricas: intentos, únicos aceptados, rechazados, pendientes, divergencias, latencia. Dead-letter mínimo con ACL. Wazuh utiliza mecanismos propios; no reemplazarlos por este código.

Ejercicio: lote 201,201,409,429,400. Explica qué reintentar y qué requiere revisión. Demuestra checkpoint de secuencia y dedup en código. Resultado: dos éxitos, uno recuperable y dos rechazados según clasificación cerrada; 409 revisión de identidad.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a bulk.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R824 — [OpenSearch Bulk API](https://docs.opensearch.org/latest/api-reference/document-apis/bulk/). Estados por elemento.
- R825 — [OpenSearch create index](https://docs.opensearch.org/latest/api-reference/index-apis/create-index/). Settings y mappings.
