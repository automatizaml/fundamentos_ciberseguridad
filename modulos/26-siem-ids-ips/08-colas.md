# 08. Capacidad, fallos en cascada y recuperación

[Índice del módulo](README.md) · [Código relacionado](codigo/cola.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de capacidad, fallos en cascada y recuperación. **Prerrequisito:** M24-M25 y las secciones anteriores.

Tasa llegada λ y servicio μ: si λ>μ indefinidamente, buffer se llena. Aumentar buffer compra tiempo, no capacidad. Modelo discreto admite n hasta capacidad libre, cuenta pérdida y drena. Orden importa; no estima comportamiento exacto Filebeat/Linux.

Buffer 5, llegadas [9,0,0], servicio 2: primer paso acepta5, pierde4, procesa2, pendientes3; luego1; luego0. Reconciliación 9=5 procesados+4 perdidos. Si 100 EPS y servicio70, backlog 30/s; buffer vacío 18.000 llena en ≈600 s tasa constante. Los picos alteran memoria.

Recuperación exige μ>λ. Backlog18.000, μ130 y λ100: 600s idealizados. Retry agresivo puede impedir recuperación. Limitar concurrencia, backoff y observar lag. Priorizar decisiones administrativas de seguridad y no descartar silenciosamente otras clases; contadores por causa.

Prueba: modelar dos minutos de interrupción, calcular pérdida y recuperación. Diseñar alerta independiente del pipeline saturado. Diferenciar demora de pérdida: una cola creciente aún contiene evidencia, una pérdida irreversible requiere registrar hueco.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a cola.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R798 — [Wazuh 4.14 server](https://documentation.wazuh.com/4.14/getting-started/components/wazuh-server.html). Componentes del manager.
- R824 — [OpenSearch Bulk API](https://docs.opensearch.org/latest/api-reference/document-apis/bulk/). Estados por elemento.
