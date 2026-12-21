# 20.15 — OpenID Connect: ID token, nonce, claims y login

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L15-oidc.md) · [Código](codigo/oidc.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Identidad encima de OAuth

OIDC añade protocolo de identidad al solicitar scope openid. ID token es declaración de autenticación dirigida al RP (aud=client_id); access token se dirige al RS. No utilizar ID token como access token. JWT firmado no es válido para cualquier uso. UserInfo, si se usa, recibe access token y sub devuelto debe corresponder al ID token. Claims base: iss, sub, aud, exp, iat; nonce si se pidió; auth_time cuando requerido (max_age). Si aud múltiple aplicar validación azp requerida por especificación/perfil. acr/amr según acuerdo de proveedor; no inferir MFA del literal arbitrario. at_hash/c_hash se comprueban cuando el flujo/perfil lo exige.

Orden: configura issuer/client_id confiables; selecciona clave permitida y alg según perfil; verifica firma, issuer exacto, audiencia, tiempos, requeridos; nonce/correlación; auth_time/acr/amr si acción exige; vincula (iss,sub) a usuario local y verifica tenant/cuenta; crea sesión RP independiente. No confiar en header de token para decidir nueva fuente de claves. Un token base64url es legible; JWE cifrado es estándar distinto. No incluir datos de nómina o ACL enorme.

### Práctica de perfil deliberadamente estrecho

Emisor RSA efímero produce ID token con aud portal-client, typ JWT, nonce y auth_time. Verificador exige perfil una audiencia, nonce y tiempos; access token at+jwt no pasa. La decisión de typ es un perfil de aula, no requisito universal de todos los IdPs. No discovery, consentimiento, redirects, sesión de proveedor, at_hash/c_hash ni UserInfo reales. No construir IdP propio a partir de esto; integrar uno mantenido. En staging verificar metadata, JWKS, nonce, retorno, sesión y vínculo local. OIDC no da permiso de objeto y no otorga firma jurídica.

**Pregunta:** ID token exp vigente con auth_time antiguo no satisface automáticamente step-up. Emisión reciente y autenticación reciente no equivalen.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L15-oidc.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R397, R398, R404 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
