# 27. Backup: full, incremental, diferencial y consistencia

[Índice](README.md) · [Código relacionado](codigo/cadena_backup.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Full captura un estado base, diferencial cambios desde full, incremental cambios desde punto anterior según tecnología. Estos términos no tienen semántica idéntica entre motores: DB usa backups lógicos o físicos y transaction logs/WAL, archivos pueden usar deduplicación por bloques. Copia consistente a nivel archivo no necesariamente a nivel aplicación. Una DB activa puede tener páginas fuera de sincronía si se copian ficheros indiscriminadamente. Usar mecanismo nativo soportado, confirmar consistencia y versión. No copiar MDF en uso ni pgdata vivo como plan genérico. Snapshot VM puede ser crash-consistent, requiere evaluación DB/storage y recuperación coordinada. Replica no backup: borrado o corrupción lógica puede propagarse.

Cadena de recuperación: base identificada por seq version, incrementos consecutivos verificados, objetivo válido. Código select(base10, seg 11–15 verif, target13) devuelve segmento a; salto12 rompe cadena, no adivinar evento perdido. Seleccionar segmento no demuestra capacidad de replay al target dentro de segmento, que requiere motor nativo o contrato por evento. Verificar integridad, acceso, versión, permisos y catálogo; conservar información de credenciales de recuperación de forma separada, no repo.

Estrategia 3-2-1 como heurística: múltiples copias, medios/dominios diferentes, una separada; considerar inmutabilidad/retención y credenciales independientes, pruebas de restore. No número mágico ni promesa contra atacante. Backups cifrados con claves recuperables por autoridad separada; testar restore y no perder llave. Preservar evidencia/hold según política antes de vencimiento.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con cadena_backup.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R837 — [NIST SP 800-184 (2016)](https://csrc.nist.gov/pubs/sp/800/184/final). Planificación recuperación.
- R850 — [PostgreSQL 17 Backup and Restore](https://www.postgresql.org/docs/17/backup.html). Métodos backup.
- R855 — [SQL Server backup and restore](https://learn.microsoft.com/sql/relational-databases/backup-restore/back-up-and-restore-of-sql-server-databases). Estrategia y prueba, adaptar a versión instalada.
