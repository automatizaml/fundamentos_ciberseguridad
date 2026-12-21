# 17.09 — Contexto de identidad, multitenancy y trabajos asíncronos

[Índice](README.md) · [Laboratorio I](laboratorios/I-contexto.md)

**Objetivo:** comprobar la continuidad del ámbito cuando una solicitud origina trabajo en otro proceso.

Una API recibe identidad a través de un mecanismo autenticado y determina recursos autorizados. Si coloca en cola una tarea, debe decidir qué autoridad se conserva, cómo se protege el mensaje y quién puede procesarlo. Los workers suelen tener acceso de servicio a la base, al índice o al almacenamiento; sus privilegios pueden superar a los del usuario. Un worker no debe actuar como un sustituto con autoridad ilimitada. Para cada acción se exige un ámbito, recurso y propósito definidos, no solo una identidad técnica.

contexto.py usa tres identidades estáticas de aula, dos tenants con documentos homónimos y una acción resumir. crear valida actor activo, tenant declarado igual al de su identidad, acción permitida y existencia del par (tenant,recurso). Produce una Tarea con actor, tenant, recurso y acción. verificar vuelve a consultar un diccionario de identidades conocido por el modelo, incluido estado activo y permisos vigentes. La tarea es un objeto inmutable en memoria, no un mensaje autenticado. T-1 es un id simbólico fijo; no sirve para deduplicación de producción.

| Contexto | Resultado |
|---|---|
| AUTOR-A, A/D-1, resumir | válido |
| AUTOR-A, B/D-1 | rechazado |
| AUTOR-A, A/D-2 | rechazado; solo existe B/D-2 |
| BAJA-A, A/D-1 | rechazado |
| tarea antes válida, actor revocado | no ejecutar |

Una identidad real necesita un mecanismo fiable e independiente de los datos del cliente: sesión, autenticación de servicio, claims verificados, contexto de organización resuelto por el servidor. La vigencia de autoridad depende de requisitos; algunas tareas de larga duración pueden ser delegaciones explícitas con duración, no una réplica ilimitada de acceso humano. Modelar expiración, privilegios y cancelación de manera explícita. El aula verifica atributos, no autenticidad, integridad criptográfica ni comunicación cola-worker.

## Contexto y RAG

Para un RAG, una tarea de extracción o resumen no debe leer todos los documentos del tenant porque la cuenta técnica de almacenamiento tenga ese acceso. Mantener referencias a recurso, versión y permisos, además de verificar resultados, cachés, citas y borrado de índices derivados. Si un agente invoca una herramienta, la autorización de la herramienta y del recurso se comprueba en su punto de ejecución. El resultado de un modelo de IA no puede ser la fuente de autorización de otra acción. No se introduce IA ni llamadas externas en el programa.

Al avanzar a PostgreSQL, RLS ofrece políticas por fila; deben verificarse los roles, propiedad de tablas, privilegios que pueden saltarse RLS y conexión/pool. El contexto de tenant modelado en Python no demuestra RLS activa; módulo 18 realizará pruebas específicas. No se configuran bases reales aquí.

**Actividad:** crea una tarea autorizada y cambia el estado activo de su actor en un diccionario de aula. Comprueba la decisión posterior y escribe qué se necesitaría para autenticar un mensaje real. Referencias R257, R266, R283.
