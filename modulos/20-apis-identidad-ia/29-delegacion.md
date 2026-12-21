# 20.29 — Delegación entre servicios y OAuth Token Exchange

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L23-delegacion.md) · [Código](codigo/delegacion.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### El problema del deputy

Un agente de recuperación llama a un servicio de índice con autoridad de aplicación y petición de Ana. Si usa credencial privilegiada global y toma tenant del argumento no confiable, se convierte en intermediario que ejecuta más de lo permitido. Distingue subject (sujeto original) y actor (servicio que opera). Delegación permite accionar por cuenta de otro bajo autoridad delimitada; impersonación representa sujeto desde perspectiva de receptor según perfil, no son siempre equivalentes. RFC 8693 define token exchange y claims actor bajo perfil; no significa que todo token se pueda intercambiar o ampliar.

El emisor analiza token de sujeto, actor/cliente, recurso/audiencia solicitada, scopes y política. El token de salida debe ser adecuado al RS y no exceder autoridad concedida en el modelo de atenuación de aula. El RS verifica nuevo perfil y estado local. No reenviar token del portal a índice si aud portal-api. No confiar en tenant, actor o scope enviados por LLM/cuerpo. Si no hay soporte de token exchange, usar identidad de servicio limitada y contexto autenticado/vinculado de negocio; no inventar un token no verificable. En servicios de background, job contiene identidad original y propósito, se revalida en ejecución; un acceso que era válido al encolar puede ser revocado.

Ejemplo c original: sub u1, actor portal, tenant A, audiencia portal-api, scopes rag:read/doc:edit, exp 100. Solicitamos para retriever audiencia rag-index, permitidos rag:read, pedido ambos, exp 200. Salida scopes rag:read, exp 100, tenant A, actor retriever. Otro tenant o audiencia no permitida deniega. Delegacion.py no crea token firmado ni consulta AS, sólo expresión de atenuación e identidad. No implementar Token Exchange desde ese dataclass.

### Auditoría

Registra cadena de actor/sujeto, cliente/tenant, recurso, acción, concesión correlacionada sin token y decisión. Política prohíbe otorgar nuevos permisos por encadenar servicios. Validar que logs o traces no transportan access token ni contenido de documentos. Un usuario baja a t=50: el servicio recibe job en t=51 y debe verificar revocación/versión y no generar resultado con autoridad antigua.

**Pregunta:** ¿por qué el RS no debe asumir actor=subject? Actor de servicio y persona tienen responsabilidades distintas; atribuir todo a Ana oculta origen de acto técnico.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L23-delegacion.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R420, R399, R417 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
