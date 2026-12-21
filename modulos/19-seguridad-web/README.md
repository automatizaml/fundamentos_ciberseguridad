# Módulo 19 — Seguridad web: XSS, CSRF, SSRF, archivos y control de acceso

[Curso](../../README.md) · [Programa](../../docs/programa.md) · [Anterior: seguridad de bases de datos](../18-seguridad-bases-datos/README.md)

**Versión 0.19 · 21 de diciembre de 2026 · disponible para revisión.**

Este módulo estudia por qué una petición válida puede ser peligrosa y cómo construir invariantes verificables a través del navegador, el backend, la persistencia y el procesamiento de documentos. Continúa la arquitectura del módulo 17 y el aislamiento de datos del 18. El caso transversal es un portal documental SaaS ficticio con tenants A y B, una API, un servicio de procesamiento, almacenamiento privado y una interfaz que consume datos RAG. Los ejemplos no se conectan a Firmatraza, Deepquery ni a otros servicios reales.

## Resultados de aprendizaje

Al finalizar podrás:

- Rastrear bytes desde una entrada no confiable hasta el parser adecuado, y escoger una codificación o API de construcción segura para ese contexto.
- Explicar origen frente a sitio, SOP, CSP, cookies, CSRF, CORS y Fetch Metadata; verificar las diferencias con evidencia de navegador en un entorno autorizado.
- Diseñar una política de egreso que controle autoridad de destino, DNS, transporte, redirecciones y respuesta sin confundir una comprobación previa con una garantía de conexión.
- Diseñar un ciclo de vida documental: ingreso acotado, claves internas, cuarentena, clasificación, análisis, promoción por identidad de bytes, descarga autorizada y revocación.
- Aplicar autorización por función, objeto, propiedad y tenant, y demostrar ausencia de modificación o filtración mediante pruebas negativas y positivas.
- Diseñar sesiones, capacidades temporales, cabeceras, cuotas, logs y pruebas de liberación reproducibles con las limitaciones explícitas de cada evidencia.
- Conectar estos controles con una arquitectura FastAPI, Next.js, PostgreSQL y servicios RAG sin convertir los modelos de aula en configuración de producción.

## Método de estudio

1. Lee cada lección y dibuja la frontera de confianza y el invariante.
2. Ejecuta el laboratorio correspondiente; predice el resultado antes de leerlo.
3. Repite el caso permitido y el denegado; compara estado y evidencia, no solamente códigos HTTP.
4. Registra la restricción del ensayo y el criterio de aceptación en las plantillas.
5. Resuelve la evaluación sin mirar las soluciones. Completa el integrador; los controles pendientes requieren pruebas adicionales en staging propio.

Requisitos: módulos 4, 6, 10, 11, 16, 17 y 18; Python 3.12 de referencia (biblioteca estándar salvo prácticas ASGI) y Node 24 para JavaScript. Los ejercicios 27–28 requieren FastAPI, HTTPX, Starlette y Pydantic compatibles. No arrancar la API de aula como servicio ni cambiar sus identidades de fixture por usuarios reales: el encabezado de actor es un sustituto de autenticación, no un control de autenticación.

## Lecciones

