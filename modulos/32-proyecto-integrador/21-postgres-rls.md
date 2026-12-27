# 21 · PostgreSQL: roles, RLS y contexto por transacción

El adaptador PostgreSQL es candidato no ejecutado; el esquema usa roles sin login lab32_owner, lab32_app y lab32_seed. Crear usuarios login separados y conceder sólo membresías necesarias; quitar seed tras inicializar. No conectar aplicación con postgres, superusuario, propietario o BYPASSRLS.

PostgreSQL permite políticas RLS que condicionan filas leídas y escritas. ENABLE activa; FORCE obliga normalmente al propietario, excepto superusuarios y roles BYPASSRLS. USING filtra filas existentes; WITH CHECK controla nuevas filas. Ambas se aplican en tablas dominio. La política compara tenant con current_setting de lab32.tenant, true, usando nullif vacío. Contexto se fija con set_config(..., true) en transacción, no en sesión persistente. Sin contexto, no hay filas.

**Límite central:** una cuenta de aplicación capaz de ejecutar SQL arbitrario puede establecer esa GUC; el patrón es defensa en profundidad contra errores de filtros, no aislamiento contra compromiso de la cuenta. Privilegios mínimos, consultas parametrizadas y separación de cuentas/distribución son esenciales. En escenarios de mayor riesgo evaluar bases/roles independientes.

El contrato SQL de staging crea fixtures en transacción, prueba lectura sin contexto, positiva A y negativa B, rechazo WITH CHECK, UPDATE ajeno con 0 filas; ROLLBACK. No ejecutarlo en una DB real. Validar además pools, errores, prepared statements, migraciones, backup y permisos efectivos. Referencia [R1001](referencia/fuentes.md#r1001).
