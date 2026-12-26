# 29. Firmas: header, content, buffers, SID/rev

[Índice del módulo](README.md) · [Código relacionado](codigo/firma.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de firmas: header, content, buffers, sid/rev. **Prerrequisito:** M24-M25 y las secciones anteriores.

Firma Suricata: acción, protocolo, IP/puerto y sentido, opciones. content depende buffer activo (raw, stream, URI, header); flow y keywords estado/dirección, no autorización negocio.

~~~text
alert udp 192.0.2.10 41000 -> 192.0.2.20 42626 (msg:"LAB26 synthetic marker"; content:"LAB26-CANARY"; sid:1000260; rev:1;)
~~~

Header restringe a datagrama aula. msg legible; content marcador inocuo, SID local, rev versión. Ver colisión; -S carga reglas exclusivamente según manual 8.0.7; -s agrega. HOME_NET/EXTERNAL_NET debe representar topología autorizada, aquí IPs fijas.

Firmas requieren positivo, negativo, variaciones de formato/segmentación. No copiar rulesets sin licencia ni activar conjuntos enormes sin selección y medición. Evitar match demasiado genérico y regex caras. Python firma.match sólo busca bytes, no header/offsets/stream, comparar únicamente fixture de dos datagramas.

Si motor offline no produce señal candidata SID1000260, comprobar carga, parser, dirección/puerto, checksum y EVE. No modificar producción para forzar alerta. Registrar fallo staging.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a firma.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R810 — [Suricata 8.0.7 rules format](https://docs.suricata.io/en/suricata-8.0.7/rules/intro.html). Sintaxis firma.
- R811 — [Suricata 8.0.7 CLI](https://docs.suricata.io/en/suricata-8.0.7/command-line-options.html). Configuración, offline y -S.
- R812 — [Suricata 8.0.7 thresholds](https://docs.suricata.io/en/suricata-8.0.7/rules/thresholding.html). Rate limit de alertas y acción IPS.
