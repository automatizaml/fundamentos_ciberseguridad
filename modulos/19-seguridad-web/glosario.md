# Glosario — Seguridad web

[Índice](README.md)

| Término | Significado y distinción relevante |
|---|---|
| ACL | Lista o relación de permisos por recurso; no confundir con rol general. |
| ASGI | Interfaz Python entre servidor asíncrono y aplicación; transporte en memoria no incorpora red ni navegador. |
| BOLA | Autorización rota por objeto; el servidor no comprueba autoridad sobre el recurso solicitado. |
| BFLA | Autorización rota por función; rol/permiso de acción insuficiente. |
| BOPLA | Autorización rota a nivel de propiedades de objeto; incluye exposición o edición excesivas. |
| Capacidad | Credencial que concede autoridad acotada a una acción/recurso. |
| CDR | Reconstrucción y desarme de contenido, generando una representación permitida; no garantía universal de inocuidad. |
| Clickjacking | Inducir interacción con interfaz enmarcada o superpuesta sin intención del usuario. |
| CORS | Protocolo de headers que permite al navegador compartir determinada respuesta entre orígenes. |
| CSP | Política que limita recursos y otras capacidades del documento; defensa adicional, no sanitizador. |
| CSRF | Operación no intencionada ligada a credenciales que el navegador puede incluir automáticamente. |
| CSP nonce | Valor impredecible por respuesta para habilitar recursos concretos bajo una política. |
| DOM | Representación del documento en memoria; las APIs pueden crear texto o interpretar markup. |
| DTO | Estructura de entrada/salida explícita; no copia directa del modelo persistente. |
| Egreso | Conexiones desde la aplicación hacia otros destinos. |
| Fetch Metadata | Encabezados del navegador que describen contexto de petición; señal adicional para política. |
| HMAC | Código de autenticación de mensaje con clave; no cifrado, ni anti-replay automático. |
| HttpOnly | Atributo que limita acceso JavaScript a la cookie, no las solicitudes autenticadas derivadas. |
| IDOR | Referencia a objeto sin comprobación suficiente de autoridad; no se corrige sólo con IDs difíciles de adivinar. |
| Invariante | Condición que debe sostenerse antes/después de toda transición permitida. |
| Mass assignment | Copia indebida de propiedades recibidas hacia objeto de negocio o persistencia. |
| MIME | Tipo de contenido declarado o detectado; no certifica inocuidad de bytes. |
| Oráculo | Resultado esperado observable de una prueba positiva o negativa. |
| Origen | Tupla esquema, host, puerto para orígenes habituales; también existen orígenes opacos. |
| Path traversal | Acceso a una ruta fuera del límite previsto cuando datos influyen en su resolución. |
| Preflight | Solicitud OPTIONS producida por navegador en casos aplicables antes de otra solicitud CORS. |
| Quarantine | Estado privado de objeto antes de aceptación; no es disponibilidad. |
| RAG | Generación aumentada por recuperación de datos; autoridad no debe provenir del documento recuperado. |
| RLS | Políticas de filas de motor de datos; requiere verificar roles y contexto reales. |
| SameSite | Atributo de cookie relacionado con contexto de sitio, no con origen idéntico. |
| Sanitización | Transformar estructura según conjunto seguro y contexto; no sinónimo de escape. |
| SOP | Regla del navegador sobre interacción entre orígenes; no sustituye permisos servidor. |
| SSRF | El servidor realiza solicitudes cuya autoridad de destino no está adecuadamente restringida. |
| Sumidero | Lugar donde datos se interpretan o producen efectos (DOM, parser, transporte, persistencia). |
| TOCTOU | Distancia temporal entre comprobar condición y utilizar recurso; puede invalidar garantía. |
| Tenant | Ámbito de aislamiento lógico de cliente; no se acepta desde datos editables como identidad. |
| Vary | Header que expresa qué campos de petición afectan selección de respuesta cacheada. |
| XSS | Datos no confiables llegan a una interpretación activa de contenido/script en contexto de origen. |
| XXE | Procesamiento XML no restringido de entidades/referencias externas; controlar parser y egreso. |
| ZIP | Contenedor comprimido que exige límites de miembros, tamaños, nombres y lectura expandida. |
