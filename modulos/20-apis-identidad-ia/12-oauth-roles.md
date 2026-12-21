# 20.12 — OAuth 2.0: roles, grants, clientes y scopes

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L12-scopes.md) · [Código](codigo/scopes.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Modelo de delegación

OAuth 2.0 resuelve cómo un cliente recibe autorización acotada para API, no autentica usuario por sí solo. RFC 6749 define resource owner, client, authorization server y resource server. Cliente confidencial puede custodiar credencial; SPA/móvil son públicos, recursos entregados al dispositivo no guardan secreto de cliente confiable. Client_id identifica app, no contraseña.

Authorization Code + PKCE es flujo central de cliente interactivo moderno según BCP RFC 9700. Usuario se autentica con AS según política; cliente recibe código, canjea token; RS valida perfil y permiso. Client credentials es cliente confidencial con autoridad propia, no simula humano. Device authorization atiende dispositivos limitados con interacción; no password grant/ROPC, evitar implicit conforme BCP. Verificar perfil/soporte antes de migrar.

| Artefacto | Trayecto | Propósito |
|---|---|---|
| client_id | Cliente-AS | Identificador de aplicación |
| code | AS-cliente por retorno | Canje breve/acotado |
| access token | AS-cliente-RS | Autoridad API |
| refresh token | AS-cliente | Renovar concesión |
| ID token OIDC | OP-RP | Declaración de autenticación |
| client secret | Cliente confidencial-AS | Autenticación de app |

Scope expresa privilegios concedidos para API, rol es permiso organizacional. Concesión efectiva interseca permitido al cliente, solicitado, consentido/política, y aplicable al rol. Aunque contenga doc:read, verificar tenant/ACL. No comodín por prefijo ni asumir mismo texto en otras audiencias. Catálogo pequeño pero preciso, gobernado por responsabilidad. Scopes.py concede doc:read aunque fueron pedidos doc:edit y doc:admin: cliente/consentimiento/rol restringen. No AS real. Un permiso de buscador no debe dar acceso universal al corpus.

**Pregunta:** ¿por qué una SPA no es confidencial con client_secret en variable de build? Se distribuye al navegador y puede ser observado. Usar cliente público con PKCE o patrón BFF según arquitectura.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L12-scopes.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R399, R400, R401 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
