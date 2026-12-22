# Lección 15 — PostgreSQL: logs, pg_stat_activity, pg_stat_statements, locks y WAL

[Índice](README.md) · [Anterior](14-nginx.md) · [Siguiente](16-windows.md)

## Desarrollo técnico

Estadísticas acumuladas sin volcar cada query. pg_stat_database transacciones/buffers/tuples; pg_stat_activity estado y puede exponer textos; pg_locks locks; pg_stat_statements requiere extensión/config versión, agrega queryid y contexto, reset/evict. Queryid no secreto ni global estable; texto puede revelar esquema/valores. No dar pg_read_all_stats indiscriminadamente. Exporter lectura mínima/agrupadas, separar salud de forense. db.py (calls,total_exec_ms,rows) a=(100,5000,200), b=(120,6600,230): delta20 calls,1600ms,30 rows en10s. 2calls/s y media80ms, no p95. Counter baja → reset. No consulta Postgres ni prueba sampling/MVCC. Estadísticas retraso, resets, scopes. Suma delta_ms/suma delta_calls, no media de medias.

Logging collector, duración, sampling y prefix según versión. log_min_duration_statement muy bajo satura y registra SQL sensible. Lento puede locks, pool, checkpoints, WAL archive, IO, autovacuum, red. Correlaciona métricas pool, edad transacciones, tamaño, lag, espacio y backups probados. Odoo colas/errores worker, sin nombres empleados ni nómina. Fingerprint controlado, no query cruda Prometheus. EXPLAIN ANALYZE ejecuta consulta: no por defecto en producción. Estudio sólo agregado de fixture.

## Práctica y evidencia

- [Laboratorio 13: db](laboratorios/13-db.md) · [Código](codigo/db.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R705, R706, R707 en el [catálogo de fuentes](../../docs/referencias.md).
