# 31. EVE JSON: event_type, flow_id y contexto

[Índice del módulo](README.md) · [Código relacionado](codigo/eve.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de eve json: event_type, flow_id y contexto. **Prerrequisito:** M24-M25 y las secciones anteriores.

EVE estructura eventos con metadata común. event_type alert, flow, dns, tls, http, stats y más. Stats no necesariamente tupla; flow no identidad cliente. alert.action allowed habla de tráfico/motor, no autorización aplicación.

flow_id relaciona eventos dentro de sensor y proceso/captura. Puede superar 2^53; JS/parsadores pueden perder precisión. Python conserva 9007199254740993 y proyecta string con (sensor,epoch,flow_id). No universal entre sensores/reinicios. Community ID correlaciona tuplas bajo algoritmo/seed compatibles; NAT/proxy/tiempo cambian tuplas. Clave canónica Python no es Community ID.

JSONL contiene alert y flow con mismo ID y stats aparte. Proyección valida timestamp, IP, ID y acción y excluye payload. Consulta event_type antes de alert.signature_id. jq puede perder enteros según build/operación; usar parser exacto y string normalizado para identidad.

En 4.14 localfile JSON recoge EVE; regla 100262 reacciona SID marcador. Algunas integraciones por versión requieren habilitar reglas/decoders; confirmar fase/flujo real. No asumir alerta por copiar config.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a eve.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R813 — [Suricata 8.0.7 EVE format](https://docs.suricata.io/en/suricata-8.0.7/output/eve/eve-json-format.html). Tipos, flow_id.
- R814 — [Suricata 8.0.7 EVE output](https://docs.suricata.io/en/suricata-8.0.7/output/eve/eve-json-output.html). Configuración y community ID.
- R815 — [Suricata 8.0.7 EVE index](https://docs.suricata.io/en/suricata-8.0.7/appendix/eve-index.html). Campos de EVE.
