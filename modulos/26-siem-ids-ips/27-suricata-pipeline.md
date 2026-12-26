# 27. Suricata: capture, decode, stream, app-layer, detect

[Índice del módulo](README.md) · [Código relacionado](codigo/pcap_aula.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de suricata: capture, decode, stream, app-layer, detect. **Prerrequisito:** M24-M25 y las secciones anteriores.

Suricata recibe paquetes de captura o PCAP offline, decodifica Ethernet/IP/transporte, rastrea flows y cuando es posible reensambla streams y analiza protocolos de aplicación. Firmas evalúan buffers/estado por keywords; EVE escribe eventos seleccionados. Paquete no equivale a transacción; stream TCP puede separar contenido, reensamble depende de observación y límites.

Workers procesa pipeline por hilos; requiere distribución consistente del flujo, hash simétrico para alinear sentidos. RSS/colas/flows intensivos pueden crear hotspot. Se pueden perder paquetes antes de analizar por saturación, checksum, interfaz, límites. Ausencia de alerta no prueba ausencia de señal. Métricas captura, decoder, stream, app-layer, EVE específicas de versión.

PCAP offline: script crea global header little endian, Ethernet, IPv4 checksum, UDP longitud y checksum0 permitido en IPv4, payload marcador/control. IP 192.0.2.0/24 documentación; nunca se transmiten. Parser cerrado Ethernet IPv4 UDP sin fragmentación, comprueba longitudes y checksum IP (no UDP), no reensamble TCP/VLAN/IPv6/captura. Escritura archivo nuevo, sin sockets.

Motor 8.0.7 en aula: -S regla propia, config validada, logs nuevos, offline -r. Si falta, parser demuestra bytes, NO_EJECUTADO en motor. No usar PCAP real.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a pcap_aula.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R810 — [Suricata 8.0.7 rules format](https://docs.suricata.io/en/suricata-8.0.7/rules/intro.html). Sintaxis firma.
- R811 — [Suricata 8.0.7 CLI](https://docs.suricata.io/en/suricata-8.0.7/command-line-options.html). Configuración, offline y -S.
- R815 — [Suricata 8.0.7 EVE index](https://docs.suricata.io/en/suricata-8.0.7/appendix/eve-index.html). Campos de EVE.
- R816 — [Suricata 8.0.7 packet capture](https://docs.suricata.io/en/suricata-8.0.7/performance/packet-capture.html). Distribución de flujos.
