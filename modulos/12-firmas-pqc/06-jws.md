# 06. JWS, firmas de mensajes y control de algoritmos

**Objetivo:** construir y verificar JWS compacto sobre bytes propios con protocolo acotado; distinguir JWS, JWT, JWE, credencial, formato y autorización. RFC 7515/7518/8037 y el registro JOSE (R173).

## 1. Estructura

Una firma digital desnuda requiere asociar pública, algoritmo y mensaje. JWS define una estructura que protege payload usando firma o MAC. La serialización compacta contiene tres segmentos ASCII separados por punto: BASE64URL(protected header) . BASE64URL(payload) . BASE64URL(signature), sin padding. Signing input son bytes ASCII de los dos primeros segmentos concatenados mediante punto, no toda la cadena de tres segmentos, no el JSON convertido arbitrariamente, ni payload sin encoding. JWS JSON serialization permite más firmas y headers protegidos/no protegidos bajo reglas específicas; el laboratorio implementa solo compacto, no extensiones de payload no codificado.

El protected header contiene parámetros como alg, kid y posibles extensiones. Que estén firmados protege su integridad después de seleccionar verificación, no convierte todo parámetro en instrucción confiable antes de verificar. kid es identificador de selección, no ancla de confianza. Un JWS que dice kid=otra-clave debe validarse contra configuración permitida del receptor, no descargar pública de URL suministrada por artefacto ni leer fichero arbitrario. El algoritmo esperado se selecciona según política y tipo de pública. No admitir alg=none en contexto que exige autenticación. Nunca interpretar clave pública asimétrica como secreto MAC. Si se usa algoritmo diferente produce invalidez o rechazo por política, no se cambia verificador para acomodarlo.

## 2. Perfil local

jws.py fija header {"alg":"Ed25519","kid":"aula-1"}, con Ed25519 de biblioteca. RFC 8037 usó el identificador polimórfico EdDSA; RFC 9864 (octubre de 2025) especifica identificadores completos Ed25519 y Ed448 y depreca EdDSA en JOSE. El perfil de aula exige Ed25519 y no acepta alias ni fallback. Comprueba compatibilidad de las bibliotecas reales y el registro JOSE. Verifica que header es exactamente perfil canónico de aula, que payload respeta contrato ASCII reducido, que hay exactamente tres segmentos y base64url canónico, y verifica signature sobre segmentos originales con pública ya recibida por parámetro confiable. No usa librerías web ni URL, no define claims JWT, roles, emisor o claves remotas.

Para header de 35 bytes, por ejemplo, un base64url sin padding ocupa ceil(35*8/6)=47 caracteres. Una firma Ed25519 de 64 bytes ocupa 86 sin padding. El contenido visible se decodifica sin clave; firma no ofrece cifrado. Poner datos confidenciales en JWS puede quedar expuesto en logs, URLs, correo, o almacenamiento. En un producto, protege transporte y datos en reposo, evita incluir secretos, y no uses registro íntegro de JWS como «debug» si contiene información personal.

## 3. JWT y autorización

JWT describe conjunto de claims y suele usar JWS o JWE. JWT firmado no prueba que el usuario todavía deba acceder; un receptor debe validar iss/aud/exp/nbf, política temporal y emisor, clave, algoritmo, propósito/tipo y permisos del recurso. Un token emitido para API A no debe valer para API B por coincidencia de pública. Una firma de un documento no es token de acceso. No reutilices clave de sesión para firmar documentos ni interpretes JWS sin semántica de contexto. El laboratorio no emite JWT ni sesiones ni peticiones de red.

El caso de negocio de un proveedor de firma electrónica puede requerir una webhook firmada desde tercero. Mecanismo correcto: protocolo acordado, firma sobre payload exacto y campos de propósito, validación de emisor/claves ancladas, ventana y nonce/ID, idempotencia transaccional, scopes y comprobación de estado del propio sistema. Verificar JWS no impide reenviar el mismo artefacto válido. Asociar idempotencia a tenant, operación, identidad y revisión, no solo header de solicitud. No procesar eventos antes de validación completa. Para un webhook con MAC, pública independiente no existe y gestión de secretos es distinta.

## 4. Categorías de fallos

| Caso | Capa | Decisión |
|---|---|---|
| Segmentos extra, base64 inválido | Sintaxis | Rechazar antes de criptografía |
| Header alg distinto o kid fuera de política | Perfil/selección | Rechazar, sin fallback |
| Payload modificado, firma anterior | Integridad | Rechazar |
| Firma válida con otra clave | Confianza | Rechazar |
| Firma válida de evento ya aplicado | Estado | Idempotencia/denegación de repetición |
| Firma válida tenant distinto | Autorización | Rechazar |

No tratar como igual un resultado indeterminado por indisponibilidad de clave y un fallo de firma; ambos deben quedar sin autorizar hasta resolver, pero son causas operativas distintas. Las API deberían devolver errores suficientemente claros al usuario legítimo sin detallar identificadores o datos internos a terceros. Preserva log estructurado con ID de evento, versión de validación, motivo y hora, nunca privada ni token.

**Práctica:** [F](laboratorios/F-jws.md). Genera JWS propio, altera header o payload de aula y verifica rechazo, cambia pública. No crear ni manipular tokens de terceros. Estudia que el perfil de laboratorio es deliberadamente restrictivo y no implementa JOSE general, JWT o rotación de claves. Consulta catálogos para expresiones de base64url.

Siguiente: [certificados para firma](07-pki-firmantes.md).
