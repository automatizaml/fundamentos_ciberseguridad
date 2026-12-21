# Anexo C — PostgreSQL 17: catálogo de consultas y comprobaciones (NO ejecutado)

[Índice](../README.md) · [Taller nativo](../postgresql/README.md)

PostgreSQL 17 no está instalado en el entorno de edición. Las entradas se diseñaron con documentación primaria de PostgreSQL 17; son referencias sin prueba de ejecución. Ejecutarlas exclusivamente en el clúster temporal creado por ejecutar-local.sh, antes de que termine la sección indicada. El wrapper original ejecuta tres archivos fijos y elimina su clúster: para practicar consultas, añadir una selección de las consultas a una **copia local de los scripts** justo antes del RESET ROLE/ROLLBACK pertinente. No ejecutar en una base existente, ni cambiar rol sólo para que devuelva filas. Las consultas de catálogo requieren que existan los objetos y un rol apropiado; la visibilidad puede variar. No inspeccionan contraseñas ni cuerpos de documentos reales. No son recetas de hardening en producción.

## Identidad y versión (sin secretos)

| N.º | Consulta de referencia | Qué observar |
|---:|---|---|
| 1 | `SELECT version();` | Versión del servidor, no versión de cliente. |
| 2 | `SHOW server_version;` | Versión efectiva en sesión. |
| 3 | `SELECT current_database();` | Base del clúster de aula. |
| 4 | `SELECT current_user, session_user;` | Distinguir efectivo y original al usar SET LOCAL ROLE. |
| 5 | `SELECT current_schema();` | Primer esquema efectivo. |
| 6 | `SHOW search_path;` | Lista declarada de búsqueda. |
| 7 | `SELECT current_schemas(true);` | Esquemas efectivos incluidas implícitas. |
| 8 | `SELECT pg_backend_pid();` | PID de sesión propia para correlación. |
| 9 | `SHOW transaction_isolation;` | Aislamiento de sesión. |
| 10 | `SHOW transaction_read_only;` | Estado de solo lectura; no autorización. |
| 11 | `SHOW row_security;` | Preferencia de sesión; no bandera por tabla. |

## Inventario de roles/ACL y RLS (sólo objetos lab18)

| N.º | Consulta de referencia | Qué observar |
|---:|---|---|
| 12 | `SELECT rolname,rolcanlogin,rolsuper,rolbypassrls FROM pg_roles WHERE rolname IN ('lab_owner','lab_a','lab_b','lab_sin') ORDER BY rolname;` | Atributos de cuatro roles ficticios. |
| 13 | `SELECT rolname,rolcreatedb,rolcreaterole,rolreplication FROM pg_roles WHERE rolname IN ('lab_owner','lab_a','lab_b','lab_sin');` | Facultades no previstas. |
| 14 | `SELECT pg_has_role('lab_a','lab_owner','MEMBER');` | Membresía del runtime de aula en owner. |
| 15 | `SELECT has_schema_privilege('lab_a','lab18','USAGE');` | Acceso al espacio de nombres. |
| 16 | `SELECT has_schema_privilege('lab_a','lab18','CREATE');` | Crear objeto en schema debe ser falso. |
| 17 | `SELECT has_table_privilege('lab_a','lab18.documento','SELECT');` | SELECT de tabla debe ser verdadero. |
| 18 | `SELECT has_table_privilege('lab_a','lab18.documento','TRUNCATE');` | Debe ser falso. |
| 19 | `SELECT has_table_privilege('lab_a','lab18.documento','DELETE');` | Debe ser falso. |
| 20 | `SELECT has_column_privilege('lab_a','lab18.documento','tenant','UPDATE');` | Debe ser falso. |
| 21 | `SELECT has_column_privilege('lab_a','lab18.documento','estado','UPDATE');` | Debe ser verdadero. |
| 22 | `SELECT schemaname,tablename,policyname,permissive,roles,cmd FROM pg_policies WHERE schemaname='lab18' ORDER BY tablename,policyname;` | Tipo y roles de políticas. |
| 23 | `SELECT tablename,policyname,qual,with_check FROM pg_policies WHERE schemaname='lab18' ORDER BY tablename,policyname;` | Predicados de objetos propios. |
| 24 | `SELECT relname,relrowsecurity,relforcerowsecurity FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace WHERE n.nspname='lab18' AND relkind='r';` | RLS activada y forzada en tablas. |
| 25 | `SELECT relname,pg_get_userbyid(relowner) AS propietario FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace WHERE n.nspname='lab18' AND relkind IN ('r','v');` | Ownership de objetos. |
| 26 | `SELECT row_security_active('lab18.documento'::regclass);` | Resultado depende del rol efectivo; comprobar bajo lab_a. |
| 27 | `SELECT table_name,grantee,privilege_type FROM information_schema.table_privileges WHERE table_schema='lab18' ORDER BY table_name,grantee,privilege_type;` | Grants visibles a la sesión, no necesariamente todos. |
| 28 | `SELECT table_name,column_name,grantee,privilege_type FROM information_schema.column_privileges WHERE table_schema='lab18' AND grantee='lab_a' ORDER BY table_name,column_name,privilege_type;` | Privilegios de columna visibles. |
| 29 | `SELECT table_name FROM information_schema.tables WHERE table_schema='lab18' ORDER BY table_name;` | Objetos visibles en schema propio. |
| 30 | `SELECT table_name,column_name,data_type,is_nullable FROM information_schema.columns WHERE table_schema='lab18' ORDER BY table_name,ordinal_position;` | Forma y nulabilidad. |
| 31 | `SELECT conname,contype,pg_get_constraintdef(c.oid) FROM pg_constraint c JOIN pg_namespace n ON n.oid=connamespace WHERE n.nspname='lab18' ORDER BY conname;` | PK/FK/CHECK de aula. |
| 32 | `SELECT tablename,indexname,indexdef FROM pg_indexes WHERE schemaname='lab18' ORDER BY tablename,indexname;` | Índices y cobertura estructural. |
| 33 | `SELECT table_name,view_definition FROM information_schema.views WHERE table_schema='lab18';` | Definición visible de vista propia. |
| 34 | `SELECT relname,reloptions FROM pg_class c JOIN pg_namespace n ON n.oid=relnamespace WHERE n.nspname='lab18' AND relkind='v';` | Detectar opción security_invoker. |

