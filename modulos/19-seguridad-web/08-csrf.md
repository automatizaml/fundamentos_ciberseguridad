# 19.08 — CSRF: intención autenticada, tokens y separación de sesión

[Índice](README.md) · [Laboratorio 08](laboratorios/L08-csrf.md) · [Código](codigo/csrf.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

Una petición mutadora puede ser legítimamente formada por un usuario autenticado y aun así no representar una acción que quiso realizar. CSRF se relaciona con credenciales ambientales: el navegador puede adjuntar una cookie a una petición cuya iniciativa no provino del flujo autorizado. No es necesario que el sitio iniciador pueda leer la respuesta para que una modificación tenga efecto. Una operación crítica, como enviar a firma o cambiar correo, requiere no sólo sesión y permiso de recurso, también contrato de intención de la petición.

Patrón sincronizador: el servidor genera un token impredecible asociado a una sesión y lo entrega a una interfaz autorizada; en una operación mutadora la interfaz devuelve el token, mediante un campo/header según diseño. El servidor verifica que el valor corresponde a la sesión autenticada, sin derivar sesión de un campo arbitrario. Token no se incluye en URL ni registros, y su ciclo de vida depende de login/logout y rotación. Comparar con primitiva apropiada para evitar comparaciones ingenuas; no es protección completa contra XSS, porque código ejecutado dentro del origen puede actuar con la sesión. Mantener una ruta segura para intercambio del token y evitar respuestas cacheadas compartidas.

Double-submit cookie es una familia distinta: un valor se presenta en cookie y en parámetro; implementaciones ingenuas pueden no vincularlo adecuadamente a sesión y contexto, por ello diseños firmados y ligados a sesión tienen propiedades diferentes. No reinventar un middleware de framework sin necesidad; preferir mecanismo probado y entender cómo se almacena, cuántas veces rota, cómo valida proxy y cómo maneja clientes no navegador. Un token CSRF no es token de autenticación, no es prueba criptográfica de firma y no habilita a usuario sobre otro recurso.

En csrf.py, se usan secrets.token_urlsafe(32) y hmac.compare_digest con valores ASCII de longitud compatible, para dos sesiones de fixture. Verifica propio, otra sesión, ausencia y revocado. Emitir de nuevo para la misma sesión reemplaza token anterior en este modelo. No se imprimen tokens, no se usa cookie real ni almacenamiento persistente. La comparación temporal no garantiza tiempo constante de todo endpoint; las comprobaciones previas y respuestas deben diseñarse con propósito. El caso de aplicación ASGI recibe token desde header y autoridad de identidad sintética; no equivale a integración segura de login.

| Control | Qué verifica | Qué no verifica |
|---|---|---|
| Sesión autenticada | Identidad y vigencia | Intención del acto ni ACL |
| Token por sesión | Valor ligado a flujo autorizado | Permiso de recurso o XSS |
| Origin/Fetch Metadata | Contexto declarado de navegador | Identidad del actor |
| RLS/ACL | Acceso a objeto/filas | Intención ni autenticidad del origen |

En Firmatraza, un token de formulario no es evidencia de consentimiento jurídico ni firma digital. La transición de negocio requiere versión exacta, identidad, propósito, confirmación y evento transaccional (módulo 18). En el laboratorio se verifica sólo defensa de petición.

## Referencias

R338, R339, R340; consultar [fuentes primarias](../../docs/referencias.md).
