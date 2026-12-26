# 35. Suricata → Wazuh → indexer: dos motores

[Índice del módulo](README.md) · [Código relacionado](codigo/integrador.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de suricata → wazuh → indexer: dos motores. **Prerrequisito:** M24-M25 y las secciones anteriores.

IDS alerta EVE por firma. Wazuh recibe JSON, decoder y regla crean alerta manager. SID Suricata y rule.id Wazuh namespaces distintos. Conservar versiones/niveles; severity1 Suricata no equivale level1 Wazuh. Agente recolector puede ser gateway, no host de IP evento.

4.14 localfile JSON EVE, 100262 decoded_as json, event_type alert + alert.signature_id 1000260. Esperado EVE marcador, Wazuh candidato si campos correctos e indexer consulta. Flow/stats contexto, no alerta sin regla. Envío toda EVE aumenta costo. No mezclar integración current con legacy, comprobar phase.

Integrador Python simula ocho envelopes+uno inválido: cinco nuevos, un duplicado, un conflicto, dos rechazos; tres alertas candidatas, dos grupos, cuatro filas a, control PCAP negativo. EVE fixture independiente, no generado por motor. Sensor BLIND por heartbeat viejo. Contrato reproducible, no producto.

Staging: PCAP propio → EVE offline → logtest una línea → agente VM recibe copia aprobada → índice alertas versión → usuario autorizado y negativo → caso. Cada etapa criterio/evidencia. Nunca reenviar EVE real o automatizar respuesta.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a integrador.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R797 — [Wazuh 4.14 Architecture](https://documentation.wazuh.com/4.14/getting-started/architecture.html). Arquitectura clásica y puertos.
- R802 — [Wazuh 4.14 localfile](https://documentation.wazuh.com/4.14/user-manual/reference/ossec-conf/localfile.html). Configuración de recolección.
- R813 — [Suricata 8.0.7 EVE format](https://docs.suricata.io/en/suricata-8.0.7/output/eve/eve-json-format.html). Tipos, flow_id.
- R814 — [Suricata 8.0.7 EVE output](https://docs.suricata.io/en/suricata-8.0.7/output/eve/eve-json-output.html). Configuración y community ID.
