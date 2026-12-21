# Registro de pruebas — Módulo 20

[Índice](README.md) · Fecha editorial 21-12-2026.

## Entorno verificado

CPython 3.12.16, SQLite 3.55.0, cryptography 50.0.0, PyJWT 2.13.0, FastAPI 0.141.1, HTTPX 0.28.1, Starlette 1.6.0, Pydantic 2.13.4. No se instalaron dependencias. Todas las prácticas son locales; no se abrieron sockets, no se conectaron IdP, MCP, navegador, PostgreSQL, Redis, LLM, KMS ni servicios externos. SQLite en memoria excepto dos conexiones a archivo temporal privado y desechable para refresh concurrente. Secretos efímeros no publicados. El perfil de scrypt es de aula; Argon2id se describe, no se ejecutó.

## Ejecución

~~~bash
python3 -B -m unittest discover -s tests -v
python3 -B codigo/api_aula.py
python3 -B codigo/concurrencia_refresh.py
python3 -B codigo/autoridad_sqlite.py
python3 -B codigo/aprobacion_sqlite.py
python3 -B codigo/integrador.py
~~~

- 197 métodos de prueba, 197 aprobados, cero fallos/error/saltos. Se repitieron **individualmente los mismos 197** mediante comandos del anexo B, sin incrementar cantidad de pruebas únicas. Dos métodos de matriz recorren 36 subcasos (24 políticas, 12 RAG); no se cuentan como métodos adicionales.
- 36 programas, 36 laboratorios. Anexo A 72 comandos ejecutados (36 demostraciones + 36 filtros de suite); B 197 comandos individuales ejecutados; total 269. No sumamos multiplicidades de ejecución. C 70 referencias no ejecutadas, D 43 verificaciones staging no ejecutadas, E 75 recetas, F 8 talleres longitudinales. 18 plantillas.
- Vectores públicos: PKCE RFC 7636 apéndice B, S256 esperado E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM; TOTP RFC 6238 SHA1 tiempo 59, resultado truncado a seis 287082. No credenciales reales. Scrypt, HMAC y firma ECDSA/RSA reales con claves efímeras. Passkey-modelo NO WebAuthn; ID token perfil de aula NO proveedor OIDC.
- API ASGI real FastAPI/HTTPX en memoria, sin servidor, sockets, TLS o navegador. 16 solicitudes, estados 401,401,200,404,404,404,404,422,413,200,200,200,403,200,200,401. Antes de edición permitida estado intacto; A cambia a Informe A, B conserva Contrato B; RAG devuelve a1, b1 por tenant; cache no-store; 14 eventos de decisión de política, no 14 efectos exitosos. Baja A deniega. El emisor RSA se invoca sólo por fixture, sin login/IdP.
- SQLite refresh: cliente incorrecto INVALIDO, ROTADO, reuso REUSO, familia/sucesor INVALIDO; test de trigger aborta la inserción y deja usado=0. Dos hilos y conexiones propias: estados ordenados REUSO/ROTADO, familia revocada, sucesor INVALIDO, dos filas. Orden de hilos no determinado. SQLite autoridad: A id1 pasa a v2 A-v2; A firmado y B id1 intactos. Aprobación: args/versión/permiso no válidos false; una aprobación válida y un efecto; replay false; trigger rollback restaura usado=0.
- Integrador: 26 PASA_LOCAL, 12 NO_EJECUTADO, total 38. Gate PENDIENTE. Local incluye modelos declarativos y operaciones reales de biblioteca/framework/motor, sin extrapolar a despliegue. Instantáneas en [fixtures](fixtures/README.md).

## Pendientes explícitos

| Control | Evidencia exigida |
|---|---|
| idp_oidc | Proveedor real, discovery, callback, nonce, PKCE, login y logout |
| browser_bff | Next/browser, cookie CSRF, sesiones y cache |
| webauthn_real | Ceremony auténtica y autenticador |
| mfa_provision_real | Alta/cambio/recuperación de factores y cuenta |
| sender_binding_real | DPoP/mTLS real con SDK, canal y replay |
| redis_concurrencia | Estado de sesiones/cuotas, failover y atomicidad |
| postgres_rls | RLS/roles/pool motor real y transacciones |
| vector_store | Filtro previo, metadata/ACL, revocación y citas |
| llm_real | Contexto de IA y autorización de acciones |
| egreso_mcp | Conector autorizado, metadata/AS y política de red |
| kms_rotacion | Custodia y rotación de llaves en gestor real |
| observabilidad_staging | Logs mínimos, decisión/commit, alertas y revocación medidos |

No se certifica seguridad productiva o conformidad jurídica, ASVS, NIST ni OAuth/OIDC completo. El módulo no se ha evaluado contra Firmatraza, Deepquery, Odoo ni otros sistemas reales. La API de aula no se debe publicar como servicio; no representa una implementación desplegable de IdP.
