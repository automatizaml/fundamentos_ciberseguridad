# Glosario

[Índice](README.md)

| Concepto | Definición |
|---|---|
| ACL | Lista de privilegios por objeto/rol; revisar permisos efectivos y membresías. |
| Actor | Identidad del sujeto de negocio autenticada por autoridad confiable. |
| Autorización | Decisión sobre sujeto, operación, recurso, ámbito y condiciones. |
| Bind | Asociación de valor tipado a una consulta preparada/portal. |
| CAS | Compare-and-swap: actualización condicionada por versión esperada. |
| Constraint | Regla de integridad declarada y aplicada por motor. |
| DDL | Definición o cambio de objetos y estructura. |
| DML | Manipulación de datos, p. ej. INSERT, UPDATE, DELETE. |
| DTO | Proyección explícita de campos a una frontera de interfaz. |
| FK | Clave foránea; preserva referencia a clave candidata. |
| FORCE RLS | Aplicar políticas también al owner, salvo sujetos exentos como superuser/BYPASSRLS. |
| GUC | Ajuste de configuración de PostgreSQL; custom settings son contexto, no autenticación. |
| HBA | Reglas de autenticación de clientes de PostgreSQL. |
| Idempotencia | Repetición con misma intención y semántica de resultado sin duplicar efecto. |
| Índice | Estructura auxiliar para acceso, costo y orden; no autorización. |
| MVCC | Concurrencia mediante versiones y snapshots. |
| NOLOGIN | Rol que no autentica directamente una conexión. |
| ORM | Mapeo objeto-relacional; no es frontera automática de autorización. |
| Outbox | Evento persistido con transacción de negocio y procesado posteriormente. |
| Owner | Propietario con facultades inherentes sobre el objeto. |
| PITR | Recuperación a punto temporal con base backup y WAL adecuado. |
| Pool | Conjunto reutilizable de conexiones; requiere limpieza de estado. |
| Public | Rol implícito de todos los roles; revisar privilegios implícitos. |
| RLS | Seguridad por fila, políticas en el motor PostgreSQL. |
| RPO | Pérdida máxima de datos tolerable en objetivos de continuidad. |
| RTO | Tiempo objetivo para restablecer servicio validado. |
| SCRAM | Mecanismo de autenticación por reto-respuesta con verificadores. |
| SECURITY DEFINER | Función con autoridad del propietario; requiere diseño minucioso. |
| SECURITY INVOKER | Función con autoridad del llamador. |
| security_invoker (vista) | Opción que usa ACL y RLS de invocador sobre relaciones base. |
| Snapshot | Conjunto de versiones visibles a una operación/transacción. |
| SQLSTATE | Código de resultado/error del motor, preferible a parsear mensaje. |
| Tenant | Ámbito lógico de una organización; no dato autoconfiable de entrada. |
| TLS verify-full | Modo libpq de verificación de CA e identidad del servidor. |
| USING | Predicado de filas existentes elegibles bajo política RLS. |
| WITH CHECK | Predicado de filas nuevas propuestas bajo política RLS. |
| WAL | Registro previo de cambios para recuperación y persistencia. |
| Write skew | Anomalía de escrituras en filas distintas que rompe regla conjunta. |
| RAG | Generación aumentada por recuperación; requiere autorización de fuentes. |
