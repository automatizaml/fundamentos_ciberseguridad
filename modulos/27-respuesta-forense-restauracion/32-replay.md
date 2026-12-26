# 32. Replay transaccional y recuperación a punto lógico

[Índice](README.md) · [Código relacionado](codigo/replay.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

WAL transaccional nativo conserva mecanismos de redo específicos de motor; replay lógico de eventos de negocio es otro diseño. El programa no imita WAL PostgreSQL ni SQL Server log. Simula secuencia por tenant y checkpoint durable en SQLite. Cada evento tiene seq estrictamente consecutivo, tenant, id y value. Aplica hasta target dentro de transacción y confirma checkpoint; si falta evento, secuencia salta o tenant incompatible, ValueError y rollback de toda transacción. Requiere batch ordenado y alcance, no acepta replay arbitrario de eventos ya aplicados. Resume desde checkpoint+1.

Ejemplo target2: seq1 d1 pending, seq2 d1 signed; no aplica 3 d2 pending, checkpoint2. Si sólo recibe seq1 para target2, transacción rollback, state queda vacío. Si reanuda seq3 y target3, agrega d2. Si target menor que checkpoint, no rollback; crear otro destino desde base y replay autorizado. No inventar eventos ni modificar estado original. La aplicación real exige idempotencia, constraints, semántica de eventos y versiones, separación efectos secundarios (correo/firmas), outbox, dedup, y prueba de recuperación con ventanas. Reejecutar un evento de firma no debe firmar de nuevo, registrar evidencia sólo según lógica autoritativa.

Backup puede recuperar datos previos a incidente con pérdidas acordadas; reconciliar eventos posteriores desde fuentes confiables, no aceptar automáticamente todos cambios (pueden contener causa). Revisar integridad por tenant y status, registrar operaciones omitidas/reconciliadas con owner. El modelo no envía correo ni firma.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con replay.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R847 — [SQLite Online Backup API](https://sqlite.org/backup.html). Copia consistente.
- R853 — [PostgreSQL 17 PITR](https://www.postgresql.org/docs/17/continuous-archiving.html). Base backup y archivos WAL.
