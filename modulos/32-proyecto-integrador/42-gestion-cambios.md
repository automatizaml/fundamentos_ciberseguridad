# 42 · Releases, canary, rollback y deriva

El objetivo de un cambio no es sólo entregar funcionalidad sino conservar invariantes. Para una versión nueva: ticket y riesgo, requisitos/amenazas actualizados, build, tests, manifest y SBOM, staging, backup y migración compatible, aprobación, canary con señales de error/latencia e invariantes de seguridad, promoción o rollback. Revisar logs y métricas minimizados, no comparar cuerpos de documentos.

Canary: desplegar a fracción seleccionada y observar ventana y cantidad suficientes, con guardas explícitas. Una exposición entre tenants obliga a detener aun con tasa baja. El rollback de binario no restaura datos si migración cambió esquema/semántica. Diseñar compatibilidad expand-contract y procedimiento de recuperación consistente; si revertir implica pérdida de escrituras, decidir RPO y comunicación antes. No automatizar borrado o reenvío de documentos ante fallo.

Deriva: comparar configuración esperada (manifest/config renderizada/digest) con runtime efectivo, roles DB, red, imagen y principal. Un archivo de Git puede diferir del host porque alguien cambió configuración manualmente. Registrar excepción temporal y reconciliar. Probar permisos de host, SSH, firewall y service identity en VM propia. No aplicar cambios en infra real desde aula.

Los scripts candidatos no automatizan aprovisionamiento destructivo ni despliegue cloud. La guía de staging separa comandos de consulta y cambio.
