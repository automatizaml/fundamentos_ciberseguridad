# 48 · Evolución: de single-node a mayor escala

Compartir esquema es eficiente, facilita migraciones y reduce overhead, pero aumenta blast radius y riesgo de consulta sin filtro. DB por tenant refuerza aislamiento operacional y facilita exportación/restore de uno, a cambio de más conexiones, migración, inventario y costo; esquema por tenant opción intermedia con riesgo search_path. Elegir por tamaño, contrato, riesgo, residencia y salida, no por moda.

El prototipo SQLite serializa escritores y audita lecturas; a mayor concurrencia, pasar a PG probado, pool y locks de menor granularidad o stream de auditoría fiable, con outbox y claves compuestas. Escalar API horizontalmente: sesión compartida y revocación coherente, cache por tenant/rol/ACL/version, rate limiting distribuido, storage durable. Prometheus en tmpfs aula no es monitoreo durable. Validar disponibilidad ante pérdida de una instancia y dependencia compartida.

Un cluster no da HA si DB/KMS/DNS y backups son único punto de falla; replicación replica errores y borrados. Diseñar dominios de falla, quórum, failover, split brain, lag y pruebas. No usar réplica como backup. Plan de migrar un tenant: inventario y derechos, freeze/CDC, snapshot consistente, claves/objetos/índice, verificación de conteos y digest, cambios de DNS/config, doble escritura sólo si diseño consistente, rollback con delta, custodia y contrato.
