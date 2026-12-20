# 13. Identidades de servicio, datos y permisos: superficie no reducible a puertos

## Objetivos

Representar identidades, recursos y permisos; separar rol aprobado de permisos observados; reconocer límites de almacenamiento/BD, IAM y RLS. No se usa ninguna credencial real.

## 1. Inventario orientado a datos

API recibe documento ficticio, procesa, almacena en BD/archivos, genera registro. Cada copia tiene dueño/propósito, tenant, nivel de sensibilidad, localización, acceso permitido, retención y respaldo. Los metadatos pueden ser sensibles incluso sin contenido. El inventario debe registrar recurso de datos, clasificación, identidad que accede, operaciones (leer, escribir, administrar, restaurar), frontera y evidencia. No recolectar datos, tablas de usuarios, secretos, contraseñas, tokens, dumps de producción o variables de entorno. En curso todos son IDs simbólicos.

Ejemplo: identidad svc-api autorizada a leer bd-lab; aparece permiso adicional borrar archivo-lab. Esto es deriva respecto de política aprobada, no prueba que haya realizado la acción. No probar el permiso excesivo ejecutando borrado; examinar política de fuente autorizada y corregir con flujo de cambios. Una identidad puede ser humana, de aplicación, workload, job o proveedor. Las credenciales rotan y tienen ciclo; registrar referencia y dueño, no valor. Distinguir autenticación (quién), autorización (qué/qué recurso), auditoría (qué ocurrió).

## 2. Modelo de conjuntos

Permiso p=(identidad,recurso,acción), conjunto A aprobado y O observado en vista vigente. O-A adicionales; A-O ausentes solo si vista completa; A∩O coinciden. [identidades.py](codigo/identidades.py) valida duplicados y campos. Si O parcial, adicionales observadas se informan, ausentes None, no concluir que permiso se retiró. El modelo no evalúa herencia, condiciones temporales, deny explícito, relaciones de roles, IAM/SAML/OAuth, RLS ni autenticación. En políticas reales, un allow declarado puede quedar limitado por deny o condiciones, y permiso efectivo puede depender de varias capas; inventariar definición y evidencia efectiva distintamente.

Un conjunto vacío O con cobertura incompleta no demuestra que nadie tenga permisos. Un permiso presente no prueba uso, ni que actor tenga credencial válida. Un cambio efectivo de permisos se trata con dueño y revisión. No usar diferencias para intentar acceso.

## 3. BD y servicios internos

PostgreSQL, por ejemplo, separa listen_addresses y port (escucha), reglas pg_hba.conf (selección de autenticación por tipo de conexión, red/usuario/base), privilegios de roles y objetos y RLS por tabla/política. Una configuración de listener no prueba quién accede una tabla; pg_hba no sustituye privilegios de objeto ni las condiciones de RLS. Un bind local no garantiza acceso restringido si otro proceso autorizado local actúa como intermediario. En entornos Docker, red de datos interna y no publicar puerto son decisiones de arquitectura, no aislamiento por tenant. Registrar rol de servicio por objetivo, no usar una cuenta privilegiada general. Módulo 18 profundizará en bases y consultas, 20 en autorización.

En una arquitectura propia autorizada, una revisión de settings no sensibles (listen_addresses, port, ssl) puede hacerse en sesión de laboratorio ya establecida, sin recopilar datos de producción. El anexo de referencia documenta sintaxis no ejecutada. No se conecta PostgreSQL aquí. No se configuran pg_hba, roles o RLS. El laboratorio 13-L probó SQLite de aula, que no es sustituto de Postgres.

## 4. Almacenamiento, backups y RAG

Objetos en almacenamiento pueden estar detrás de API pública administrada, pero su acceso efectivo depende de red, IAM, política de objeto y autenticación. Inventariar bucket/colección/índice por ID privado, cifrado y retención como metadata; no enumerar objetos reales ni contenidos. Copia de backup también tiene permisos y datos; su existencia no prueba recuperación. En RAG, corpus, embeddings, índice vectorial, fuentes y conectores son activos; permisos deben ligarse a tenant y documento, y recuperación/generación respetar acceso. No inferir por puerto de Qdrant, Redis o BD que usuarios acceden a datos. El curso no evalúa Deepquery ni Firmatraza.

## 5. Revisión periódica

Expiración de excepciones de servicio, rotación de identidad, bloqueo de roles retirados, conciliación con dueños. Un recurso retirado debe tener evidencia de revocación y retención. No ejecutar revocación automática en una evaluación sin autorización. Solicitar aprobación de cambio, probar caso positivo y negativo y conservar evidencia. Si los permisos no se pueden observar, marcar desconocidos, no dar aprobados.

**Práctica:** [Laboratorio L](laboratorios/L-identidades.md). Compara O-A, A-O, intersección; cambia cobertura parcial. **Fuentes:** R207–R208, R223. [Siguiente](14-software.md).
