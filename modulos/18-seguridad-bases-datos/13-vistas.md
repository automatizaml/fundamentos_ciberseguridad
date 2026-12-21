# 18.13 — Vistas, proyecciones, permisos de columnas y exposición indirecta

[Índice](README.md) · [Laboratorio M](laboratorios/M-vistas.md) · [Código](codigo/vistas.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio M.

Una API no debería traer todas las columnas para luego ocultar campos en la interfaz. La minimización empieza en la consulta. Una vista puede expresar una proyección de negocio y una interfaz estable para reporting, pero su contexto de seguridad merece revisión. Una vista normal PostgreSQL se evalúa con comprobaciones de privilegio de relación base que habitualmente corresponden al propietario de la vista; las políticas RLS aplicadas pueden depender del contexto de ese propietario. No asumir que la vista hereda automáticamente el ámbito del llamador. Desde PG 15, una vista con security_invoker=true usa privilegios y políticas de fila del invocador sobre relaciones base, además de requerir permiso sobre la propia vista. El llamador debe tener los permisos necesarios sobre las columnas base; esto no introduce por sí solo una frontera que impida consultas directas a toda la tabla si ya se otorgaron permisos amplios.

security_barrier es otra propiedad: restringe determinadas reordenaciones de predicados para evitar que funciones no leakproof evalúen datos que la vista pretende filtrar antes; no sustituye security_invoker ni RLS. Las reglas de leakproof y el planificador importan en presencia de funciones. No designar una función como leakproof sin justificativo; su semántica es delicada y reservada a administración. WITH CHECK OPTION de vistas actualizables es diferente de RLS WITH CHECK: controla que la modificación por la vista produzca filas visibles a través de esa vista según el tipo de opción; no remplaza políticas a nivel de tabla. Una vista materializada almacena resultados desde el momento de refresh: no es un filtro dinámico por sesión de quien lee. Debe tratarse como nueva copia, con ACL, retención, tenant y pruebas propias. No publicar un agregado global a todos los clientes.

En el laboratorio, SQLite crea una vista resumen con tenant, id y estado, y la consulta devuelve sólo id y estado para A. El cursor permite verificar las claves exactas. Esa vista es una proyección real, pero SQLite carece de ACL por rol y cualquiera que posea la conexión puede acceder a tablas. La práctica PG nativa usa security_invoker y prueba visibilidad de dos roles. Si decides dar acceso a una vista de payroll, revisar también grants en tablas y posibilidad de inferir salarios mediante combinaciones de filtros. La API devuelve DTO con campos explícitos: usar una lista de salida, no una lista de campos que quitar.

**Ejercicio conceptual:** crea una especificación de vista de estado de firma con identificador, versión, fecha de firma y estado, sin texto ni datos personales. Explica qué rol puede acceder a la tabla, qué rol a la vista, y qué pruebas negativas demostrarían que no puede consultar el contenido. No prometer privacidad sólo por usar la palabra vista.

## Referencias

R300, R304, R311; consultar [fuentes primarias y versiones](../../docs/referencias.md).
