# 24 · Versiones inmutables, almacenamiento y límites de archivo

Un documento publicado puede tener varias versiones. El texto exacto que se revisó debe identificarse por bytes y digest; un cambio produce nueva versión en vez de sobrescribir silenciosamente. En aula no se actualizan filas versions por ruta de API, aunque un administrador DB podría modificar; grants PG dejan al runtime insertar/leer pero no actualizar versiones. La integridad se prueba con tag y digest, no se afirma inmutabilidad física.

Usamos texto UTF-8 máximo 65536 bytes en DB para reducir complejidad y probar transacciones reales. Para PDF/objetos grandes, utilizar blobs u object storage con referencias, autorización de descargas, validación MIME y tamaño, cuarentena, análisis de contenido, aislamiento de parsers, digest y version_id; nunca confiar extensión o nombre de archivo. URL presignada es credencial temporal, con scope/expiración y no registrada en logs.

Consistencia DB-objeto no es una transacción ACID única: usar estado PENDING→AVAILABLE, idempotencia, outbox, verificación digest y job reconciliador. Un upload fallido deja candidato no visible; un job elimina huérfanos sólo tras retención y revisión. El restore debe recuperar DB y objetos de punto compatible y verificar versiones. Todos esos casos son staging y diseño, no implementación de PDF.

Prueba local: crear, leer, actualizar expected_version 1, leer 2; un intento de actualización antigua no cambia el documento. Ver capítulo 20.
