# 20.21 — Bearer, almacenamiento y protección de tokens en tránsito

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L20-bff.md) · [Código](codigo/bff.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### La propiedad bearer

Bearer token concede autoridad al portador que lo presenta; no requiere prueba adicional de posesión de clave. TLS y validación de certificado protegen transporte entre endpoints, pero si el token aparece en log, URL, navegador o destino equivocado, otro contexto podría usarlo hasta revocación/expiración. Nunca incluir token en query string ni enviar a otros servicios por redirección. En header Authorization: Bearer según RFC 6750; no reenviar header globalmente a upstream no autorizado. El token está vinculado a audiencia y scope, no al lugar donde se guardó.

Almacenar token en SPA implica exposición bajo modelo de amenazas del navegador: localStorage accesible a JS del origen y persistente; sessionStorage acotada a pestaña/contexto pero accesible; memoria reduce persistencia, no mitiga script activo; cookie HttpOnly no accesible por JS pero credencial ambiental exige CSRF y reglas de navegador. No declarar una técnica universalmente segura; el BFF conserva tokens OAuth en backend y expone sesión opaca al navegador, pero BFF tiene autoridad y debe restringir rutas, CSRF y egreso. Cookie no es sinónimo de bearer OAuth; transporta sesión de RP bajo contrato.

### Límites de autoridad

Preferir access corto y audiencia de recurso; refresh sólo al AS. Datos de firma no van en token. No compartir tokens entre tenants o procesos, ni copiar desde DevTools. El servidor verifica credencial única, tipo y tamaño, respuesta 401 con WWW-Authenticate según protocolo, 403 si permiso insuficiente; el fixture usa 404 uniforme para objeto. Error no imprime Authorization. Al cruzar proxy, definir conservación de header sólo a upstream previsto; eliminar headers de identidad del exterior, identidad interna de canal autenticado, no asumir VPN como identidad. Logs/telemetría redactan header y query; un log de depuración puede convertirse en almacén de secretos.

Bff.py modela sesión opaca y comprobación de token CSRF de sesión/origen antes de extender idle. No emite cookie, no HTTP ni canje real. Token CSRF no es access token ni credencial de usuario. Prueba positivo, origen distinto, token vacío y versión incorrecta. En navegador staging verificar cookie y flujo legítimo y denegado del módulo 19. Para una aplicación móvil/CLI emplear mecanismos propios del sistema operativo y biblioteca OAuth, nunca hardcodear client secret en cliente público.

**Pregunta:** un token bearer cifrado en almacenamiento local puede quedar accesible para el proceso que necesita descifrarlo. La amenaza de ejecución no autorizada dentro del proceso sigue existiendo; reduce autoridad y vida.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L20-bff.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R401, R394, R413 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
