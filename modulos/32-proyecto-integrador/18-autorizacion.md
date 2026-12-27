# 18 · Autorización por rol, tenant, objeto y propósito

RBAC asigna capacidades a roles; ABAC evalúa atributos de actor, objeto y contexto. En el modelo, reader puede leer documentos operations del tenant; editor puede crear/actualizar los propios; manager puede leer todo su tenant y restringir documentos lógicamente. Para hr, además owner o manager. No hay permisos por departamento real ni relación laboral; es una política inventada a revisar.

| Caso | Esperado |
|---|---|
| editor A crea doc | 201 |
| reader A consulta operations | 200 |
| reader A modifica | 403 |
| manager B conoce ID de A | 404 |
| reader A consulta hr que no posee | 404 |
| manager A restringe | 204 |
| editor A intenta modificar doc de otro owner | 403 |

El ID no se toma de un enlace confiable ni secreto. La consulta siempre incluye tenant y objeto; listados/recuperación incluyen filtros antes de obtener texto. Cambiar X-Tenant o enviar campo tenant no cambia actor. La prueba positiva es necesaria para detectar falsos positivos de seguridad que bloquean todo. El modelo muestra errores genéricos; no prueba ausencia de inferencia temporal ni metadatos laterales.

Para producto, mapear grupos, documentos, acciones, delegación, representación, soporte, fiscalizadores y herramientas; validar por cada API, cola, índice y exportación. SQL parametrizado evita concatenación de valores pero no reemplaza autorización. La cuenta DB de aplicación tiene privilegios suficientes para operar múltiples tenants; su compromiso sigue siendo riesgo principal.
