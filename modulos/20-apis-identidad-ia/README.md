# Módulo 20 — Seguridad de APIs, autenticación, autorización, sesiones e inteligencia artificial

[Curso](../../README.md) · [Programa](../../docs/programa.md) · [Anterior: seguridad web](../19-seguridad-web/README.md)

**Versión 0.20 · 21 de diciembre de 2026 · disponible para revisión.** Unidad estratégica ampliada: 54 lecciones, 36 laboratorios y programas, casos longitudinales, regresión y evaluación.

El módulo profundiza en capas complementarias de seguridad de SaaS multitenant: autenticación de personas y servicios, sesión y ciclo de vida, OAuth/OIDC/JWT, autorización por función/propiedad/objeto, ejecución transaccional, recuperación segura de documentos RAG y límites de agentes. Caso transversal: portal documental y RAG ficticios (tenants A/B). Se utiliza como referencia el stack FastAPI, Next.js, PostgreSQL, Docker/VPS; no se conecta ni vulnera aplicaciones reales.

## Objetivos medibles

- Separar sujeto, actor, cliente, emisor, RS, autenticación y autorización; diseñar inventario de identidad y JML.
- Explicar y comparar KDF, salt, recuperación, TOTP, WebAuthn, sesión, step-up, vigencia y revocación; verificar límites del fixture.
- Rastrear Authorization Code + PKCE, state, nonce, OAuth 2.0/OIDC y perfil JWT; probar firma, emisor, audiencia, tiempos y rotación/reuso.
- Decidir entre tokens opacos/JWT, bearer/sender-bound, BFF/cliente público, servicio y delegación; diseñar permisos y custodia de claves.
- Construir política RBAC/ABAC/ReBAC, autorización por recurso/tenant y DTO; verificar versiones, rollback, concurrencia y efecto.
- Modelar pipeline RAG con ACL pre-ranking, citas, cache y memoria, tool calling y aprobación por autoridad fuera del LLM; presupuesto y aislamiento.
- Preparar gate de verificación y plan de transición con evidencias diferenciadas: modelo, biblioteca, motor, ASGI y staging.

## Ruta pedagógica

- Bloque I — identidad y autenticación (01–11): concepto, KDF, MFA, passkeys, recuperación, sesión y federación.
- Bloque II — protocolos y credenciales (12–24, 44–45, 53): OAuth, PKCE, OIDC, JOSE, introspección, refresh, sender-binding, API keys, device y revocación.
- Bloque III — autorización y transacciones (25–32, 49–52): políticas, recursos, BFF, delegación, webhooks, idempotencia, JML y pruebas reales de SQLite.
- Bloque IV — seguridad IA/RAG (33–40, 46–47): prefiltrado, cache, prompt injection, herramientas, aprobación, MCP y presupuestos.
- Bloque V — evaluación/operación (41–43, 48, 54): observabilidad, ASGI, proyecto integrador y adopción.

Prerrequisitos: módulos 04, 06, 10, 11, 12, 16, 17, 18 y 19. Para estudiar una lección, predice respuesta/estado, ejecuta el código y añade un negativo sobre fixture. No desplegar la API ni convertir ejemplos en IdP. Usar CPython 3.12 en entorno de aprendizaje; los programas de biblioteca real emplean cryptography y PyJWT, API/gate emplean FastAPI, HTTPX, Starlette y Pydantic. Versiones exactas en registro. No se instala software ni se conectan servicios; si faltan dependencias, estudiar teoría y preparar entorno propio con paquetes mantenidos y verificados.

## Lecciones (54)

