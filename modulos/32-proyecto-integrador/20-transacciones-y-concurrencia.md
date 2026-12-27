# 20 · Transacciones, bloqueo, CAS y rollback

Una solicitud HTTP que ejecuta varias escrituras requiere atomicidad cuando sus cambios representan el mismo hecho: crear doc, versión y evento; actualizar versión y auditoría; registro de intención y evidencia; supresión y ledger. Si la segunda escritura falla, la primera no debe quedar visible.

En SQLite cada conexión abre transacción explícita; BEGIN IMMEDIATE en escritura serializa escritores. El WAL permite lectores concurrentes bajo condiciones del motor, no elimina el límite de un escritor. En el aula las lecturas documentales generan auditoría transaccional y por tanto usan transacción de escritura, aumentando serialización. Medir antes de adoptar en alta carga.

CAS (compare-and-swap): UPDATE docs SET version=version+1 WHERE tenant=? AND id=? AND version=? AND deleted=0; si rowcount != 1 el cliente recibe 409. Dos escritores con versión 1: sólo uno puede mover a 2, el otro debe releer y decidir, nunca sobrescribir silenciosamente. La prueba usa dos threads y verifica exactamente una respuesta versión 2 y una 409. Otro test fuerza fallo al escribir versión y comprueba que el contador vuelve a 1 y existe una sola versión.

En PostgreSQL candidato se usan xact advisory locks con orden usuario→tenant para sesiones y eventos encadenados; lock por tenant serializa cambios, hash de lock puede colisionar y serializar de más, no concede acceso. Todo lock debe limitar tiempo; conflictos/deadlocks se manejan con retry idempotente y oráculo, no repetición ciega. Probar nativamente antes de aceptar.
