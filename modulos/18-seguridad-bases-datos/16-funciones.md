# 18.16 — Funciones, procedimientos, triggers, search_path y privilegios

[Índice](README.md) · [Laboratorio P](laboratorios/P-funciones.md) · [Código](codigo/funciones.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio P.

## Código almacenado también es aplicación

Las funciones PostgreSQL pueden ejecutarse como SECURITY INVOKER (normalmente con contexto del llamador) o SECURITY DEFINER (con privilegios del propietario). En procedimientos, considerar además restricciones transaccionales particulares. Una función definer puede ser útil como interfaz estrecha para operación que requiere permisos específicos, pero constituye una nueva frontera privilegiada. No utilizarla automáticamente para resolver un permiso denegado. Diseñar entradas tipadas y acotadas, validación de actor, objeto, finalidad y efectos, y proyectar una salida mínima.

Los nombres no cualificados se resuelven a través de search_path. Si un esquema que puede escribir un actor no confiable está antes de los objetos esperados, la resolución puede escoger un objeto diferente. En funciones privilegiadas, usar nombres cualificados, search_path sólo con esquemas confiables y pg_temp al final cuando corresponda (la búsqueda de temporales tiene particularidades). Restringir CREATE y USAGE según rol, y auditar permisos de esquemas públicos, incluidos clústeres actualizados desde versiones anteriores. No depender de nombres implícitos por comodidad. Un definer propiedad de un rol con BYPASSRLS o dueño de tabla no forzada puede acceder a más filas; no asumir que RLS conserva el mismo sujeto. Si RLS utiliza current_user, una función definer cambia precisamente ese valor.

Para SQL dinámico dentro de PL/pgSQL, separar datos de estructura. EXECUTE con USING permite enlazar valores en comandos que admiten parámetros; los identificadores requieren composición controlada y cita correcta, más una allowlist de nombres. En funciones SQL simples, la sentencia estática con argumentos tipados es preferible. Nunca ejecutar una cadena recibida como "consulta del cliente". Las funciones se conceden mediante EXECUTE; revisar PUBLIC y default privileges del rol creador y el permiso efectivo. En transacción de creación, revocar defaults/EXECUTE y conceder explícitamente antes del commit evita intervalos de exposición.

Los triggers pueden mantener invariantes y auditoría, pero no reemplazan autorización. Analizar contexto de ejecución y acceso a tablas de evento, evitar efectos fuera de transacción y recursión accidental. Probar operaciones masivas, rollback y migraciones. Una función declarada STABLE hace promesas sobre su comportamiento dentro de consulta; IMMUTABLE es aún más fuerte, no declarar funciones que consultan política o datos cambiantes como inmutables para lograr rendimiento. VOLATILE es la opción conservadora cuando corresponda. Los permisos efectivos y semántica de evaluación deben revisarse a cada cambio.

El modelo funciones.py revisa una declaración: invoker/definer, esquemas confiables, dueño previsto, no EXECUTE público. No prueba que un definer sea seguro sólo porque su configuración parezca adecuada. El laboratorio native 03 crea una función invocadora que retorna estado, concede SELECT de columnas necesarias y EXECUTE al lector, y comprueba permiso de nota ausente. Está preparado para PG17, no verificado por ejecución en esta edición.

## Referencias

R303, R305, R318; consultar [fuentes primarias y versiones](../../docs/referencias.md).