1. [Identidad digital, sujeto, actor y autoridad](01-identidad.md)
2. [Taxonomía OWASP API y fronteras de confianza](02-amenazas.md)
3. [HTTP, REST, contratos y códigos de estado](03-contratos-api.md)
4. [Contraseñas, salt, pepper y KDF de memoria](04-passwords.md)
5. [Login, cuotas y resistencia a enumeración](05-login.md)
6. [MFA, HOTP y TOTP: mecanismo y ventanas de tiempo](06-mfa-totp.md)
7. [Recuperación de cuenta, altas, códigos y break-glass](07-recuperacion.md)
8. [WebAuthn y passkeys: challenge, firma, origen y RP ID](08-webauthn.md)
9. [Sesiones opacas, rotación y expiración](09-sesiones.md)
10. [Step-up, auth_time y autenticación fresca para firma](10-stepup.md)
11. [Federación, SSO, cuenta local y vínculos](11-federacion.md)
12. [OAuth 2.0: roles, grants, clientes y scopes](12-oauth-roles.md)
13. [Authorization Code + PKCE de extremo a extremo](13-pkce.md)
14. [Canje único, redirect exacto, mix-up y PAR](14-canje.md)
15. [OpenID Connect: ID token, nonce, claims y login](15-oidc.md)
16. [Discovery, metadatos, JWKS y rotación](16-discovery.md)
17. [JWT, JOSE, base64url, JWS y JWE](17-jwt-estructura.md)
18. [Pipeline de validación JWT, tipos, reloj y errores](18-jwt-validacion.md)
19. [Tokens opacos, introspección y estado de revocación](19-opacos.md)
20. [Refresh tokens, familias, rotación y detección de reuso](20-refresh.md)
21. [Bearer, almacenamiento y protección de tokens en tránsito](21-bearer.md)
22. [Sender-constrained tokens: mTLS, DPoP y proof-of-possession](22-sender-constrained.md)
23. [Identidad de servicios y client credentials](23-client-credentials.md)
24. [API keys: alta, hashing, rotación y revocación](24-api-keys.md)
25. [RBAC, ABAC, ReBAC y separación de deberes](25-rbac-abac.md)
26. [Multitenancy, autorización de objeto, RLS y pertenencia](26-multitenancy.md)
27. [Autorización por acción, transición, campo y DTO](27-recurso-propiedad.md)
28. [Backend for Frontend, sesión de navegador y Next.js](28-bff.md)
29. [Delegación entre servicios y OAuth Token Exchange](29-delegacion.md)
30. [Webhooks, consumidores externos, HMAC y replay](30-webhooks.md)
31. [Idempotencia, concurrencia y efectos de negocio](31-idempotencia.md)
32. [Aprovisionamiento JML, SCIM y revocación en cadena](32-provision.md)
33. [Arquitectura RAG segura: corpus, índice, búsqueda y generación](33-rag-arquitectura.md)
34. [Permisos RAG: prefiltrado, chunks, citas y reranking](34-rag-acl.md)
35. [Caché, memoria conversacional y revocación de contexto](35-rag-cache.md)
36. [Prompt injection: separar instrucciones, datos y decisión de negocio](36-prompt-injection.md)
37. [Tool calling: schemas, PEP/PDP y autoridad efectiva](37-tool-policy.md)
38. [Human-in-the-loop, acciones sensibles y preview vinculada](38-aprobacion.md)
39. [MCP y conectores: identidad delegada, autorización y confianza](39-mcp.md)
40. [Límites de agentes, disponibilidad y Denial of Wallet](40-do-w.md)
41. [Auditoría de identidad, trazabilidad y detección defensiva](41-observabilidad.md)
42. [Laboratorio ASGI FastAPI: JWT real y autorización extremo a extremo en memoria](42-asgi.md)
43. [Proyecto integrador, criterios de liberación y evidencia](43-gate.md)
44. [Device flow, aplicaciones móviles y clientes públicos](44-device-flow.md)
45. [Revocación, logout OIDC y cálculo del SLA de baja](45-revocacion.md)
46. [Caso Firmatraza: identidad de firmante, rol documental, acto y evidencia](46-firma-flujo.md)
47. [Caso Deepquery: ingestion, retrieval por usuario, chat y herramientas](47-deepquery.md)
48. [Adopción técnica en FastAPI, Next.js, PostgreSQL, Docker y VPS](48-arquitectura-operacional.md)
49. [Profundización: refresh concurrente y familia revocada](49-refresh-concurrencia.md)
50. [Profundización: autorización atómica y control de versión SQL](50-autz-cas.md)
51. [Profundización: consumir aprobación y registrar efecto en una transacción](51-aprobacion-transaccion.md)
52. [Inventario de APIs, versionado, scopes y contratos de clientes](52-api-inventario.md)
53. [Custodia de claves, secretos, rotación y mínimos privilegios](53-secretos.md)
54. [Plan de estudio aplicado, controles de aceptación y casos de regresión](54-verificacion-arquitectura.md)

## Laboratorios (36)

