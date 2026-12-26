# 06. Tiempo de evento, recepción y ventanas

[Índice del módulo](README.md) · [Código relacionado](codigo/tiempo.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de tiempo de evento, recepción y ventanas. **Prerrequisito:** M24-M25 y las secciones anteriores.

Tres relojes: evento, recepción, indexación. Una regla de tres eventos en 60 s puede producir falsos picos si se usa ingestión durante replay después de outage. Usar tiempo de evento sin límite de tardanza puede reabrir indefinidamente pasado. Declarar reloj y latencia de fuente.

Ventana tumbling: intervalos [t,t+Δ). Sliding: recalcula y puede superponer. Alertas 12:00:59 y 12:01:00 en buckets distintos de un minuto, distan un segundo. Watermark estima frontera de completitud; no garantiza ausencia de eventos. Perfil asigna bucket y clasifica llegada tardía en frontera exacta, rechaza fecha sin zona.

Ejemplo Δ=60 s, tardanza 30: evento 12:00:00, fin 12:01:00. Recepción 12:01:29 aún entra; 12:01:30 tarde en convenio de aula. Recepción 11:59:59 indica reloj/fecha futura. NTP reduce desviación pero no impone orden causal distribuido. Guardar horas independientes.

Caso cerrado que recibe evidencia nueva sigue reapertura y registra versión, no cambia silenciosamente alerta juzgada. Consulta histórica publica zona, ventana, dedup, fuente y regla de tardanza. Prueba límites y traduce 09:00-03:00 a 12:00Z.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a tiempo.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R798 — [Wazuh 4.14 server](https://documentation.wazuh.com/4.14/getting-started/components/wazuh-server.html). Componentes del manager.
- R813 — [Suricata 8.0.7 EVE format](https://docs.suricata.io/en/suricata-8.0.7/output/eve/eve-json-format.html). Tipos, flow_id.
- R824 — [OpenSearch Bulk API](https://docs.opensearch.org/latest/api-reference/document-apis/bulk/). Estados por elemento.
