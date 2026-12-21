# 18.25 — Taller avanzado PostgreSQL nativo: roles efectivos, RLS y contexto

[Índice](README.md) · [Complemento nativo PostgreSQL](postgresql/README.md) (no ejecutado en esta edición).

**Objetivo:** Distinguir la autoridad de rol de un contexto transaccional elegido por backend, y definir los resultados esperados de tres scripts PostgreSQL nativos.

## Tres experimentos con oráculos, no un servidor productivo

Este taller complementa los 24 programas Python. Los scripts se diseñaron para PostgreSQL 17.x; **no se ejecutaron aquí** por falta de binarios PostgreSQL. El wrapper utiliza exclusivamente un clúster generado de nuevo en un directorio privado, socket Unix 0700 y sin escucha TCP. La autenticación trust del socket es una decisión de aula local y no debe replicarse en producción. Requiere usuario normal, Bash y binarios de una versión compatible. Nunca pegar los scripts en una base existente. Ver [instrucciones del taller](postgresql/README.md). El wrapper no recibe destino ni DSN.

### Experimento 1: autoridad del rol

El administrador del clúster de aula crea owner, A, B y sin política. Todos NOLOGIN y sin superusuario o BYPASSRLS. SET LOCAL ROLE es un mecanismo del administrador para representar el rol efectivo, no una autenticación de usuario. Owner crea esquema, tablas, inserta fixtures y habilita/forza RLS. Para A y B las políticas usan comparación literal de tenant, y se conceden permisos de actualización sólo sobre columnas autorizadas. El lector sin política tiene permiso de tabla, pero no filas. La vista security_invoker conserva el contexto del rol llamante. Bajo A se prueba conteo, B invisible, permisos de columnas, ausencia de TRUNCATE y CREATE, inserción ajena rechazada por RLS y FK compuesta. El UPDATE con versión afecta exactamente la fila propia; repetición con versión antigua afecta cero. Luego se verifica estado de B intacto. Bajo owner con FORCE y sin política aplicable se verifica ausencia de filas. Si hay error, ON_ERROR_STOP aborta; si se completa, ROLLBACK elimina objetos y roles de esa transacción.

### Experimento 2: variable de aplicación

La política usa tenant = nullif(current_setting('lab18.tenant',true),''). El contexto falta en la primera transacción: no hay filas. El supervisor de aula establece A sólo durante transacción; A ve sus filas. COMMIT, nueva transacción, se comprueba ausencia de contexto. Después B ve las suyas; ROLLBACK y verificación posterior de ausencia. Este experimento usa un rol compartido, no garantiza aislamiento contra SQL arbitrario de ese rol. Es útil si el backend es autoridad confiable y sólo ejecuta consultas fijas. Es una única sesión y no simula múltiples conexiones de pool real.

### Experimento 3: proyección via función

El owner define una función SQL SECURITY INVOKER, fija search_path y revoca default EXECUTE público para funciones futuras del rol creador. Concede USAGE de schema, SELECT de id/estado y EXECUTE de función al lector; no nota. Se comprueban estado, ausente y permisos de columna. Funciones SECURITY DEFINER quedan como riesgo a modelar, no mecanismo adoptado sin necesidad. La referencia SQL no incluye acceso privilegiado a datos de otras empresas.

### Evidencia que debes guardar

Versión de PostgreSQL, tres marcadores de éxito, código de salida, conteos de políticas y flags de relrowsecurity/relforcerowsecurity del fixture. No hay que copiar logs del host, catálogos de credenciales ni datos corporativos. Si psql falla, conserva mensaje acotado de aula, identifica el oráculo y revisa SQL; no cambies permisos para que pase sin entender. Una consulta de catálogo puede mostrar política configurada; los DO bajo roles efectivos verifican semántica en ejecución.

No se debe registrar ninguno de los tres como ejecutado hasta obtener evidencia real del clúster local. Después podrás diseñar una prueba con login de servicio real, TLS y pool en staging autorizado, con sesiones independientes, identidades y fixtures. El uso exclusivo de socket privado no demuestra seguridad de red, y el éxito de estos scripts no acredita una base existente.

## Referencias

R300, R302, R304, R305, R306, R311, R318; consultar [fuentes primarias y versiones](../../docs/referencias.md).