## Oráculos de datos (ejecutar sólo bajo el rol efectivo previsto en 01)

| N.º | Consulta de referencia | Qué observar |
|---:|---|---|
| 35 | `SELECT count(*) FROM lab18.documento;` | Con lab_a o lab_b: 2; lab_sin: 0. |
| 36 | `SELECT tenant,count(*) FROM lab18.documento GROUP BY tenant ORDER BY tenant;` | Con lab_a: sólo A. |
| 37 | `SELECT count(*) FROM lab18.documento WHERE tenant='B';` | Con lab_a: 0; no demuestra aislamiento si se ejecuta bajo administrador. |
| 38 | `SELECT id,titulo FROM lab18.documento WHERE tenant='A' AND id=1;` | Con lab_a: título apostrofado. |
| 39 | `SELECT id,estado,version FROM lab18.documento WHERE tenant='A' AND id=1;` | Comparar antes/después de prueba de firma. |
| 40 | `SELECT tenant,count(*) FROM lab18.fragmento GROUP BY tenant;` | Con lab_a: sólo A. |
| 41 | `SELECT id,estado FROM lab18.resumen ORDER BY id;` | Vista invocadora bajo lab_a. |
| 42 | `EXPLAIN (COSTS OFF) SELECT id,estado FROM lab18.documento WHERE tenant='A' AND id=1;` | Plan estimado; no ejecuta consulta ni acredita autorización. |
| 43 | `SELECT pg_typeof(id) FROM lab18.documento LIMIT 1;` | Tipo observado de id (si visible). |
| 44 | `SELECT count(*) FROM lab18.documento WHERE tenant='A' AND id=4;` | Recurso ausente en A. |

## Contexto de transacción y funciones (02/03)

| N.º | Consulta de referencia | Qué observar |
|---:|---|---|
| 45 | `SELECT nullif(current_setting('lab18.tenant',true),'') IS NULL AS sin_contexto;` | Antes o después del ámbito local en 02. |
| 46 | `SELECT count(*) FROM lab_ctx.item;` | En 02 bajo lab_ctx_runtime: depende del contexto, 0 ausente. |
| 47 | `SELECT tenant,count(*) FROM lab_ctx.item GROUP BY tenant;` | En 02 sólo ámbito local. |
| 48 | `SELECT proname,prosecdef,proconfig FROM pg_proc p JOIN pg_namespace n ON n.oid=p.pronamespace WHERE n.nspname='lab_fn' AND proname='resumen';` | Invocadora y search_path en 03. |
| 49 | `SELECT has_function_privilege('lab_fn_reader','lab_fn.resumen(integer)','EXECUTE');` | En 03 debe ser verdadero. |
| 50 | `SELECT has_column_privilege('lab_fn_reader','lab_fn.dato','nota','SELECT');` | Debe ser falso. |
| 51 | `SELECT lab_fn.resumen(1);` | Estado borrador con lector de 03. |
| 52 | `SELECT lab_fn.resumen(2) IS NULL;` | Ausencia de id 2. |

