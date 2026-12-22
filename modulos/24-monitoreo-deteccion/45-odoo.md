# Lección 45 — Caso Odoo y SQL Server: workers, DB, nómina y continuidad

[Índice](README.md) · [Anterior](44-deepquery.md) · [Siguiente](46-implementacion.md)

## Desarrollo técnico

Odoo multicompañía proxy/web workers/cron/Postgres/filestore/mail. Métricas ruta plantilla/error/latencia, locks/pool, cron duración, atrasos, WAL/lag, disco/inodes, backup y restore. Nómina no nombres/RUT/salarios/queries/adjuntos en logs; audit negocio de auth/cambios separado debug. Agregado por entorno/tarea no trabajador. 20 calls/1600ms media80; revisar waits/locks, CPU/IO, upstream, release y jobs, no EXPLAIN ANALYZE real por defecto; ejecuta consulta. pg_stat_statements rol mínimo y sin texto. Permiso denegado puede correcto, no debug SQL masivo. db.py no DB real.

Softland Windows MS SQL: contador servicio, backup/SQL Agent según versión y Event Log nominativo; no mensajes sensibles ni MDF. Servidor antiguo soporte/agente y plan actualización. RPO/RTO restaurar aula, no fecha archivo. Alert backup éxito sin restore reciente, cuota/retención y agente. Panel negocio vs infra, dueño DBA y RRHH custodia. No evalúa empresa real. Caso cron nómina inusual: revisar calendario y alcance antes de reiniciar. Separar detección de falla programada y cambio de privilegios no previsto.

## Práctica y evidencia

- [Laboratorio 13: db](laboratorios/13-db.md) · [Código](codigo/db.py)
- [Laboratorio 30: capacidad](laboratorios/30-capacidad.md) · [Código](codigo/capacidad.py)
- [Laboratorio 31: watchdog](laboratorios/31-watchdog.md) · [Código](codigo/watchdog.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R705, R706, R707, R708 en el [catálogo de fuentes](../../docs/referencias.md).
