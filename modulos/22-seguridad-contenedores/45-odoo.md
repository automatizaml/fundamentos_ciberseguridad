# 45. Caso Odoo y PostgreSQL: filestore, addons, workers y despliegue

[Índice](README.md) · [Anterior](44-deepquery.md) · [Siguiente](46-sonda.md)

**Objetivo observable:** explicar el mecanismo y sus límites; tar de dos miembros, valida todo antes de escritura exclusiva y verifica digest.

~~~text
HTTPS -> proxy -> odoo (front/datos)
                   -> postgresql (datos sólo)
                   -> filestore volume
admin/deploy -> revisión addons + artefactos
backup -> DB y filestore coordinados
~~~
Para Odoo en Compose usa versión soportada y revisión de addons, no tag mutable ni descarga de addons al iniciar. Separa rol Linux de rol PostgreSQL; privilegios de aplicación y multiempresa se rigen por modelo de Odoo y DB, no por UID de contenedor. Proxy, puertos longpolling/websocket y configuración de workers varían por edición; consultar documentación exacta y no exponer interfaces administrativas innecesarias. El filestore requiere permisos de estado del servicio, pero no debe dar escritura general a código de addons ejecutado. Si migras versión Odoo, no asumas compatibilidad backward del esquema y datos.

Ejemplo de operación para 6 empresas: una copia a 03:00 de DB y 04:00 de filestore puede contener documentos referenciados que no coinciden; diseña punto consistente mediante procedimiento soportado y retest de lectura de adjuntos, permisos multiempresa y transacciones sintéticas. En clon deshabilita email, procesos programados e integraciones externas hasta validación autorizada. Cambios de addons: CI con tests y build, digest aprobado, backup verificado previo, prueba de migración en staging, plano de corte, criterios de aborto y rollback de datos si requerido. Etiqueta de imagen anterior no recupera base migrada. Para capacidad de DB ajusta pool por worker y conexiones totales; por ejemplo 8 workers × 6 conexiones máximas = 48 potenciales más admin/background; compara capacidad servidor y límites reales configurados, no tomarlo como valor recomendado. Reduce blast radius ambient y separa credenciales. No se toca Odoo real de Indoor ni Barca.

## Consolidación práctica

Realiza el [laboratorio 22](laboratorios/22-backup.md) con [código original](codigo/backup.py). Contenido extraño, miembro ausente o symlink rechaza; segunda restauración no sobrescribe. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R546, R551, R571, en [referencias](../../docs/referencias.md).
