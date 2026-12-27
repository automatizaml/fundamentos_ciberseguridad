# 22 · Conexiones, pools y migraciones sin ampliar privilegios

La aplicación abre una conexión por transacción en el aula, lo cual facilita comprensión pero cuesta latencia. Un pool reutiliza conexiones; al devolver una conexión, contexto tenant, rol, search_path, transacción y variables no deben contaminar al siguiente usuario. SET LOCAL/set_config true se revierten al finalizar transacción. Probar A→B→sin contexto en éxito, excepción y cancellation, bajo pool real.

El adaptador PG configura search_path a lab32,pg_catalog y statement/lock timeouts como candidato; conceder USAGE pero no CREATE en schema a runtime. Migraciones sólo con owner autorizado, ejecutadas antes del arranque con backup y plan de rollback. No mezclar credencial de administración en contenedor API.

Diseñar cambios expand-contract: primero esquema compatible, despliegue que entiende ambos formatos, backfill acotado idempotente, validar conteos/consistencia y luego retirar antiguo. Si migración irreversible, rollback de binario no basta; usar restauración y preservar escrituras posteriores según plan. No ejecutar ALTER sobre producción desde aula.

Checklist: versión y hash de migración; ambiente y rol efectivos; ventana; capacidad de I/O; compatibilidad con API; transacción donde sea posible; ruta de fallo; prueba de recuperación; autorización del owner. En el aula schema_sqlite.sql crea base nueva exclusiva, no migra un archivo existente. Los scripts 00-roles/01-schema son instalación única para DB LAB vacía, no idempotentes.
