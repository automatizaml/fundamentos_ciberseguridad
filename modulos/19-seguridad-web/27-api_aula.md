# 19.27 — Laboratorio FastAPI real en memoria: contratos HTTP y pruebas negativas

[Índice](README.md) · [Laboratorio 27](laboratorios/L27-api_aula.md) · [Código](codigo/api_aula.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

La teoría debe verificarse en una capa de aplicación real sin depender de sistemas de trabajo. El taller usa FastAPI 0.141.1, Starlette 1.6.0, HTTPX 0.28.1 y Python 3.12.16 que estaban instalados. ASGITransport de HTTPX invoca directamente aplicación ASGI en memoria, pasando mensajes de solicitud/respuesta; no hay socket, TLS, DNS, browser ni despliegue. Los dominios lab.test son identificadores del transporte interno; ningún request sale a internet. No se ejecuta uvicorn ni se abre puerto. Se construye app nueva por ejecución y se usan 14 solicitudes fijas: ninguna URL configurable.

La app de aula tiene tres rutas: GET documento por tenant/id, POST cambiar título y GET descarga. X-Aula-Actor es un marcador de identidad preautenticada de fixture; **jamás es un mecanismo aceptable de autenticación productiva**. Los tokens se generan en memoria por sesión A/B y no se publican. POST exige método, origin exacto, Fetch-Site permitido, Content-Type application/json exacto y token de fixture válido; después obtiene autorización de recurso y acción. Lee mensajes ASGI por streaming con presupuesto acumulado de 512 bytes. Decodifica UTF-8, JSON con object_pairs_hook que rechaza duplicados, y contrato de propiedades estricto. El cambio se conserva en diccionario local, no DB; contexto nuevo en otra ejecución. Respuestas de lectura proyectan campos permitidos, headers de seguridad se añaden mediante middleware y descarga tiene sus headers propios.

La prueba usa base URL del portal para POST same-origin y requests OPTIONS de origen portal al host API de fixture mediante el mismo transporte ASGI para comprobar middleware CORS. El navegador no participa. No se prueba igualdad de cookies, sesiones, CSP ni variaciones de normalización por proxy. CORS es real de Starlette, pero su resultado se observa como status/headers del servidor. Un preflight permitido no concede autorización en mutación.

| Solicitud de fixture | Estado observado | Propiedad |
|---|---:|---|
| GET A/1 por Ana | 200 | Recurso propio |
| GET B/1 por Ana | 404 | Ámbito ajeno |
| POST sin token | 403 | Intención |
| POST origen no permitido | 403 | Política de origen |
| POST propiedad extra | 422 | Contrato de propiedades |
| POST JSON con clave repetida | 422 | Interpretación inequívoca |
| POST cuerpo >512 | 413 | Presupuesto |
| GET A/1 después de rechazos | 200 | Título original intacto |
| POST válido | 200 | Nuevo título |
| GET A/1 después | 200 | Cambió sólo lo permitido |
| GET B/1 por Bea | 200 | B intacto |
| GET descarga A/1 | 200 | Attachment |
| OPTIONS origen permitido | 200 | Cabeceras CORS |
| OPTIONS origen ajeno | 400 | Sin ACAO de ese origen |

El nuevo título "Informe <Q1> & cierre" se devuelve como JSON: la API no lo convierte a HTML. El cliente debe aplicar contrato de DOM/salida; el mismo valor ya se probó en HTMLParser/Node. La suite exige que todos los estados y campos coincidan, que B conserve título, que respuesta incluya tres claves, que el cambio no ocurra tras errores y que cabeceras correspondan. No prueba autenticación, base, estado persistente, atomicidad concurrente, anti-abuso real, CSP, parser multipart ni TLS. Es una integración real del framework dentro de un alcance estrecho. Las versiones registradas son las observadas; no se instalaron ni se cambió el ambiente.

**Ejercicio:** ejecutar sólo el script api_aula.py y test_asgi.py, revisar la función crear_app y mapear cada status a frontera. Diseñar integración productiva en tu entorno de staging propio reemplazando la identidad ficticia, no desplegar el fixture.

## Referencias

R342, R343, R347, R350, R357; consultar [fuentes primarias](../../docs/referencias.md).
