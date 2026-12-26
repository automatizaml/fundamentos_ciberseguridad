# 28. Backup SQLite real y WAL: evitar copia viva ingenua

[Índice](README.md) · [Código relacionado](codigo/backup_sqlite.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

SQLite permite base de datos embebida con archivo principal. WAL escribe cambios a archivo write-ahead log; checkpoint integra páginas. Copiar sólo .sqlite mientras conexión WAL activa puede producir estado incompleto. Copiar main+wal+shm sin protocolo adecuado no garantiza coherencia, ni reemplaza backup API. La API online backup copia snapshot consistente entre conexiones según semántica del motor; destino independiente, no sobreescribir fuente. La práctica crea base ficticia en memoria, tres filas de dos tenants, commit, backup, integrity_check y compare ordenado. Prueba negativa expected vacío: integrity puede ser ok pero contenido no coincide.

Ejercicio adicional restore_disk: archivos propios nuevos dentro de temporal, PRAGMA journal_mode=WAL, dos filas commit, backup, tercero en origen después de copia. Origen3, destino2, integrity ok. Hash destino medido al cerrar. Demuestra punto anterior, no pérdida accidental. Nunca copiar archivos SQLite reales ni abrir DB privada en laboratorio. No usar API backup con una conexión que tenga transacción abierta de escritura; el ejemplo commit antes. El filesystem propio temporal permite prueba real de bytes y restauración a otro archivo; fsync/parámetros producción requieren evaluación.

SQLite integrity_check no verifica todas dimensiones del negocio ni foreign key violations (usar comprobaciones específicas si aplican); compare filas/valores y autorización en capa de app. El modelo no RLS ni multiwriter; restauración nativa PostgreSQL/SQLServer sigue en guía separada pendiente. Prueba origen modificado y destino estable.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con backup_sqlite.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R847 — [SQLite Online Backup API](https://sqlite.org/backup.html). Copia consistente.
- R848 — [SQLite WAL](https://sqlite.org/wal.html). Write-ahead log y checkpoint.
- R849 — [SQLite integrity_check](https://sqlite.org/pragma.html#pragma_integrity_check). Comprobación interna y límites.
