# 03 · Inventario y clasificación de activos

Un inventario es un grafo de dependencias, no una lista de máquinas. Un documento tiene original, versiones, metadatos, digest, eventos, posibles copias y derivados. Una clave protege bytes pero también es activo de recuperación. Usuarios, permisos, artefactos de release y DNS son activos lógicos de seguridad; falla de cada uno tiene consecuencias distintas.

| Activo | Propietario lógico | Clasificación/amenaza | Evidencia |
|---|---|---|---|
| versión cifrada | tenant | confidencialidad, sustitución | AAD, tag, digest |
| sesión | usuario | suplantación | hash, vencimiento, revocación |
| llaves | servicio | exposición, pérdida | permisos, inventario y restore |
| base de datos | operación | corrupción, cruces | restricciones, consultas y backup |
| auditoría | control interno | alteración/truncamiento | HMAC encadenado y ancla externa |
| imagen/config | equipo plataforma | deriva, dependencia | manifiesto, hash y validación runtime |
| copia | continuidad | exposición, restauración incorrecta | sellado y cuarentena |

Mapear también identidades de máquina y relaciones con terceros. No publicar nombres de hosts reales, correo, .env, DSN o secretos. En aula, los nombres lab-a y lab-b son dominios de seguridad inventados.

Preguntas de diseño: ¿qué necesita el servicio para arrancar?, ¿qué debe estar disponible para recuperar?, ¿qué activo tendría privilegio para leer todos los tenants?, ¿qué copias permanecen después de eliminar? El inventario se actualiza por release y se enlaza al análisis BIA del módulo 30. Para staging, validar inventario efectivo desde configuración, runtime y contratos. No aceptar el diagrama como prueba de realidad.
