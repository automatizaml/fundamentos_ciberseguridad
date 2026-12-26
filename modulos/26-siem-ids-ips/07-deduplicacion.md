# 07. Idempotencia, persistencia y conflictos

[Índice del módulo](README.md) · [Código relacionado](codigo/almacen.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de idempotencia, persistencia y conflictos. **Prerrequisito:** M24-M25 y las secciones anteriores.

TCP cerrado no garantiza escritura durable. Ante caída entre commit y ACK, agente reenvía. At-least-once con dedup es habitual; exactamente una vez extremo a extremo exige otros supuestos. ID estable, namespace entre sensores/reinicios.

SQLite del laboratorio usa PK(tenant,id); nuevo INSERTED, mismo hash DUPLICATE, hash diferente CONFLICT y registro de pareja de hashes. Consistencia local real, no cluster. Selección e inserción son seriales; escritores simultáneos requieren manejo de transacciones, reintento y prueba de concurrencia. No publicar como servicio multiwriter listo.

Indexer puede usar _id determinista y create, pero 409 sólo señala conflicto de ID, no igualdad del contenido. Comparar hash y versión por camino autorizado. Index puede sobrescribir; conservar huella de original/nuevo y motivo.

Consulta usa parámetros tenant,start,end, no interpolación. Backend real obtiene tenant de identidad validada, DB aplica privilegios. SQLite no tiene RLS; la práctica no demuestra aislamiento de motor productivo. M18 trató Postgres. Ejercicio: replay mismo evento y luego payload conflictivo; contar filas y conflictos separadamente.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a almacen.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R824 — [OpenSearch Bulk API](https://docs.opensearch.org/latest/api-reference/document-apis/bulk/). Estados por elemento.
- R825 — [OpenSearch create index](https://docs.opensearch.org/latest/api-reference/index-apis/create-index/). Settings y mappings.
