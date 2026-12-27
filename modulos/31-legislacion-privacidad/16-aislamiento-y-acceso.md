# 16 · Aislamiento multitenant y autorización documental

Una aplicación B2B puede verificar un token correctamente y aun así exponer información de otra empresa. Autenticación responde quién; autorización responde qué acción, sobre qué recurso, en qué contexto. Un tenant no es el mismo concepto que un usuario ni una base jurídica.

En PostgreSQL, con RLS, una política debe limitar filas para lectura y escritura; el rol de aplicación no debe ser superusuario ni tener BYPASSRLS; el propietario normalmente elude RLS salvo FORCE ROW LEVEL SECURITY. Revisar pooling: contexto de tenant ligado a transacción, no a conexión reutilizada. RLS no limita por sí sola copias, backups, cachés, servicios externos ni inferencias por mensajes de error. Profundizar en [módulo 18](../18-seguridad-bases-datos/README.md).

## Matriz práctica

| Actor | Lectura | Escritura | Exportación |
|---|---|---|---|
| trabajador A | sus documentos autorizados | intención/recepción | su copia |
| gestor tenant A | alcance asignado en A | flujo autorizado | permiso separado |
| soporte plataforma | metadatos mínimos | no por defecto | no |
| proceso backup | copia cifrada controlada | destino restringido | restauración por procedimiento |

Probar ausencia de tenant, tenant incorrecto, recurso ajeno, permiso caducado y tarea asincrónica con contexto perdido. La respuesta de denegación debe evitar revelar existencia del recurso cuando no corresponda. Guardar evidencia sin usar identificadores reales.

[L15](laboratorios/L15-acceso.md) usa SQLite en memoria para enseñar filtros de objeto y tenant, no para simular que RLS PostgreSQL está instalada. El test de integración real debe verificar rol, políticas y rutas de servicio en staging. Criterio: ninguna fila cruzada incluso si el identificador se conoce; no confundir UUID difícil de adivinar con autorización.
