# 22. Evidencia de aplicaciones y bases de datos

[Índice](README.md) · [Código relacionado](codigo/tenant_restore.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Una base contiene hechos de negocio y estados, no necesariamente historial detallado. Un registro signed actual no prueba cómo se llegó allí ni identidad del firmante; bitácora append-only, transacción, documento/evidencia y validación jurídica aportan otros elementos. No consultar datos de nómina, documentos, RUT o prompts para probar seguridad. Usar referencias sintéticas, role de lectura acotado y export mínimo. En PostgreSQL, log_statements puede incluir valores sensibles; en SQL Server, auditoría debe configurarse con alcance y versión. No activar logging global en producción por incidente sin evaluar impacto y privacidad.

En recuperación, DB puede apuntar a objetos externos (documentos, adjuntos, blob storage) y esos objetos a filas. Validar integridad referencial entre sistemas por tenant y ID, no sólo FK DB. El programa tenant_restore compara conjuntos de referencias (tenant,id), muestra missing/extra/duplicados. Ejemplo DB a/d1 y b/d1; storage b/d1 solamente: missing a/d1; no reemplazarlo por b. Conteo agregado igual podría ocultar fuga/basura de tenant. Validar también digest de documento conocido por referencias de evidencia, versión/metadatos, permisos y no acceso de a a b. El código no consulta storage ni implementa RLS.

FirmaTraza: comparar estado de firma, identidad de operación y referencias de evidencia, no reemitir OTP ni enviar notificaciones tras restore. Odoo: validar saldos/estados de operaciones sintéticas, adjuntos y multiempresa. Deepquery: vector store debe respetar scope del corpus restaurado; reconstruir índice derivado desde fuentes autorizadas y comprobar ACL. No restituir datos borrados/hold sin revisión.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con tenant_restore.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R836 — [NIST SP 800-86 (2006)](https://csrc.nist.gov/pubs/sp/800/86/final). Forense y respuesta; guía histórica conceptual, no recetas actuales.
- R850 — [PostgreSQL 17 Backup and Restore](https://www.postgresql.org/docs/17/backup.html). Métodos backup.
- R855 — [SQL Server backup and restore](https://learn.microsoft.com/sql/relational-databases/backup-restore/back-up-and-restore-of-sql-server-databases). Estrategia y prueba, adaptar a versión instalada.
