# 10 · Reverse proxy, validación de origen y límites

Un reverse proxy puede absorber TLS, acotar tamaños y timeouts, distribuir tráfico y producir métricas. No convierte cualquier solicitud en autorizada. El Nginx candidato limita tamaño de cuerpo y tiempos de lectura, rechaza Host fuera del laboratorio, fija Host upstream, elimina encabezados forwarding del cliente y no publica /metrics. API Uvicorn en contenedor se configura sin confiar proxy headers; la prueba TLS local no usa Nginx.

Cuando se usa IP de cliente en rate limit, sólo confiar cabeceras insertadas por proxy conocido, sobreescritas a partir de conexión real. Con proxy encadenado/CDN, lista confiable explícita. En aula el límite Nginx se aplica a conexión edge, sin usar X-Forwarded-For. No inferir identidad desde IP.

La API valida tamaño agregado de headers y cuerpo ASGI, content-type JSON, codificación no comprimida y Content-Length coherente; esto no reemplaza límites de parser HTTP, slow client, timeouts y conexiones de borde. Los errores se reducen a códigos genéricos. Se devuelven no-store, nosniff y CSP restrictiva; una aplicación frontend requeriría CSP adaptada, cookies y CSRF. El proxy puede introducir errores que no pasan por middleware, verificar encabezados en todo status.

La configuración se revisa en [Nginx](infra/nginx/lab.conf). En staging ejecutar nginx -t dentro del contenedor de aula y probar condiciones de Host/TLS/cuerpo, ruta autorizada y métricas bloqueadas, sin usar destinos externos.
