# 04. Contrato de eventos, identidad y procedencia

[Índice del módulo](README.md) · [Código relacionado](codigo/eventos.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de contrato de eventos, identidad y procedencia. **Prerrequisito:** M24-M25 y las secciones anteriores.

Un evento normalizado no es volcado bruto. Es representación contractual con esquema versionado y referencia a evidencia mínima. Identidad del sensor debe provenir de canal registrado y autenticado, no del JSON que llega. Si cliente escribe tenant=A y colector confía en payload, puede haber atribución falsa o fuga.

ID ideal estable ante reintento: event_id o sequence combinado con namespace sensor, tenant y época. Hash de payload compara bytes o representación canónica especificada, no prueba quién lo creó. Cambiar representación numérica puede cambiar digest sin cambiar hecho. Distinguir identidad de versión/contenido: misma identidad, distinto contenido es conflicto investigable, no overwrite silencioso.

En el programa cada envelope tiene channel/source y configuración externa vinculada a tenant, asset, sensor. Marca debe corresponder a binding. Perfil de aula conserva timestamp UTC, received separado y payload_hash; no cuerpo, RUT ni documento. No ECS/OCSF completos.

Sensor A evento 42 tenant a y sensor B evento 42 tenant b son independientes. A reenvía 42 mismo hash: duplicado; cambia allowed a denied: conflicto; canal a afirma b: rechazo. Implementación real necesita autenticación de origen y control de modificaciones del binding. Añadir epoch al profile si la fuente puede reiniciar IDs.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a eventos.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R798 — [Wazuh 4.14 server](https://documentation.wazuh.com/4.14/getting-started/components/wazuh-server.html). Componentes del manager.
- R803 — [Wazuh 4.14 JSON decoder](https://documentation.wazuh.com/4.14/user-manual/ruleset/decoders/json-decoder.html). Decodificación JSON.
- R813 — [Suricata 8.0.7 EVE format](https://docs.suricata.io/en/suricata-8.0.7/output/eve/eve-json-format.html). Tipos, flow_id.
