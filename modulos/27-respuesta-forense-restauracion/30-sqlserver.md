# 30. SQL Server y Softland: estrategia de respaldo y retest

[Índice](README.md) · [Código relacionado](codigo/reconciliacion.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

SQL Server tiene backups full, differential y log según recovery model. Un full no cambia automáticamente recovery model ni proporciona por sí solo todos puntos en el tiempo. Differential depende de base diferencial; log backups dependen de continuidad de cadena y modelo adecuado; full, differential/log y logs finales se coordinan por DBA con versión y contexto. Detach/attach o copiar MDF no constituye estrategia robusta. Para un servidor legacy, no cambiar recovery model ni detener DB por rutina; inventario de edición/versión, soporte, tamaño, permisos, aplicaciones dependientes y ventana autorizada. Softland puede tener varias DB/empresa y configuración/archivos fuera del motor.

RESTORE VERIFYONLY comprueba que media pueda leerse/estructura y checksum si presente, no restaura ni inspecciona toda estructura de datos. WITH CHECKSUM al backup según versión/política detecta ciertos errores; no sustituye DBCC CHECKDB en base restaurada ni pruebas de negocio. RESTORE HEADERONLY/FILELISTONLY ayudan a identificar sets y logical filenames; nunca copiar ruta física original a destino productivo. Restaurar con nombre y rutas nuevas en instancia de aula compatible, no WITH REPLACE ni modificar original. Guía usa SQL Server docs versionadas/actuales con advertencia de revisar edición/versión instalada, sin acceder a servidor Softland.

Validación: comprobar integrity DB, permisos, acceso multiempresa, integridad contable/operativa con usuarios autorizados, conteos, totales sintéticos, fechas y último punto recuperado. No revelar nómina/contabilidad real. Ejercicio reconciliacion compara conteo y suma integer units por tenant; mismo total entre dos empresas no prueba consistencia de cada una. Esta práctica SQLite/Python no restaura .bak de SQL Server.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con reconciliacion.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R855 — [SQL Server backup and restore](https://learn.microsoft.com/sql/relational-databases/backup-restore/back-up-and-restore-of-sql-server-databases). Estrategia y prueba, adaptar a versión instalada.
- R856 — [SQL Server RESTORE VERIFYONLY](https://learn.microsoft.com/es-es/sql/t-sql/statements/restore-statements-verifyonly-transact-sql?view=sql-server-ver17). Verificación no equivale a restore.
- R857 — [SQL Server backup checksums](https://learn.microsoft.com/sql/relational-databases/backup-restore/possible-media-errors-during-backup-and-restore-sql-server). Checksums y errores de medios.
