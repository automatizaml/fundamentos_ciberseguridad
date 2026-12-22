# Lección 05 — Linux journald: campos confiables, persistencia, rotación y consultas

[Índice](README.md) · [Anterior](04-tiempo.md) · [Siguiente](06-syslog.md)

## Desarrollo técnico

systemd-journald agrega mensajes de servicios, kernel y fuentes compatibles. Campos MESSAGE, PRIORITY, _SYSTEMD_UNIT, _PID, _UID, _BOOT_ID y tiempos internos. Campos con guion bajo son añadidos según la confianza atribuida a origen local; no prueban criptográficamente frente a compromiso host. Servicio puede escribir "root authenticated" en MESSAGE sin que sea autenticación. Persistencia depende de Storage y rutas; /run/log/journal volátil, /var/log/journal puede conservar reinicios. SystemMaxUse, RuntimeMaxUse, límites y rate limiting influyen en pérdida. Detectar rate limit, disco lleno, reinicio y fallos de envío. Cursor opaco y boot ID ayudan; cursor no es timestamp. Auditd, apps y proveedor complementan journal.

Consulta orientativa sólo unit aula: journalctl -u aula-api.service --since '2026-12-22 10:00:00 UTC' --until '2026-12-22 10:05:00 UTC' -o json --no-pager. No ejecutada; puede contener datos reales. --list-boots y --disk-usage ayudan a alcance. No vacuum ni rotate global, no cambios. rotacion.py usa archivos propios, no journal binario. Diagnóstico: unidad, boot, permisos, rango, namespace, nivel, tamaño, transporte y retención. No concluir "no ocurrió" por salida vacía. Auditar ruta de captura y actor que puede modificarla.

## Práctica y evidencia

- [Laboratorio 04: rotacion](laboratorios/04-rotacion.md) · [Código](codigo/rotacion.py)
- [Laboratorio 02: evento](laboratorios/02-evento.md) · [Código](codigo/evento.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R699, R700, R692 en el [catálogo de fuentes](../../docs/referencias.md).
