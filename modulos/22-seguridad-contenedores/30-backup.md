# 30. Backup y restore de servicios contenerizados, RPO/RTO y consistencia

[Índice](README.md) · [Anterior](29-observabilidad.md) · [Siguiente](31-registry.md)

**Objetivo observable:** explicar el mecanismo y sus límites; tar de dos miembros, valida todo antes de escritura exclusiva y verifica digest.

Docker image y config de Compose no equivalen a backup de datos. La imagen permite redeploy del binario, pero no recupera una DB o documentos. Una copia de volumen puede no ser transaccional: si PostgreSQL está escribiendo, copiar su directorio sin procedimiento soportado no produce necesariamente recuperación válida. Usa estrategia PostgreSQL lógica o física/PITR según RPO/RTO, versión y consistencia, y prueba con DB de fixture. Para Odoo hay acoplamiento DB+filestore; Firmatraza DB+PDF+cadena de evidencia, Deepquery documentos/ACL/modelo/índice. La selección de punto recuperable exige conmutación coordinada o verificación de consistencia.

RPO pérdida tolerable; RTO tiempo objetivo de recuperación. Si backup diario a 02:00 y fallo a 16:30, potencial pérdida 14h30 sin otros logs. RPO de 15 min no se cumple. Restore 60 GB a 40 MB/s decimal: 1500 s=25 min de transferencia ideal; RTO 60 min deja 35 min para preparar, verificar, restaurar DB, archivos, arranque, tests y corte. El almacenamiento puede ser cuello de botella; medir copia y recuperación completa, no sólo transferencia.

El script genera tar propio con dos miembros regulares tamaño limitado, valida nombres, duplicados, tipo y bytes exactos ANTES de escritura en directorio privado vacío. Es contrato cerrado, no extractor genérico ni copia de DB. Retest rechaza sobrescribir el destino después del restore. Comparación SHA comprueba igualdad local; para autenticidad requiere manifiesto externo de confianza. El formato tar por sí solo no asegura confidencialidad ni resistencia a borrado. Backup en otro dominio de fallo, cifrado con llaves custodiadas y acceso mínimo. Para staging, clonar con datos sintéticos y egreso bloqueado para evitar email/webhooks/firmas reales; verifica negocio y ACL además de archivos.

## Consolidación práctica

Realiza el [laboratorio 22](laboratorios/22-backup.md) con [código original](codigo/backup.py). Contenido extraño, miembro ausente o symlink rechaza; segunda restauración no sobrescribe. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R551, R570, R571, en [referencias](../../docs/referencias.md).
