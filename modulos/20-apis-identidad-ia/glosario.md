# Glosario — identidad, API y agentes

[Índice](README.md)

| Término | Definición operacional |
|---|---|
| AAL | Nivel de garantía de autenticación en marco aplicable, no simple flag MFA. |
| ABAC | Decisión basada en atributos. |
| ACL | Relaciones/lista de permiso sobre recurso. |
| Access token | Credencial acotada para RS; no ID token ni usuario universal. |
| Actor / subject | Quien actúa / sujeto representado. |
| AMR / ACR | Métodos / clase de autenticación según acuerdo OIDC. |
| AS / OP | Servidor de autorización / proveedor OpenID. |
| ASGI | Interfaz de app asíncrona Python, in-process no prueba red. |
| auth_time / iat | Momento de autenticación / de emisión. |
| Audience | Receptor previsto en perfil de credencial. |
| Bearer | Token usable por portador, salvo controles adicionales. |
| BFF | Backend for Frontend; custodia tokens y expone sesión/rutas acotadas. |
| BOLA/BOPLA/BFLA | Autorización rota por objeto, propiedades y función. |
| Challenge | Reto fresco vinculado a ceremonia. |
| Client credentials | Grant para autoridad propia de cliente confidencial. |
| Client_id | Identificador de aplicación, no secreto. |
| Code | Artefacto breve para canje; no access token. |
| CSRF | Mutación no intencionada con credenciales ambientales. |
| DPoP | Prueba de posesión de clave de aplicación según RFC 9449. |
| DTO | Contrato explícito de campos, no persistencia automática. |
| Exp / nbf | Vigencia máxima / mínima. |
| Federación | Confianza pactada en aserciones de proveedor. |
| HMAC | MAC con clave, no cifrado ni anti-replay por sí. |
| HOTP/TOTP | OTP por contador / tiempo basado en HMAC. |
| ID token | Aserción OIDC de autenticación para RP. |
| Idempotencia | Repetición con igual efecto intencionado según contrato. |
| IdP | Proveedor de identidad. |
| Introspección | Consulta autorizada de estado de token. |
| Issuer | Emisor de credencial que debe coincidir con confianza configurada. |
| JML | Joiner-mover-leaver, ciclo de pertenencia. |
| JOSE | Familia JSON Object Signing and Encryption. |
| JTI | Identificador JWT, sin anti-replay automático. |
| JWK/JWKS | Clave JSON / conjunto de claves. |
| JWS/JWE | Firma/MAC / cifrado JOSE según formato. |
| JWT | Conjunto de claims en perfil JOSE; legible si sólo firmado. |
| KDF | Derivación de claves/verificadores con costo parametrizado. |
| KMS | Gestión de material criptográfico y acceso a operaciones. |
| MFA | Autenticación multifactor, calidad depende de factores/proceso. |
| MCP | Protocolo de contexto/herramientas; no autoridad implícita. |
| mTLS | TLS mutual con autenticación por certificado en canal. |
| Nonce | Reto/valor de correlación único según protocolo. |
| OAuth | Marco de autorización delegada, no por sí autenticación. |
| OIDC | Capa de identidad encima de OAuth. |
| PAR | Pushed Authorization Requests, canal directo de parámetros. |
| Passkey | Credencial WebAuthn basada en clave, device-bound o sincronizada según perfil. |
| PDP/PEP | Punto de decisión / aplicación de política. |
| Pepper | Secreto separado del verificador, con política de rotación. |
| PKCE | Vínculo de canje de code a verifier. |
| Prompt injection | Datos/instrucciones no confiables influyen en modelo; no sustituir seguridad externa. |
| RAG | Recuperación aumentada por generación. |
| RBAC | Roles y permisos. |
| ReBAC | Autorización basada en relaciones. |
| Refresh token | Credencial para renovación bajo concesión, no RS. |
| RP / RS | Relying party / resource server. |
| RP ID | Identificador de relying party WebAuthn, ligado a dominio. |
| RLS | Política de filas en DB; requiere motor/roles reales. |
| Salt | Valor aleatorio público por verificador. |
| SCIM | Esquema/protocolo de gestión de identidades/grupos. |
| Scope | Autoridad concedida para API según perfil, no ACL universal. |
| Sender-constrained | Token ligado a prueba de posesión. |
| State | Correlación de transacción OAuth. |
| Step-up | Autenticación adicional/fresca requerida por acción. |
| Tenant | Ámbito de cliente; identidad confiable no campo editable. |
| TOCTOU | Brecha entre comprobación y uso. |
| Tool call | Propuesta de función, no ejecución autorizada automáticamente. |
| UP/UV | Presencia/verificación de usuario WebAuthn. |
| Webhook | Evento asíncrono de integración, autenticidad y deduplicación. |
