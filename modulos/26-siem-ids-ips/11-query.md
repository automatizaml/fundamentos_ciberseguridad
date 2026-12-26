# 11. Query DSL: filtros, agregaciones y resultados incompletos

[Índice del módulo](README.md) · [Código relacionado](codigo/almacen.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de query dsl: filtros, agregaciones y resultados incompletos. **Prerrequisito:** M24-M25 y las secciones anteriores.

Consulta de investigación tiene tenant autorizado, rango temporal, tipo y entidad. bool.filter condiciones sin scoring; term exige valor exacto y mapping; match analiza texto. range gte/lt evita doble conteo de días contiguos. Evitar queries costosas sin límites.

terms devuelve principales valores, no necesariamente todos; size20 no prueba que existan sólo 20 activos. Agregaciones distributed pueden aproximar, revisar sum_other_doc_count y doc_count_error_upper_bound cuando aplican. date_histogram fixed_interval unidades físicas fijas; elegir time_zone para presentar Chile. min_doc_count=0 no prueba salud. Paginación grande exige sort estable y mecanismo por versión, no size sin límite.

query-denied.json busca denegaciones por activo y serie de cinco min en tenant a. size=0 sólo agregaciones. Comparar con conteo SQL; caso tenant b negativo. query-health.json max(received) por sensor; sensores ausentes requieren inventario externo. Bucket ausente no implica sano.

Filtro UI no reemplaza DLS/API de acceso. Probar usuario no admin, negativo acceso b y agregación. No publicar raw logs. Guía indexer explica ejecución de consultas en sandbox con índice de aula, no real.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a almacen.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R819 — [OpenSearch mappings](https://docs.opensearch.org/latest/mappings/). Tipos y mapping.
- R823 — [OpenSearch Query DSL](https://docs.opensearch.org/latest/query-dsl/). Búsqueda y filtros.
- R824 — [OpenSearch Bulk API](https://docs.opensearch.org/latest/api-reference/document-apis/bulk/). Estados por elemento.
