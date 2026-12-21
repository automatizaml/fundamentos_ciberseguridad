# 20.35 — Caché, memoria conversacional y revocación de contexto

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L28-rag_cache.md) · [Código](codigo/rag_cache.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Memoria y caché como datos sensibles

Cache de resultados, respuestas LLM, embeddings, conversaciones y checkpoints son derivados de datos de cliente. Una clave que contiene sólo pregunta normalizada ("contrato") puede devolver respuesta de otro tenant o persona del mismo tenant. Incluir tenant, sujeto/autoridad estable, versión de permisos, corpus/modelo/índice y consulta/param relevantes; no almacenar raw sensitive en claves/logs si se puede usar digest con política apropiada. Hash de consulta de baja entropía puede permitir inferencias si se expone; no equivale a anonimización. La caché también necesita ACL y TTL, cifrado/reposo y limpieza. Una clave con tenant no reemplaza autorización del acceso a la cache.

Rag_cache.py calcula SHA-256 de un JSON con tenant, sujeto, version, corpus y consulta. Igual contexto reproduce digest; tenant, sujeto o versión diferente cambian. No garantiza seguridad de todos los inputs, backends, colisiones/memoria ni revalidación. No incluye modelo, parámetros, fuente/versión de documentos individuales: ampliar contrato según política. Si una respuesta combina documentos de distintas ACL, su sensibilidad es al menos la intersección de permisos de fuentes; al revocar uno, invalidar o reconstruir. No reutilizar conversación de usuario previo en tenant nuevo; reinicia contexto de autoridad y verifica retrieval cada turno.

### Revocación y ciclo de memoria

Al baja o cambio rol t0, incrementa versión de permisos, invalida sesión/refresh y caches asociados, cancela o revalida jobs, desactiva acceso a checkpoints. En workers long-running, autoridad puede cambiar entre recuperación y respuesta; revalidación antes de generación/egreso y antes de citas. Si documento cambia, corpus_version o invalidación granular; si el motor es eventualmente consistente, definir ventana y conducta de seguridad durante transición. Una eliminación de vector no garantiza eliminación de copias, logs/backups; diseñar retención y restauración con política de privacidad. No incluir prompts de usuario o respuestas en logs por defecto.

### Caso de nómina y HR

Pregunta "¿cuánto gana el jefe?" depende de política por campo y propósito, aunque dos usuarios compartan tenant. No cache compartida sin una equivalencia de autoridad demostrada. Un chatbot que mantiene historial debe asociar conversación a identidad/finalidad y revocación, no por ID libre del cliente. Si baja la persona, no reutiliza historia en otro contexto. Prueba dos actores con consulta idéntica, versión después de revocar, corpus cambiado y salida no compartida. Mide hit rate sin relajar seguridad; la mejora de latencia no puede sacrificar aislamiento.

**Pregunta:** una cache key cambia cuando v incrementa. ¿Se borró dato viejo? No: invalida acceso por nueva clave bajo política, pero retención y borrado son tareas separadas.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L28-rag_cache.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R425, R426, R394 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
