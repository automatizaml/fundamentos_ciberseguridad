# 20.42 — Laboratorio ASGI FastAPI: JWT real y autorización extremo a extremo en memoria

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L03-api_aula.md) · [Código](codigo/api_aula.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Qué se ejecuta realmente

FastAPI y Starlette construyen API ASGI. HTTPX ASGITransport invoca aplicación sin abrir socket, red o TLS. Emisor RSA efímero creado por el propio proceso firma access tokens; la API valida PyJWT, busca principal de fixture, contrasta tenant/versión, scope y recurso, y proyecta campos. No existe endpoint de login ni emisión HTTP, no se conecta IdP, no se arranca Uvicorn ni se despliegan claves. El emisor es fixture que permite probar criptografía y ruta. Testea status y estado de negocio, no navegador. Identidad A/B ficticia, no base real.

| Caso en orden | Estado | Oráculo |
|---|---:|---|
| Sin credencial | 401 | No permiso |
| Otra audiencia | 401 | No usar claims |
| Leer A | 200 | Título/estado A |
| Leer B desde A | 404 | No información B |
| Editar B desde A | 404 | B intacto |
| Editar A sólo read | 404 | A intacto |
| Editar firmado | 404 | Sin mutación |
| Campo tenant adicional | 422 | DTO estricto |
| Cuerpo >512 | 413 | No procesamiento de DTO |
| Editar A válido | 200 | Nuevo título |
| Leer A | 200 | Informe A |
| Leer B como B | 200 | Contrato B |
| RAG sin scope | 403 | No fragmentos |
| RAG A | 200 | a1 |
| RAG B | 200 | b1 |
| Baja A | 401 | No acceso tras versión |

### Rastrear la ejecución

construir crea app y estado in-memory. auth exige un Authorization, Bearer y perfil exacto; consulta principal local (no confianza en claim rol), deniega si baja/tenant/versión. permiso usa regla politica y evento de decisión. body limita streaming, exige JSON y rechaza claves duplicadas. editar comprueba lista exacta titulo y revalida permiso tras lectura antes de mutar sin await. rag verifica scope, longitud y recupera prefiltrados. Middleware no-store en respuestas. La función demostrar crea tokens efímeros, usa ASGITransport cliente con base ficticia y recorre 16 solicitudes fijas. Snapshots contienen sólo estados y títulos sintéticos. Audit count 14 decisiones, no 14 acciones exitosas.

### Límites y adopción

El token emisor es local y no simula autenticación humana. No valida todo RFC 9068, no browser/cookies/CORS, red/TLS, IdP, DB, RLS, vector store, concurrencia distribuida, logging persistente o KMS. El API no se debe desplegar. Para aplicación real integrar IdP verificado y librería, DB transaccional con roles, MFA step-up, cache/revocación, rate/budgets, pruebas de proxy/TLS y staging. Verificar mutations antes/después y efectos de cola, no sólo status.

**Pregunta:** ¿la prueba ASGI con JWT evita confusión de audiencia en el perfil probado? Sí para caso observado. No demuestra correcta configuración del issuer o keys en despliegue, ni autenticación real.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L03-api_aula.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R410, R432, R433 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
