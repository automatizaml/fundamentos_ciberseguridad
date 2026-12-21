# 20.50 — Profundización: autorización atómica y control de versión SQL

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L35-autoridad_sqlite.md) · [Código](codigo/autoridad_sqlite.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Autorización y persistencia deben hablar del mismo estado

Una comprobación de autoridad previa a UPDATE no garantiza que permiso siga vigente cuando se ejecuta. La cuenta puede darse de baja, rol cambiar, documento firmarse o versión A pasar de v1 a v2. La brecha TOCTOU se reduce si la mutación exige condiciones de identidad, tenant, relación, estado y versión en transacción. No trasladar claims del token a SQL de forma libre; extraer identidad validada, usar parámetros y lista permitida. El SQL consulta condición del actor en dato confiable de aplicación y subconsulta sobre tenant del documento.

El programa autoridad_sqlite.py crea actores y documentos artificiales; key primaria compuesta (tenant,id), ambos tenants tienen id 1. UPDATE parametrizado incrementa versión sólo si tenant/id/version/estado/dueño coinciden y EXISTS actor activo, tenant correcto, versión de identidad vigente y rol editor. Scope doc:edit se verifica fuera y no se deriva de input editable en producción. La fila afectada debe ser exactamente 1 para éxito. Lectura de actores y mutación están en la misma sentencia del motor. En resultado U1 busca B otro tenant, documento A firmado, versión antigua y cuenta dada de baja: ninguno actualiza. Permitido A v1 cambia a A-v2 versión 2; B-v1 y A-final permanecen.

### Límites de evidencia y mejora PostgreSQL

La prueba usa SQLite memoria, no RLS, MVCC de PostgreSQL, cuentas reales ni carga. SQL de ejemplo no incluye policy por campo, membresía múltiple, ACL de lectura, triggers audit/outbox, ni actor autenticado directamente. Aplicación es fuente de identidad y sólo recibe contexto confiable. En PostgreSQL, roles, transacción, RLS, FK compuesta y query condicionada siguen siendo necesarias según arquitectura; una subconsulta de autorización puede leer snapshot, por lo que define aislamiento y orden de revocación/commit. Una transacción iniciada antes de baja puede ver estado antiguo dependiendo de aislamiento; si importa impedir cualquier commit posterior, diseña serialización/lock o versionado de política con reglas explícitas. No prometer revocación instantánea sin probar estado/concurrencia.

### Interpretación

Diferencia 0 filas por no encontrado, no autorizado, estado o versión; no debes revelar diferencias al actor que no puede ver recurso. Si actor autorizado y versión fue modificada, puede recibir 409/412 con contrato pertinente; compara decisión de lectura autorizada separada. Auditoría debe comprobar mutación commit y no sólo intención. En staging, prueba dos conexiones independientes, roles RLS real, versiones de permisos, update concurrente y baja; fixture no ensaya ese motor.

**Ejercicio:** si un backend verifica sólo id=1 sin tenant, ¿cuál caso demuestra problema? Existe id=1 para A y B. La clave compuesta y el predicado conjuntamente importan.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L35-autoridad_sqlite.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R418, R422, R417 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