1. [Identidad, tenant y baja](laboratorios/L01-identidad.md)
2. [RBAC, ABAC y objeto](laboratorios/L02-politica.md)
3. [FastAPI ASGI: credencial y recurso](laboratorios/L03-api_aula.md)
4. [KDF scrypt y verificador](laboratorios/L04-passwords.md)
5. [Cuota temporal por sujeto](laboratorios/L05-cuotas.md)
6. [TOTP, vector público y reuso](laboratorios/L06-totp.md)
7. [Consumo de recuperación](laboratorios/L07-recuperacion.md)
8. [Firma de reto ECDSA, no WebAuthn](laboratorios/L08-passkey_modelo.md)
9. [Rotación e inactividad](laboratorios/L09-sesion.md)
10. [Frescura y tipo de método](laboratorios/L10-stepup.md)
11. [Vínculo issuer/sub](laboratorios/L11-identidad_federada.md)
12. [Intersección de scopes](laboratorios/L12-scopes.md)
13. [PKCE S256, state y nonce](laboratorios/L13-pkce.md)
14. [Canje y consumo de código](laboratorios/L14-codigo_oauth.md)
15. [ID token y nonce](laboratorios/L15-oidc.md)
16. [Anillo de claves y solapamiento](laboratorios/L16-jwks.md)
17. [JWT RS256 y validación de perfil](laboratorios/L17-jwt_seguro.md)
18. [Contrato de introspección](laboratorios/L18-introspeccion.md)
19. [Rotación y rollback SQLite](laboratorios/L19-refresh.md)
20. [Sesión BFF y CSRF](laboratorios/L20-bff.md)
21. [Vínculo a llave y contexto](laboratorios/L21-sender_modelo.md)
22. [Llave de integración y revocación](laboratorios/L22-api_keys.md)
23. [Atenuación de autoridad](laboratorios/L23-delegacion.md)
24. [HMAC de evento y replay](laboratorios/L24-webhook.md)
25. [Clave idempotente y efecto](laboratorios/L25-idempotencia.md)
26. [Ciclo de cuenta y revocación](laboratorios/L26-provision.md)
27. [Recuperación autorizada antes de ranking](laboratorios/L27-rag_acl.md)
28. [Clave de cache por contexto](laboratorios/L28-rag_cache.md)
29. [Schema y autorización de tool](laboratorios/L29-herramientas.md)
30. [Aprobación humana de intención](laboratorios/L30-aprobacion.md)
31. [Presupuesto de run](laboratorios/L31-limites_agente.md)
32. [Evento mínimo](laboratorios/L32-auditoria.md)
33. [Gate 26/38 y expediente](laboratorios/L33-integrador.md)
34. [Carrera de refresh en dos conexiones](laboratorios/L34-concurrencia_refresh.md)
35. [UPDATE condicionado y versión](laboratorios/L35-autoridad_sqlite.md)
36. [Consumo y efecto transaccional](laboratorios/L36-aprobacion_sqlite.md)

## Anexos y recursos

- [A — 72 comandos ejecutados de programas y regresión](anexos/A-comandos.md)
- [B — 197 oráculos de pruebas ejecutados individualmente](anexos/B-oraculos.md)
- [C — 70 referencias de plataforma no ejecutadas](anexos/C-plataformas.md)
- [D — 43 controles de staging pendientes de ejecución](anexos/D-staging.md)
- [E — 75 recetas de diagnóstico](anexos/E-recetas.md)
- [F — ocho talleres longitudinales resueltos](anexos/F-casos-resueltos.md)
- [18 plantillas](plantillas/README.md) · [Fixtures](fixtures/README.md)
- [Evaluación](evaluacion.md) · [Soluciones](soluciones.md) · [Glosario](glosario.md)
- [Registro de pruebas](registro-pruebas.md) · [59 referencias R377–R435](../../docs/referencias.md)

## Pruebas y alcance

~~~bash
python3 -B -m unittest discover -s tests -v
python3 -B codigo/api_aula.py
python3 -B codigo/concurrencia_refresh.py
python3 -B codigo/autoridad_sqlite.py
python3 -B codigo/aprobacion_sqlite.py
python3 -B codigo/integrador.py
~~~

**197 pruebas aprobadas, 36 subcasos en dos matrices (no se suman), 269 comandos ejecutados**, además de 70 referencias no ejecutadas. RSA/ECDSA/scrypt/HMAC reales, PKCE y TOTP con vectores públicos; SQLite real local con rollback y dos conexiones de refresh concurrentes; API FastAPI/HTTPX ASGI en memoria, 16 solicitudes con firma JWT real y oráculos de efecto/tenant/RAG. No autenticación humana real, IdP OAuth/OIDC, navegador, WebAuthn, Redis, PG/RLS, vector store, LLM, MCP, KMS ni despliegue. Los modelos no son código productivo. Gate 26/38 PASA_LOCAL y 12 NO_EJECUTADO: PENDIENTE. Consultar registro.

**Siguiente unidad:** [módulo 21 — Hardening Linux, SSH, sudo, systemd y auditoría](../21-hardening-linux/README.md).
