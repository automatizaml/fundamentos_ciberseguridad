# 32. 5-tupla, sentidos, NAT y correlación entre sensores

[Índice del módulo](README.md) · [Código relacionado](codigo/flujo.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de 5-tupla, sentidos, nat y correlación entre sensores. **Prerrequisito:** M24-M25 y las secciones anteriores.

IP origen sola no clave. 5-tupla IP origen/destino, puertos, protocolo. Para unir sentidos ordenar endpoints y mantener familia/protocolo. Código ipaddress, rechaza familia mixta y puerto inválido. Dos TCP misma tupla pueden ser sesiones diferentes en tiempos distintos; añadir ventana/epoch. ICMP otro tratamiento.

UDP no handshake TCP, estado inferido por temporizadores. TCP stream parcial si se pierden paquetes. Community ID hash interoperable con seed compatibles y tupla; modelo no algoritmo real. No convertir identificador grande a float.

Cliente 192.0.2.1:40000 a 192.0.2.2:443/TCP y respuesta invertida misma clave modelo. UDP distinta. Tras NAT cambia origen/puerto y requiere binding temporal autorizado; proxy abre conexión nueva, request_id y auditoría vinculan. IP reasignada no continuidad.

Join host/red usa inventario temporal IP/asset/sensor/tenant. El código exige tenant,binding,ventana, produce candidato, no causalidad. Ejercicio cambiar un puerto o protocolo y compararlo; explicar qué pierde tupla canónica.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a flujo.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R813 — [Suricata 8.0.7 EVE format](https://docs.suricata.io/en/suricata-8.0.7/output/eve/eve-json-format.html). Tipos, flow_id.
- R815 — [Suricata 8.0.7 EVE index](https://docs.suricata.io/en/suricata-8.0.7/appendix/eve-index.html). Campos de EVE.

- R828 — [Community ID specification](https://github.com/corelight/community-id-spec), no implementada.
