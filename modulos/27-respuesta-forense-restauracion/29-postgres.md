# 29. PostgreSQL: lógico, físico, WAL y PITR

[Índice](README.md) · [Código relacionado](codigo/cadena_backup.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

PostgreSQL permite pg_dump lógico por DB, pg_dumpall para objetos globales (roles/tablespaces según alcance) y backup físico a nivel cluster con WAL. pg_dump snapshot lógico consistente de base de datos, no contiene todo estado global ni todos servicios. Custom format permite inspeccionar lista y restaurar selectivamente, pero dependencias, extensions, roles/owner y versiones deben controlarse. Restaurar dump no confiable puede ejecutar SQL de origen; no abrir ni restaurar material desconocido. Usar artefacto propio y rol mínimo en destino de aula, nunca sobre origen. No poner passwords en shell/URL/Git.

PITR parte de base backup consistente y cadena WAL continua hasta objetivo de tiempo/LSN según versión. Si falta segmento, no se puede saltar bytes arbitrariamente ni inventar cambio; revisar archivo/retención. Target anterior al punto base no recuperable con esa base. Una snapshot sin WAL necesario no acredita PITR. pg_verifybackup valida contra manifest aspectos del backup, no prueba restore/SQL funcional. Timeline de PostgreSQL (historia WAL branching) no es cronología forense. Archivar WAL en dominio separado, medir lag y storage, mantener catálogos, claves/roles controlados, probar restore en cluster aislado.

Firmatraza y Deepquery probablemente usan PostgreSQL multitenant: restaurar sólo tenant selectivo desde copia global requiere controles extra, no consultar otros clientes, validar RLS, IDs y storage. Odoo DB y filestore deben ser del mismo punto lógico adecuado. En guía nativa 17, ejemplos de pg_dump/pg_restore únicamente para sandbox ficticio autorizado; no se ejecutó motor PostgreSQL, ni pg_verifybackup, ni PITR.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con cadena_backup.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R850 — [PostgreSQL 17 Backup and Restore](https://www.postgresql.org/docs/17/backup.html). Métodos backup.
- R851 — [PostgreSQL 17 pg_dump](https://www.postgresql.org/docs/17/app-pgdump.html). Dump lógico.
- R852 — [PostgreSQL 17 pg_restore](https://www.postgresql.org/docs/17/app-pgrestore.html). Restauración lógica.
- R853 — [PostgreSQL 17 PITR](https://www.postgresql.org/docs/17/continuous-archiving.html). Base backup y archivos WAL.
- R854 — [PostgreSQL 17 pg_verifybackup](https://www.postgresql.org/docs/17/app-pgverifybackup.html). Verificación base backup y manifiesto.
