# 20.13 — Authorization Code + PKCE de extremo a extremo

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L13-pkce.md) · [Código](codigo/pkce.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Vínculo de transacción

Cliente genera verifier aleatorio de 43–128 caracteres permitidos y challenge BASE64URL(SHA256(verifier)) sin padding (S256); envía challenge en solicitud de autorización, guarda verifier en contexto controlado. AS liga code, cliente, redirect y challenge. En canje recibe verifier y recomputa hash. Verifier es específico de flujo, no secreto global ni dato loggable.

```mermaid
sequenceDiagram
 participant U as Navegador
 participant C as Cliente
 participant A as AS
 participant R as API
 C->>C: state, verifier y nonce OIDC
 C->>U: Redirección de autorización
 U->>A: client_id, redirect, challenge, state
 A->>U: Autenticación y autorización
 A-->>U: code y state
 U->>C: Callback
 C->>C: Correlación de transacción
 C->>A: Canje code y verifier
 A-->>C: Tokens de perfil
 C->>R: Access token
 R->>R: Validación y permisos
```

State liga callback a contexto iniciado, protege contra confusión/CSRF; PKCE liga canje al verifier; nonce OIDC liga declaración a transacción. No intercambiables. URI exacta registrada, excepciones específicas (ciertos puertos loopback nativos) no son comodín. Registra estado de flujo con id, issuer, cliente, redirect, verifier, nonce, tiempos y vínculo sesión inicial. Callback válido cambia estado atómicamente; error invalida/reinicia según procedimiento. Códigos/param sensibles fuera de logs/referrer.

PKCE.py usa S256 real y vector público RFC 7636 apéndice B en test. 32 bytes SHA256 se representan con 43 caracteres base64url sin padding. Verifier distinto no valida. Flujo comprueba issuer, redirect y state, consumo secuencial. No HTTP, IdP, TLS, browser ni cookies. En staging comprobar múltiples pestañas, callback repetido, issuer incorrecto, error de canje, expiración y fallo de red. Usuario no debe copiar ejemplos de implicit/ROPC obsoletos. En backend RP mantenido/BFF se conserva contexto del lado servidor.

**Pregunta:** code válido pero state de otra pestaña no se canjea. Correlación de sesión y emisor debe coincidir.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L13-pkce.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R399, R400, R402 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
