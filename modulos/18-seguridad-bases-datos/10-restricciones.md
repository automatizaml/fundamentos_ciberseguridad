# 18.10 — Integridad referencial y reglas de negocio: claves compuestas, NULL y restricciones

[Índice](README.md) · [Laboratorio J](laboratorios/J-restricciones.md) · [Código](codigo/restricciones.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio J.

La integridad exige modelar relaciones y transiciones, no sólo comprobar tipos en Python. PK garantiza identidad, UNIQUE evita duplicados conforme a su semántica NULL, CHECK impone predicados de fila y FK referencia clave candidata. Una restricción CHECK que resulta NULL no equivale a un rechazo; NOT NULL complementa cuando se requiere un valor. PostgreSQL permite opciones de unicidad como NULLS NOT DISTINCT cuando se necesita tratar NULLs como iguales. Elegir con criterio, no hacer migraciones automáticas de semántica. FK garantiza existencia, no permiso; el rol puede seguir teniendo proyección de una fila no autorizada si la política está incompleta.

En el caso A y B ambos tienen id=1. Una FK sólo por documento_id no representa a qué tenant pertenece la fila. La pareja (tenant,documento_id) referencia la PK compuesta. Para documentos con UUID global igualmente puede exigirse UNIQUE del par en padre. El hijo debe portar tenant NOT NULL; con valores nulos, las reglas de FK pueden permitir ausencia de referencia (dependiendo de MATCH y columnas). La tabla fragmento exige ambos. Las acciones referenciales de DELETE y UPDATE deben decidirse: CASCADE puede ser necesario para hijos técnicos, pero borrar evidencia de firma por accidente puede ser incompatible con la política de retención. Evitar CASCADE indiscriminado en datos con requisitos de conservación. En PostgreSQL, índices en columnas referenciantes no se crean automáticamente por una FK; considerar su uso para joins y borrados, y el costo de escritura.

Los constraints actúan en todos los caminos permitidos por el motor, incluido otro worker. Pero reglas entre varias filas (p. ej. sólo un contrato activo por cierto conjunto, saldo de cuota) exigen diseñar unicidad, índices únicos parciales, exclusion constraints u operaciones transaccionales apropiadas. Probar también errores de concurrencia y aislamiento. Una comprobación SELECT previa seguida de INSERT no garantiza que otro escritor no cree una fila entre ambas operaciones.

Para RLS y claves únicas, recordar que el motor necesita preservar integridad aunque filas estén ocultas. Una unicidad global puede revelar existencia mediante error; si la regla de negocio es por empresa, modelarla por empresa. La API no debe devolver detalles de clave en conflictos; autorizar y mapear a error acotado. No utilizar diferencias de mensajes como prueba de permiso.

En el laboratorio, intentar asociar A con id 4 (existe sólo en B) debe ser denegado por FK; id 1 de A con fragmento distinto es válido. Duplicar (B,1,1) viola PK. PRAGMA foreign_keys=ON es requerido por conexión en SQLite, no equivale a activar FK en PostgreSQL. PRAGMA foreign_key_check detecta inconsistencias del fixture. Integridad no demuestra confidencialidad.

## Referencias

R299, R304; consultar [fuentes primarias y versiones](../../docs/referencias.md).
