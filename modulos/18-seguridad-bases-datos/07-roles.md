# 18.07 — Roles PostgreSQL, ownership, GRANT, REVOKE y mínimo privilegio

[Índice](README.md) · [Laboratorio G](laboratorios/G-roles.md) · [Código](codigo/roles.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio G.

PostgreSQL usa el concepto de rol: puede representar un usuario conectado (LOGIN) o un grupo/propietario (NOLOGIN). El rol de sesión se distingue del rol efectivo; current_user cambia con SET ROLE y dentro de una función SECURITY DEFINER. Crear objetos y cambiar su definición son facultades inherentes al propietario, no equivalentes a conceder SELECT. Las membresías pueden habilitar herencia o cambio de rol, según opciones y versión; evaluar el grafo transitivo, no sólo ACL directa.

Diseño recomendado de cuentas por responsabilidad:

| Rol conceptual | Permisos previstos | No debe poseer |
|---|---|---|
| owner | Propietario NOLOGIN de schema, tablas y funciones | Conexiones de API |
| migrator | Despliegue controlado, facultad limitada de asumir owner | Uso permanente en API |
| api | SELECT/INSERT/UPDATE por operación, USAGE requerido | SUPERUSER, BYPASSRLS, CREATEROLE, ownership, TRUNCATE |
| worker | Lectura/escritura mínima para su tarea | Lectura global por conveniencia |
| reporte | Lectura de proyecciones autorizadas | Modificación, datos secretos |
| backup | Facultades necesarias para respaldo bajo procedimiento | Reutilización como cuenta runtime |

CONNECT en base, USAGE en schema, SELECT en tabla y EXECUTE en función son diferentes. Para columnas se puede otorgar UPDATE(columnas) o SELECT(columnas) cuando corresponde: un permiso de tabla más amplio puede anular la intención de limitar columnas, por eso comprobar privilegio efectivo. Permisos en secuencias pueden ser necesarios cuando se utilizan defaults específicos; revisar la operación efectivamente usada. No usar GRANT ALL a runtime para resolver errores. Los permisos de PUBLIC se aplican a todos; analizar defaults (p. ej. EXECUTE de funciones nuevas). ALTER DEFAULT PRIVILEGES opera sobre objetos futuros del rol creador aplicable; no repara objetos existentes, ni aplica automáticamente por la membresía de otro creador. Diferenciar ACL y ownership de atributos SUPERUSER, CREATEROLE, CREATEDB, REPLICATION, BYPASSRLS.

El catálogo pg_roles permite inspeccionar atributos sin extraer verificadores de contraseña. has_table_privilege, has_schema_privilege, has_column_privilege y has_function_privilege ayudan a verificar permisos efectivos de un rol de aula. Complementar inspección con casos positivos y negativos bajo el sujeto real. Un administrador puede observar todo aunque el servicio no: nunca probar RLS sólo bajo la cuenta de administración.

roles.py modela una matriz conceptual, sin simular toda la semántica PG. En el complemento nativo se crean roles NOLOGIN, el owner crea los objetos y el administrador representa cada rol con SET LOCAL ROLE; las membresías de un runtime real deben probarse separadamente. owner NOLOGIN no elimina la facultad de actor privilegiado que pueda asumirlo.

## Referencias

R300, R302, R303; consultar [fuentes primarias y versiones](../../docs/referencias.md).
