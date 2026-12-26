# 28. PCAP: representación binaria y reproducibilidad

[Índice del módulo](README.md) · [Código relacionado](codigo/pcap_aula.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de pcap: representación binaria y reproducibilidad. **Prerrequisito:** M24-M25 y las secciones anteriores.

PCAP global header magic/versión/snaplen/linktype, registros segundos/microsegundos/incl_len/orig_len. Log alertas no todos los paquetes; PCAP puede contener secretos. Generar sólo dos datagramas propios. Byte order por magic, IP/UDP network order. Parser valida límites.

Ethernet14 bytes MAC locales sintéticas, EtherType 0x0800. IPv4 versión/IHL0x45, total length IP+UDP+payload, TTL64, protocolo17, checksum complemento a uno de palabras16b. UDP origen/destino, longitud cabecera+payload, checksum. Puerto42626 marcador, sin socket. Parser exige captured==original, no truncado. UDP checksum0 permitido IPv4. Payload LAB26-CANARY y LAB26-CONTROL. Hex de fixture reproduce fichero.

Replay offline compara entrada idéntica con revisión regla/config. Guardar SHA256 PCAP/reglas/config, versión, EVE y hits. PCAP sin motor no prueba firma. Pruebas truncado/checksum inválido/escritura exclusiva/roundtrip; no todos estándares.

Varía sólo payload control en copia memoria; digest cambia, pero no mandar red. Disector opcional sin resolución nombres y sólo archivo propio, no instalado aquí.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a pcap_aula.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R811 — [Suricata 8.0.7 CLI](https://docs.suricata.io/en/suricata-8.0.7/command-line-options.html). Configuración, offline y -S.
- R815 — [Suricata 8.0.7 EVE index](https://docs.suricata.io/en/suricata-8.0.7/appendix/eve-index.html). Campos de EVE.

- R833 — [RFC 5737](https://www.rfc-editor.org/info/rfc5737/), redes de documentación.
