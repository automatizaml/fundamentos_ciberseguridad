# 20.17 — JWT, JOSE, base64url, JWS y JWE

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L17-jwt_seguro.md) · [Código](codigo/jwt_seguro.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Bytes, no magia

JWT es formato de claims JSON. En JWS compacto hay tres segmentos separados por punto: base64url(header protegido), base64url(payload), base64url(firma). El signing input son los dos primeros segmentos unidos por punto, exactamente en su forma codificada. Cambiar bytes puede invalidar firma aunque JSON tenga el mismo significado lógico. En JWE compacto hay cinco segmentos propios del cifrado autenticado y gestión de claves. JWT puede estar firmado, cifrado o combinado según perfil; base64url no cifra. Un access token también puede ser opaco y no JWT.

En JOSE, header describe alg, kid, typ y eventualmente extensiones. Nunca tratar header sin verificar como autoridad. Para JWS RS256 usa RSA PKCS#1 v1.5 con SHA-256; PS256 usa RSA-PSS con SHA-256; ES256 ECDSA P-256 con SHA-256; HS256 HMAC. La selección de algoritmo es configuración del verificador/perfil, no una preferencia de quien envía bytes. No todos los algoritmos o tipos de llave se pueden intercambiar. La biblioteca conoce representación JOSE de firmas, no construir validación criptográfica manual. En JWT no deben viajar salarios, contraseña, tokens de refresh, documento completo o secretos; el receptor, intermediarios y logs pueden leer claims.

### Claims y significado

| Claim | Pregunta que responde | Límite |
|---|---|---|
| iss | ¿Qué emisor declara? | Igualdad exacta a emisor confiable |
| sub | ¿Qué sujeto? | Vínculo local con issuer |
| aud | ¿Para qué receptor? | Debe incluir audiencia según perfil |
| exp | ¿Hasta cuándo? | Rechazar en/tras exp, con tolerancia pactada |
| nbf | ¿Desde cuándo? | No validar antes |
| iat | ¿Cuándo emitido? | No es auth_time |
| jti | ¿Qué identificador de token? | No evita replay por sí mismo |
| scope | ¿Qué acciones de API? | No sustituye ACL/rol |
| tenant/ver | Contexto local de aula | Claims privados, convenio explícito |

NumericDate representa segundos desde epoch según JWT, no milisegundos arbitrarios. El valor requiere validación de tipos y coherencia. JWT puede tener aud string o array según estándar; cada perfil debe implementar sus reglas. RFC 9068 define perfil JWT access token con requisitos y typ at+jwt, entre otros. No asumir que cualquier IdP cumple ese perfil o que todos los JWT son access tokens.

### Práctica

Jwt_seguro.py emite claves y token efímeros; verifica con PyJWT. No imprime valor. Examina el contrato y prueba issuer, aud, exp, nbf, iat, tipo de scope, clave incorrecta, variante ID token. La suite valida biblioteca real; no es IdP, no acepta URLs/config externas ni despliega. El perfil de aula restringe audiencia única, tiempos enteros y max lifetime 120; no universal.

**Pregunta:** decodificar payload muestra claims; sólo firma validada y claims/estado/autorización permiten usarlo. No confundir lectura con confianza.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L17-jwt_seguro.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R407, R408, R409 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
