# Lección 14 — Logs Nginx, reverse proxy, latencia upstream y rutas normalizadas

[Índice](README.md) · [Anterior](13-fim.md) · [Siguiente](15-postgres.md)

## Desarrollo técnico

Proxy vista cliente→servidor, status HTTP, duración total, bytes y aguas arriba. request_time mide procesamiento observado Nginx. Upstream distintos campos y reintentos pueden ser listas, no número. Lenta puede ser cliente, TLS, cola, upstream, DB, paginación. JSON de aula route=/query,status=504,request_time=.9,upstream_time=.8 →5xx,900ms total y 800ms upstream; resta 100 sólo ilustrativa, no separa overhead exacto en reintentos/streams. Parser exige ruta predefinida y tiempo no negativo, upstream opcional. Es contrato normalizado, no log_format nativo. En real variables tiempos strings, pueden "-" y varios valores; escape=json y transformar explícito. No registrar request_uri ni headers por defecto. X-Forwarded-For sólo confianza en saltos conocidos, no identidad.

502/504 compara error log autorizado, health upstream, conexiones, recursos, queue DB y trazas. Pico 5xx no DDoS por sí. 401/403 analiza identidad y autorización; 429 rate limits. Panel denominador, volumen, percentiles, código clase y fault domain. No alerta por request ni IDs sensibles en labels. Prueba NaN, ruta cruda, upstream ausente.

## Práctica y evidencia

- [Laboratorio 12: nginx](laboratorios/12-nginx.md) · [Código](codigo/nginx.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R704, R696 en el [catálogo de fuentes](../../docs/referencias.md).
