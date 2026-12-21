# 18.20 — Migraciones seguras, DDL, índices, compatibilidad y rollback

[Índice](README.md) · [Laboratorio T](laboratorios/T-migracion.md) · [Código](codigo/migracion.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio T.

Migrar una base cambia simultáneamente estructura, reglas de integridad, permisos, versión de la aplicación y desempeño. Diseñar el cambio como una transición de estados: esquema inicial, expansión compatible, migración de datos acotada, transición de escritores/lectores, validación, contracción posterior. Añadir columna sin considerar lectores antiguos, bloquear tablas grandes durante horas o quitar una política de seguridad temporalmente son riesgos evitables.

PostgreSQL admite DDL transaccional para muchas operaciones, pero no todas: CREATE INDEX CONCURRENTLY no se ejecuta dentro de un bloque de transacción normal; tiene etapas, locks y posibles índices inválidos ante fallo. Una restricción NOT VALID para ciertos tipos de constraints permite introducirla sin verificar inicialmente todas las filas, luego VALIDATE CONSTRAINT con condiciones de bloqueo distintas; filas nuevas quedan sujetas a la constraint, según operación. Diseñar backfill por lotes, idempotencia, verificación de conteos y FK, ventana, monitorización y aprobación. No asumir que un ALTER TABLE no bloquea por ser corto en una base vacía. Los cambios con impacto en RLS o grants usan una revisión explícita de ACL efectiva, owner, default privileges y políticas en ambos estados.

Diferenciar revertir el código, revertir el DDL y revertir datos. Después de cambiar escala o eliminar una columna, un rollback de binario no recupera datos eliminados. Una migración debe identificar operaciones irreversibles y exigir restauración probada o conservación temporal. Evitar que la cuenta runtime tenga permisos de migración; usar credenciales de release con acceso temporal, identidad de revisión, revisión por pares y sin uso desde peticiones. No imprimir secretos al ejecutar migración.

En el ejercicio SQLite, ALTER TABLE ADD COLUMN revision ocurre dentro de BEGIN. Un fallo de aula simulado provoca rollback y no aparece columna; segunda ejecución confirma, conserva 5 filas con default v1. Esto demuestra atomicidad de esa operación SQLite, no de cada DDL PG. Para un proyecto real, ejecutar regresión de contratos y permisos antes/después, comprobar versiones de clientes coexistentes, tiempos y locks con datos sintéticos representativos, preparar ruta de recuperación. No copiar el ejemplo SQL sobre tu base productiva.

**Checklist:** ¿la revisión de migración identifica objetos nuevos y rol creador?, ¿grants y políticas fueron parte de la transacción de creación?, ¿qué cambia en las consultas preparadas/pool?, ¿puedes parar backfill?, ¿qué datos es posible restaurar?, ¿quién puede autorizar el último paso?

## Referencias

R299, R303, R309; consultar [fuentes primarias y versiones](../../docs/referencias.md).
