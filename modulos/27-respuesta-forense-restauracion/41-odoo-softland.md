# 41. Caso Odoo y Softland: continuidad multiempresa

[Índice](README.md) · [Código relacionado](codigo/reconciliacion.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Estos sistemas administran transacciones críticas y datos laborales. Ante caída o corrupción, primera prioridad es continuidad y consistencia por empresa, no ejecutar detach/attach o restaurar sobre base original por urgencia. Coordinar dueño funcional, DBA, infra y dirección. Identificar versión, DB, filestore/adjuntos, roles, jobs, configuración y backups disponibles. No obtener datos trabajadores ni credenciales de los servidores, ni cambiar entorno real. Caso hipotético: falla servicio, backup de anoche verificado pero no restaurado. RPO potencial hasta última copia válida, no confirmado. Verificar .bak/manifest/version y lograr restore en destino aparte con controles autorizados (guía SQL Server). Odoo DB PostgreSQL y filestore requieren punto coherente.

Prueba de negocio: operaciones de prueba y balances/estados sintéticos (no salarios); IDs y conteos por compañía, suma de unidades, revisiones de estados, referencias a adjuntos. Un backup rápido pero base con permisos incorrectos no habilita producción. Confirmar que un usuario de empresa a no lee b, prueba integridad y health, reconciliar transacciones posteriores a punto recuperado. Owner valida qué operaciones legítimas faltan y cómo reingresan bajo control; no replicar indiscriminadamente acciones con efectos externos (correo, pagos). Restore a copia con emails/acciones de aula desactivadas.

Plan de continuidad: backups de DB nativos programados y separados, catálogo con fecha/hash/versión, restore frecuente y acta RPO/RTO, dependencias de infraestructura física y soporte legacy. No cambiar recovery model ni jobs sin DBA. Módulo no toca servidor Softland; propone manual y plantillas para hacer ensayo seguro futuro.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con reconciliacion.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R855 — [SQL Server backup and restore](https://learn.microsoft.com/sql/relational-databases/backup-restore/back-up-and-restore-of-sql-server-databases). Estrategia y prueba, adaptar a versión instalada.
- R850 — [PostgreSQL 17 Backup and Restore](https://www.postgresql.org/docs/17/backup.html). Métodos backup.
- R837 — [NIST SP 800-184 (2016)](https://csrc.nist.gov/pubs/sp/800/184/final). Planificación recuperación.