1. [Modelo de seguridad del navegador: origen, sitio y fronteras](01-origen.md)
2. [XSS: parser HTML, codificación contextual y límites de una prueba](02-html.md)
3. [JavaScript, DOM, fuentes y sumideros: prevención en frontend](03-dom.md)
4. [Navegación segura, redirecciones y validación de destinos](04-enlaces.md)
5. [HTML enriquecido, Markdown, sanitización y contenido RAG](05-rico.md)
6. [Content Security Policy: directivas, nonce, hashes y rollout](06-csp.md)
7. [Cookies, sesión, SameSite, Secure, HttpOnly y atributos](07-cookies.md)
8. [CSRF: intención autenticada, tokens y separación de sesión](08-csrf.md)
9. [Métodos HTTP, Origin, Fetch Metadata y control de petición mutadora](09-peticion.md)
10. [CORS: preflight, credenciales, cache y límites de autorización](10-cors.md)
11. [SSRF: autoridad de egreso, resolución y política de destino](11-egress.md)
12. [Clientes HTTP de egreso: redirecciones, credenciales, presupuesto y respuesta](12-salida.md)
13. [Seguridad de cargas: multipart, tamaño, tipo y validación por parser](13-carga.md)
14. [Nombres, rutas, traversal y almacenamiento de objetos por tenant](14-almacen.md)
15. [Contenedores ZIP, presupuestos de descompresión y extracción segura](15-archivo_zip.md)
16. [Cuarentena, antivirus, CDR y promoción por identidad de bytes](16-cuarentena.md)
17. [Control de acceso por objeto: IDOR, BOLA, ACL y multitenancy](17-acceso.md)
18. [Autorización por función y propiedad: mass assignment, DTO y schemas](18-propiedades.md)
19. [Descargas seguras, Content-Disposition, vistas previas y aislamiento](19-descarga.md)
20. [Caches, revocación, CDN, URL y separación de autoridad](20-cache.md)
21. [Capacidades, enlaces temporales, expiración y consumo único](21-enlace_temporal.md)
22. [postMessage, iframes y comunicación entre ventanas](22-mensajes.md)
23. [Clickjacking y cabeceras: enmarcado, referrer, aislamiento y políticas](23-cabeceras.md)
24. [Disponibilidad y abuso de recursos: tamaño, cuota, rate limit, tiempo](24-limites.md)
25. [Seguridad de agentes RAG: datos no confiables, herramientas, permisos](25-rag.md)
26. [Auditoría de seguridad web, logs, evidencia y privacidad](26-auditoria.md)
27. [Laboratorio FastAPI real en memoria: contratos HTTP y pruebas negativas](27-api_aula.md)
28. [Proyecto integrador: defensa en profundidad del portal documental](28-integrador.md)
29. [Profundización documental: PDF, XML, imágenes, Office y vista previa](29-formatos.md)
30. [Aplicación a FastAPI, Next.js y VPS: plan de revisión y aceptación](30-adopcion.md)

## Laboratorios

