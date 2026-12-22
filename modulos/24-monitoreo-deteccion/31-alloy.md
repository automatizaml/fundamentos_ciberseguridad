# Lección 31 — Grafana Alloy: discovery, procesamiento, posiciones y entrega

[Índice](README.md) · [Anterior](30-logql.md) · [Siguiente](32-trazas.md)

## Desarrollo técnico

Alloy recoge señales mediante componentes. loki.source.file sigue targets propios/posiciones; loki.process parse y transforma, loki.write entrega. Permiso lectura no /var completo, llaves ni sockets. Config versionada, secrets aprobados, sintaxis según edición. Label extraído no siempre indexado; sólo dimensiones bajo presupuesto. Pipeline JSON→source.file posiciones→process parse/minimización→write auth/TLS/retry. spool.py SQLite ACK local diferente a buffer/WAL real. Examina pérdida destino/restart/rotate; versiones cambian. Config referencia archivo fixture y loopback, no servicio externo. Evita dos recolectores mismo archivo sin dedup. Cursor persistente protegido: pérdida relee o salta según config. Minimizar antes de emisión más fiable que borrar después. Collector métricas ingestión/error/salud, heartbeat independiente. No adoptar Promtail sin revisar ciclo de vida y guía migración; Alloy referencia. No instalar automáticamente. Verificar memoria y backlog, probar pipeline canario.

## Práctica y evidencia

- [Laboratorio 07: spool](laboratorios/07-spool.md) · [Código](codigo/spool.py)
- [Laboratorio 04: rotacion](laboratorios/04-rotacion.md) · [Código](codigo/rotacion.py)
- [Laboratorio 08: dedup](laboratorios/08-dedup.md) · [Código](codigo/dedup.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R738, R739, R740, R741 en el [catálogo de fuentes](../../docs/referencias.md).
