# Lección 17 — Object storage, buckets, ACL, políticas, prefijos y tenants

[Índice](README.md) · [Anterior](16-frontdoor.md) · [Siguiente](18-enlaces.md)

Object storage maneja objetos identificados por bucket/container y key/name, con metadatos y eventualmente version ID. No es filesystem POSIX: prefijos parecen directorios pero no implican DAC, y versiones/consistencia dependen del servicio. S3, Azure Blob, Google Cloud Storage y OCI Object Storage tienen autorizaciones específicas (IAM, bucket/container policy y ACL según configuración), replicación y lifecycle. Por defecto y diseño, almacenar documentos privados sin acceso público, bloquear grants públicos disponibles y verificar políticas efectivas; no confiar en nombre secreto del bucket. Un bucket público puede exponer contenido indexado a Internet. No buscar buckets públicos ni consultar de terceros.

Para SaaS multitenant, dos estrategias: bucket/containter por tenant, o bucket común con prefijos/metadata/política y autorización de aplicación. Cada una tiene límites de escalabilidad y operación. Con bucket compartido, no confiar en prefijo textual aportado por cliente: backend deriva key desde recurso autorizado en DB y actor, y verifica versionId/tenant. Si una aplicación opera con rol que puede leer todo bucket, aislamiento depende de aplicación y otras fronteras; limita IAM cuando sea viable y mantén control por documento. Runtime API de firma no requiere permiso de eliminar todas versiones/retención.

~~~text
token usuario -> app auth tenant A -> lookup doc A/version
                                 -> obj a/doc-1
                 tenant B distinto -> DENY
~~~

El script permite sólo api-a get a/doc-1 o a/doc-2 (análogamente b) y niega public, delete y cruces. No es una implementación S3, no usa keys arbitrarias. Define diagnóstico: si 403, distinguir rol, política bucket, encryption key, endpoint, credencial expirada, objeto existente/faltante sin revelar existencia al actor indebido. No hacer público para resolver 403. Registra owner/clasificación, versión, encryption mode, política, retención y restore.

## Práctica y evidencia

- [Laboratorio 14: objetos](laboratorios/14-objetos.md) · [Código](codigo/objetos.py)
- [Laboratorio 15: enlace](laboratorios/15-enlace.md) · [Código](codigo/enlace.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R637, R638, R639 en el [catálogo de fuentes](../../docs/referencias.md).
