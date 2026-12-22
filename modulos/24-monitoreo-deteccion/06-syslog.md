# Lección 06 — Syslog RFC5424, PRI, framing y transporte autenticado

[Índice](README.md) · [Anterior](05-journald.md) · [Siguiente](07-privacidad.md)

## Desarrollo técnico

Facility y severity empaquetadas en PRI = facility × 8 + severity. PRI 34, facility 4, severity 2. Severidad 0 emergente y 7 debug, orden inverso a muchos lenguajes. RFC5424 v1 define cabecera, fecha, hostname, app-name, procid, msgid, structured data y mensaje. SD tiene escapes especiales y NILVALUE "-" cuando sin valor. No confundir legado RFC3164.

~~~text
<34>1 2026-12-22T10:00:00Z aula-host auth 42 ID47 - login denied
~~~
syslog.py acepta un subconjunto UTC, versión 1, SD ausente; no receptor ni escapes SD. Rechaza PRI fuera 0..191 y saltos línea. Colector real limita longitud, framing, encoding, trazas multilínea y tolera corruptos según política. UDP sin confirmación puede perder/reordenar. TCP protege orden stream, no delimita eventos: framing por longitud u otro método exige acuerdo. TLS añade confidencialidad e integridad en tránsito y validación certificados autentica par según política. No prueba que proceso diga verdad o se persista evento; ACK transporte no es durable. RFC9662 actualiza suites syslog seguro; verificar versión y política. Separar certificado, identidad declarada, autoridad de fuente y storage. Listener privado, no abrir puertos indiscriminadamente.

## Práctica y evidencia

- [Laboratorio 05: syslog](laboratorios/05-syslog.md) · [Código](codigo/syslog.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R701, R702, R692 en el [catálogo de fuentes](../../docs/referencias.md).
