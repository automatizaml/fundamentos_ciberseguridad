# Lección 09 — Agentes, colas durables, confirmaciones y reintentos

[Índice](README.md) · [Anterior](08-archivos.md) · [Siguiente](10-deduplicacion.md)

## Desarrollo técnico

At-most-once puede perder al no reintentar. At-least-once reintenta tras respuesta incierta, duplica. Exactly-once requiere coordinación y límites definidos, no TCP/cola. ACK antes de commit, fallo posterior pierde; commit y ACK perdido duplica. spool.py outbox SQLite temporal único productor/consumidor: put PK, límite, mismo ID payload distinto conflicto. Cierra/reabre DB, pendientes sobreviven. ack elimina tras confirmación imaginada; no red. En real transacción+locking entre productores para límite e idempotencia; no prueba concurrencia, fsync pérdida energía ni réplica.

200eps × 450 bytes × 3600 =324MB brutos en hora offline más overhead. Si salida 250 eps y producción 200, drena 50; 720.000 acumulados requieren 4h. Backoff exponencial con jitter evita tormentas. Mide queue depth, oldest age, dropped, rechazos, throughput; alerta antes de agotar disco. DLQ no repositorio sin controles. Cambio de colector conserva identidad y offsets; no iniciar dos veces. Prueba full: no confundir estado de cola FULL y ACK. Política explícita si indisponibilidad dura más que capacidad.

## Práctica y evidencia

- [Laboratorio 07: spool](laboratorios/07-spool.md) · [Código](codigo/spool.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R692, R744, R741 en el [catálogo de fuentes](../../docs/referencias.md).
