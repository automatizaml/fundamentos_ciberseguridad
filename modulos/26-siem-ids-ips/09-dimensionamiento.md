# 09. EPS, almacenamiento, réplicas y recursos VPS

[Índice del módulo](README.md) · [Código relacionado](codigo/capacidad.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de eps, almacenamiento, réplicas y recursos vps. **Prerrequisito:** M24-M25 y las secciones anteriores.

EPS = eventos por segundo, no alertas. raw_GB = EPS × bytes_event × 86.400 × días / 10^9. Indexado = raw × factor_i × (1+réplicas). Aprovisionado = indexado/(1-reserva). Compresión y mappings modifican factor; medir, no ley. Añadir journal, logs del sistema, colas, snapshots separados y merges.

50 EPS, 1.000 B, 30 días =129,6 GB raw. Factor 1,2, primario+1 réplica =311,04 GB. Reserva20%:388,8 GB aprovisionados. Nodo solo no puede alojar réplica mismo shard en otro nodo; replicas=0 en aula permite green, no HA. 50 GB no admite workload; reducir fuentes/retención o aumentar capacidad con riesgo explícito.

Quickstart Wazuh 4.14 1–25 agentes recomienda 4 vCPU,8 GiB,50 GB para su perfil de 90 días de alertas indexadas. No es almacenar toda EVE. Sensor Suricata consume CPU según PPS, protocolos, reglas y datos, no sólo Mbps. En VPS app con RAM limitada, indexer compite con negocio.

Recomendar SIEM central separado; piloto staging 24–72h y medir heap, CPU, disco, EPS, lag p95, pérdida. Estimar crecimiento y aviso previo de espacio. Snapshot independiente no se cuenta como espacio libre. Escenario alternativo 10EPS×800B×14d; calcular con/sin réplica y 25% reserva.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a capacidad.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R799 — [Wazuh 4.14 Quickstart](https://documentation.wazuh.com/4.14/quickstart.html). Estimaciones por agentes y guía.
- R820 — [OpenSearch ISM](https://docs.opensearch.org/latest/im-plugin/ism/index/). Lifecycle.
- R825 — [OpenSearch create index](https://docs.opensearch.org/latest/api-reference/index-apis/create-index/). Settings y mappings.
