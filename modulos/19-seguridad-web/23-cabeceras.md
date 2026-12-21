# 19.23 — Clickjacking y cabeceras: enmarcado, referrer, aislamiento y políticas

[Índice](README.md) · [Laboratorio 23](laboratorios/L23-cabeceras.md) · [Código](codigo/cabeceras.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

Una aplicación puede presentar una interfaz válida pero dentro de un contexto visual controlado por otro documento. Clickjacking se relaciona con inducir una interacción que el usuario no interpreta correctamente; protege tanto marco como ceremonia de acción crítica. CSP frame-ancestors restringe orígenes que pueden embeber el documento, X-Frame-Options DENY/SAMEORIGIN complementa según compatibilidad; no confiar en una política aplicada sólo al formulario de login, pues las páginas sensibles incluyen firma, cambio de correo, permiso y dashboard. Frame-ancestors no es frame-src: una directiva controla embeddings entrantes y otra los frames que carga la página. No permitir marcos genéricos para simplificar integración. Si negocio exige embedding, definir orígenes concretos y controles de interacción y de autorización.

| Cabecera | Finalidad | Límite |
|---|---|---|
| Content-Security-Policy | Restringe ejecución/cargas y embedding según directivas | No sanitiza ni autentica |
| X-Frame-Options | Restringe framing en clientes compatibles | No evita toda manipulación UI |
| X-Content-Type-Options | Reduce MIME sniffing en contextos aplicables | No valida contenido |
| Referrer-Policy | Limita información de navegación enviada como referrer | No elimina logs/URLs |
| Permissions-Policy | Restringe ciertas APIs/capacidades | No protege todas las acciones |
| Cache-Control | Política de almacenamiento de respuesta | No sustituye ACL |
| Strict-Transport-Security | Política HTTPS en contexto seguro y cliente compatible | No prueba certificado ni autorización |

COOP/COEP/CORP son mecanismos de aislamiento/recursos con objetivos específicos; no equivalen a CORS. COOP puede separar grupos de contexto y afectar integraciones de ventanas, COEP condiciona cargas de recursos y CORP expresa una política de recurso para ciertas cargas cross-origin. Verificar compatibilidad con OAuth, visor y componentes; no aplicar un conjunto de headers por copia sin comprender efectos. HSTS sólo en despliegue HTTPS correctamente configurado y con estrategia de subdominios/preload, evitando cambios irreversibles sin plan; el taller no establece HSTS porque no hay transporte real.

El modelo cabeceras.py exige valores exactos del portal de aula: CSP estática, nosniff, no-referrer, DENY, no-store y permisos cámara/micrófono/geolocalización deshabilitados. No son una baseline universal; headers varían según ruta/representación. La API ASGI añade esas cabeceras si la ruta no define una más específica, conserva private,no-store en descarga. Middleware CORS puede responder preflight sin pasar por middleware interno de headers; el ejemplo verifica JSON/descarga, no afirma cobertura universal en errores o proxy. Revisar respuesta efectiva por ruta y status desde borde de staging autorizado; CSP report-only no es enforcement y header observado no acredita efecto.

**Práctica:** compara configuración declarada con lista de headers de respuesta ASGI. Luego diseña una política separada para visor aislado y otro para portal. Define qué necesita cargar y qué debe prohibirse. No probar framing contra servicios ajenos ni aplicar HSTS real desde la práctica.

## Referencias

R335, R336, R362, R369; consultar [fuentes primarias](../../docs/referencias.md).
