# 10. OpenSearch: índices, shards, segmentos y mapping

[Índice del módulo](README.md) · [Código relacionado](codigo/mapping.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de opensearch: índices, shards, segmentos y mapping. **Prerrequisito:** M24-M25 y las secciones anteriores.

Índice invertido indexa términos. text se analiza en tokens; keyword conserva exactos. No usar text para tenant/request_id. Agregaciones se benefician de doc values y tipos correctos. timestamp como string arbitrario mezcla zonas; date semántico. IP tiene soporte de rangos.

Shard primario divide índice, réplicas dan redundancia/lectura si hay nodos. Segmentos inmutables se combinan; refresh hace búsqueda casi en tiempo real, distinto de durabilidad translog/commit. No bajar refresh indiscriminadamente. Merges consumen I/O y espacio; muchos shards pequeños amplifican overhead.

Mapping de aula dynamic strict evita field explosion por claves arbitrarias. EVE flow_id puede superar precisión JS y signed long; string keyword decimal conserva entero. Python valida subconjunto, no analiza multifield/arrays ni API OpenSearch. No introducir nombre tenant como nombre de campo dinámico.

Ejemplo rule_id long; flow_id "9007199254740993" keyword; tenant keyword y timestamp date. Nuevo mapping incompatible necesita nuevo índice y migración, no cambiar vista. Ver template propio lab26-events-*, no sobrescribir templates Wazuh. Prueba valores tipo erróneo y rango de entero.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a mapping.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R819 — [OpenSearch mappings](https://docs.opensearch.org/latest/mappings/). Tipos y mapping.
- R820 — [OpenSearch ISM](https://docs.opensearch.org/latest/im-plugin/ism/index/). Lifecycle.
- R825 — [OpenSearch create index](https://docs.opensearch.org/latest/api-reference/index-apis/create-index/). Settings y mappings.