## Configuración efectiva y observabilidad (sesión propia de aula)

| N.º | Consulta de referencia | Qué observar |
|---:|---|---|
| 53 | `SHOW statement_timeout;` | Tiempo de sentencia configurado. |
| 54 | `SHOW lock_timeout;` | Espera de lock configurada. |
| 55 | `SHOW idle_in_transaction_session_timeout;` | Duración idle en transacción. |
| 56 | `SHOW max_connections;` | Conexiones máximas, no pool real. |
| 57 | `SHOW work_mem;` | Memoria por operación aproximada. |
| 58 | `SHOW temp_file_limit;` | Límite temporal del servidor. |
| 59 | `SHOW ssl;` | Habilitación de TLS; no valida conexión propia. |
| 60 | `SHOW password_encryption;` | Método de almacenamiento al definir nuevas contraseñas. |
| 61 | `SHOW listen_addresses;` | En wrapper vacío, no TCP. |
| 62 | `SHOW log_min_duration_statement;` | Umbral de logging; no muestra SQL. |
| 63 | `SHOW log_parameter_max_length;` | Política de parámetros en mensajes no error. |
| 64 | `SHOW log_parameter_max_length_on_error;` | Política de parámetros al error. |
| 65 | `SELECT name,setting,unit,source FROM pg_settings WHERE name IN ('statement_timeout','lock_timeout','max_connections','work_mem') ORDER BY name;` | Origen y unidades; no volcar toda configuración. |
| 66 | `SELECT ssl,version,cipher FROM pg_stat_ssl WHERE pid=pg_backend_pid();` | Estado de transporte de sesión propia; socket sin TLS. |
| 67 | `SELECT state,wait_event_type,wait_event FROM pg_stat_activity WHERE pid=pg_backend_pid();` | Sólo backend propio; no extrae texto SQL. |
| 68 | `SELECT mode,granted,count(*) FROM pg_locks WHERE pid=pg_backend_pid() GROUP BY mode,granted ORDER BY mode,granted;` | Locks propios; no inspecciona sesiones de otros. |
| 69 | `SELECT pg_relation_size('lab18.documento'::regclass);` | Tamaño de heap del fixture. |
| 70 | `SELECT pg_total_relation_size('lab18.documento'::regclass);` | Tamaño total con índices, etc.; no métrica real. |
| 71 | `SELECT relname,n_live_tup,n_dead_tup FROM pg_stat_user_tables WHERE schemaname='lab18';` | Estadísticas aproximadas del fixture, no conteo exacto. |
| 72 | `SELECT extname,extversion FROM pg_extension WHERE extname IN ('pg_stat_statements','vector','pgaudit');` | Presencia de extensiones; no habilita nada. |

## psql: inspección acotada de objetos ficticios

| N.º | Consulta de referencia | Qué observar |
|---:|---|---|
| 73 | `\conninfo` | Identidad de sesión propia no publicar datos de conexión reales. |
| 74 | `\d lab18.documento` | Estructura, constraints y políticas de aula. |
| 75 | `\d lab18.fragmento` | FK compuesta. |
| 76 | `\dp lab18.*` | ACLs de objetos de aula. |
| 77 | `\dv lab18.*` | Vistas del schema. |
| 78 | `\df lab_fn.resumen` | Función propia de 03. |
| 79 | `\h CREATE POLICY` | Ayuda de sintaxis, no ejecuta DDL. |
| 80 | `\h ALTER DEFAULT PRIVILEGES` | Ayuda de grants futuros. |
| 81 | `\h GRANT` | Ayuda permisos. |
| 82 | `\h EXPLAIN` | Ayuda plan. |

**Total: 82 referencias SQL/psql no ejecutadas.**
Referencias R294–R305, R311, R314–R321 y R325. Los scripts nativos incluyen además cambios propios (CREATE ROLE, schema, tabla, GRANT y RLS) pero se mantienen separados de esta tabla de observación; revisarlos como una unidad y no trasladar sus privilegios a producción.
