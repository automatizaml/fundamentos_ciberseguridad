# Lección 33 — Ejercicio de backup y restore coherente de base y documentos

[Índice](README.md) · [Anterior](32-dr.md) · [Siguiente](34-snapshots.md)

Una copia de archivos en caliente no garantiza consistencia transaccional de DB. Usa herramientas de backup/restore soportadas por la versión y motor (PostgreSQL lógico o físico/PITR según objetivo; SQLite backup API en aula). DB y documentos externos deben coordinarse: una fila apunta a objeto/versión/hash, el objeto se guarda en momento distinto. Para extracción de backup coherente, planifica snapshot/application checkpoint o mecanismo de reconciliación, evita reusar IDs/versiones que sobreescriben histórico. Define verificación de lectura, permisos de tenant, integridad y negocio. No ejecutar restore en DB productiva ni enviar emails/webhooks desde clon.

La práctica crea SQLite :memory:, tabla docs id, tenant, sha, almacena fila ficticia y hace Connection.backup a db temporal propio (snapshot); escribe doc.txt propio; cambia hash en DB origen para simular versión posterior; restaura backup en otra conexión :memory:. integrity_check ok y la fila restaurada coincide con hash de doc.txt, distinta de origen actualizado. Un documento alterado no coincide. No implementa backup Postgres, snapshot atómico de múltiples servicios o cifrado de disco. Todo se elimina al salir del contexto. Puedes extender fixture con otra fila y manifiesto, sólo datos sintéticos, sin usar DB externa.

| Verificación | Evidencia | Límite |
|---|---|---|
| DB abre e integrity_check | estructura SQLite | no reglas de negocio |
| hash coincide | bytes con referencia | autenticidad necesita manifest confiable |
| tenant correcto | fila ficticia | RLS efectiva no probada |
| punto anterior | diferencia origen/post | no RPO real |

Para Odoo, DB+filestore y versión addons; Firmatraza DB+PDF+eventos/llaves; Deepquery documentos+metadata ACL y versión embeddings/índice. Antes de restaurar, validar destino aislado, secretos de staging y egress bloqueado; medir RTO completo.

## Práctica y evidencia

- [Laboratorio 29: restore](laboratorios/29-restore.md) · [Código](codigo/restore.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R675, R679, R681 en el [catálogo de fuentes](../../docs/referencias.md).
