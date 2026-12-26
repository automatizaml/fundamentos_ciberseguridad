# 33. Restauración multicomponente y reconciliación funcional

[Índice](README.md) · [Código relacionado](codigo/tenant_restore.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Una app moderna depende de DB, archivos, vector store, secretos/config, versiones de código, caches y colas. Restaurar una sola pieza puede producir referencias corruptas y efectos de cliente. Consistencia temporal entre DB y objeto: snapshot independiente a distinto instante puede provocar DB con referencia a archivo aún ausente, o archivo huérfano. Manifest y estado por tenant/id permiten reconciliar expected/actual, no corregir automáticamente. Caché reconstruible, DB autoritativa; vector index derivado de corpus/ACL, no necesariamente fuente de verdad. Identificar si el backup de documentos coincide con versiones firmadas. No restaurar OTP/sesiones activas de forma ciega.

Validación en etapas: (1) integridad de artefacto; (2) integridad motor; (3) esquema/versiones; (4) conteos/hashes y referencias por tenant; (5) pruebas funcionales de negocio; (6) negativos auth/tenant; (7) health/SIEM; (8) plan corte y reversión. Un conteo global igual oculta diferencia en distribución por tenant o contenido. Prueba ejemplo filas a/1, b/1 y objetos a/1, b/2; global2/2, pero missing b/1 y extra b/2. No mover archivo de otro tenant para "cuadrar". Reconciliacion calcula conteos/sumas enteras por tenant, no saldos reales ni integridad completa.

En Firmatraza comprobar que la copia de documento y cadena de evento corresponde, no reemitir notificaciones. En Odoo filestore y DB consistentes y accesos. En RAG recuperar corpus autorizado y reconstruir índices después de verificar ACL. No confundir integridad de restore con evidencia jurídica o calidad de modelo IA.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con tenant_restore.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R837 — [NIST SP 800-184 (2016)](https://csrc.nist.gov/pubs/sp/800/184/final). Planificación recuperación.
- R850 — [PostgreSQL 17 Backup and Restore](https://www.postgresql.org/docs/17/backup.html). Métodos backup.
- R858 — [Docker volumes](https://docs.docker.com/engine/storage/volumes/). Volúmenes y persistencia, docs dinámica.