1. [Laboratorio 01 — Modelo de seguridad del navegador: origen, sitio y fronteras](laboratorios/L01-origen.md)
2. [Laboratorio 02 — XSS: parser HTML, codificación contextual y límites de una prueba](laboratorios/L02-html_seguro.md)
3. [Laboratorio 03 — JavaScript, DOM, fuentes y sumideros: prevención en frontend](laboratorios/L03-dom.md)
4. [Laboratorio 04 — Navegación segura, redirecciones y validación de destinos](laboratorios/L04-enlaces.md)
5. [Laboratorio 05 — HTML enriquecido, Markdown, sanitización y contenido RAG](laboratorios/L05-rico.md)
6. [Laboratorio 06 — Content Security Policy: directivas, nonce, hashes y rollout](laboratorios/L06-csp.md)
7. [Laboratorio 07 — Cookies, sesión, SameSite, Secure, HttpOnly y atributos](laboratorios/L07-cookies.md)
8. [Laboratorio 08 — CSRF: intención autenticada, tokens y separación de sesión](laboratorios/L08-csrf.md)
9. [Laboratorio 09 — Métodos HTTP, Origin, Fetch Metadata y control de petición mutadora](laboratorios/L09-peticion.md)
10. [Laboratorio 10 — CORS: preflight, credenciales, cache y límites de autorización](laboratorios/L10-cors.md)
11. [Laboratorio 11 — SSRF: autoridad de egreso, resolución y política de destino](laboratorios/L11-egress.md)
12. [Laboratorio 12 — Clientes HTTP de egreso: redirecciones, credenciales, presupuesto y respuesta](laboratorios/L12-salida.md)
13. [Laboratorio 13 — Seguridad de cargas: multipart, tamaño, tipo y validación por parser](laboratorios/L13-carga.md)
14. [Laboratorio 14 — Nombres, rutas, traversal y almacenamiento de objetos por tenant](laboratorios/L14-almacen.md)
15. [Laboratorio 15 — Contenedores ZIP, presupuestos de descompresión y extracción segura](laboratorios/L15-archivo_zip.md)
16. [Laboratorio 16 — Cuarentena, antivirus, CDR y promoción por identidad de bytes](laboratorios/L16-cuarentena.md)
17. [Laboratorio 17 — Control de acceso por objeto: IDOR, BOLA, ACL y multitenancy](laboratorios/L17-acceso.md)
18. [Laboratorio 18 — Autorización por función y propiedad: mass assignment, DTO y schemas](laboratorios/L18-propiedades.md)
19. [Laboratorio 19 — Descargas seguras, Content-Disposition, vistas previas y aislamiento](laboratorios/L19-descarga.md)
20. [Laboratorio 20 — Caches, revocación, CDN, URL y separación de autoridad](laboratorios/L20-cache.md)
21. [Laboratorio 21 — Capacidades, enlaces temporales, expiración y consumo único](laboratorios/L21-enlace_temporal.md)
22. [Laboratorio 22 — postMessage, iframes y comunicación entre ventanas](laboratorios/L22-mensajes.md)
23. [Laboratorio 23 — Clickjacking y cabeceras: enmarcado, referrer, aislamiento y políticas](laboratorios/L23-cabeceras.md)
24. [Laboratorio 24 — Disponibilidad y abuso de recursos: tamaño, cuota, rate limit, tiempo](laboratorios/L24-limites.md)
25. [Laboratorio 25 — Seguridad de agentes RAG: datos no confiables, herramientas, permisos](laboratorios/L25-rag.md)
26. [Laboratorio 26 — Auditoría de seguridad web, logs, evidencia y privacidad](laboratorios/L26-auditoria.md)
27. [Laboratorio 27 — Laboratorio FastAPI real en memoria: contratos HTTP y pruebas negativas](laboratorios/L27-api_aula.md)
28. [Laboratorio 28 — Proyecto integrador: defensa en profundidad del portal documental](laboratorios/L28-integrador.md)

## Anexos y recursos

- [A — 128 comandos ejecutados: programas y regresión](anexos/A-comandos.md)
- [B — 66 oráculos y consultas específicas ejecutados](anexos/B-oraculos.md)
- [C — Referencias de herramientas y plataforma](anexos/C-plataformas.md)
- [D — Protocolo de verificación en navegador](anexos/D-navegador.md)
- [E — Recetas de diagnóstico](anexos/E-recetas.md)
- [Plantillas reutilizables](plantillas/README.md)
- [Fixtures](fixtures/README.md)
- [Evaluación](evaluacion.md) · [Soluciones razonadas](soluciones.md) · [Glosario](glosario.md)
- [Registro de pruebas y limitaciones](registro-pruebas.md) · [Referencias R326–R376](../../docs/referencias.md)

## Ejecución local

Desde la raíz de este módulo, en un entorno de aula:

```bash
python3 -B -m unittest discover -s tests -v
node --test frontend/dom.test.mjs
python3 -B codigo/api_aula.py
python3 -B codigo/integrador.py
```

Se verificaron 178 métodos Python y 9 pruebas Node; tres métodos de matriz comprueban 95 subcasos (no se suman al total). ASGI real en memoria, 14 solicitudes HTTPX con destinos ficticios y sin conexión externa. El integrador pasa 14/20 controles locales, con seis NO_EJECUTADO; gate PENDIENTE. No se probó un navegador real, TLS/DNS de egreso, antivirus/CDR, autenticación real, almacenamiento de producción ni bases de datos o servicios RAG reales. El resultado no certifica seguridad de una aplicación desplegada.

**Siguiente:** [Módulo 20 — APIs, autenticación y autorización, sesiones e IA](../20-apis-identidad-ia/README.md).
