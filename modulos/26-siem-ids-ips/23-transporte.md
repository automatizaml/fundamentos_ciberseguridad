# 23. Del manager al indexer: transporte y checkpoints

[Índice del módulo](README.md) · [Código relacionado](codigo/bulk.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de del manager al indexer: transporte y checkpoints. **Prerrequisito:** M24-M25 y las secciones anteriores.

Wazuh 4.14 clásico produce alertas estructuradas y Filebeat transporta al indexer. Otros releases cambian. Verificar rutas y destinos por versión. Flujo tiene confirmaciones intermedias. Una regla puede disparar sin aparecer en dashboard por umbral almacenamiento, fallo TLS, mapping o consulta/rango.

Diagnóstico por canario único inocuo: productor escribió → agente leyó → manager decodificó → regla coincidió → alerta local emitida → transporte entregó → indexer aceptó → consulta devuelve → dashboard muestra. Registrar lag entre etapas, active no es prueba. Si falta antes del manager, fuente/enlace; después, transporte y destino; finalmente, permisos/consulta. No desactivar TLS ni usar cuenta admin como solución.

Alertas subconjunto de eventos, habilitar archives/all logs aumenta costo/exposición. Sólo alcance y necesidad aprobados, retención diferenciada y capacidad. Patrón experimental lab26-events-* distinto del nativo Wazuh; no modificar templates del sistema.

Snapshot del índice no basta: reglas/config/identidad agente/datos de seguridad por procedimiento. Restaurar en destino separado, comprobar compatibilidad y canario. Contrastar eventos perdidos desde último punto.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a bulk.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R797 — [Wazuh 4.14 Architecture](https://documentation.wazuh.com/4.14/getting-started/architecture.html). Arquitectura clásica y puertos.
- R798 — [Wazuh 4.14 server](https://documentation.wazuh.com/4.14/getting-started/components/wazuh-server.html). Componentes del manager.
- R824 — [OpenSearch Bulk API](https://docs.opensearch.org/latest/api-reference/document-apis/bulk/). Estados por elemento.
