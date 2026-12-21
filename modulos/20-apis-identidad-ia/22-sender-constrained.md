# 20.22 — Sender-constrained tokens: mTLS, DPoP y proof-of-possession

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L21-sender_modelo.md) · [Código](codigo/sender_modelo.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### De portador a vínculo de llave

Token ligado a clave exige prueba de posesión además de vigencia y alcance. RFC 8705 usa mTLS para autenticación de clientes y access tokens enlazados a certificado cliente; RS comprueba vínculo con certificado presentado en canal TLS según perfil. Si TLS termina en proxy, backend debe poder confiar en identidad de canal y verificar información transmitida por proxy de confianza, no certificado declarado en header público. La revocación de certificado, rotación, cadena y política de transporte son parte de diseño. No sustituye autorización sobre recursos.

DPoP RFC 9449 emplea JWT de proof firmado por clave del cliente por solicitud; se liga a método (htm), URI (htu según reglas de especificación), iat, jti y, en petición a RS con DPoP access token, ath hash del token; nonce de servidor cuando se requiere. El AS liga token mediante cnf/jkt y el RS valida thumbprint de clave, firma, perfil del proof, htm/htu, tiempos, jti y ath. No copiar "URL full" sin respetar reglas de normalización de la especificación; proxy debe reconstruir URI confiable. El nonce y anti-replay requieren política y estado distribuidos. Un proof no es ID token; no aceptar por otra audiencia o finalidad. DPoP limita uso del token sin la llave; no evita abuso si proceso y llave están comprometidos.

| Elección | Cuándo evaluar | Complejidad |
|---|---|---|
| Bearer | Acceso corto/acotado bajo TLS | Protección y revocación |
| mTLS | Servicios confidenciales y canal certificado | PKI, terminación TLS, rotación |
| DPoP | Perfil con llave por cliente y proof | Biblioteca, URI, nonce, replay |

El modelo sender_modelo.py recibe thumbprint ya verificado hipotéticamente, método, destino fijo y jti. Deniega llave diferente, acepta uno, deniega reuso. NO implementa JWT DPoP, ath, certificados, TLS ni verificación criptográfica de proof; enseña que vínculo y replay son condiciones independientes. No use script para aceptar proof real. En staging propio, integrar librería/IdP compatible y probar cliente válido y distinto, método/URI, token ajeno, nonce, cambios de proxy y rotación de certificado/llave.

**Pregunta:** una firma proof válida con otra clave no basta: el RS debe compararla con clave ligada al access token y validar contexto de la solicitud.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L21-sender_modelo.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R414, R415, R401 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
