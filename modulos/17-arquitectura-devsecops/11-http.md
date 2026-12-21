# 17.11 — Contrato HTTP y cabeceras defensivas verificadas localmente

[Índice](README.md) · [Laboratorio K](laboratorios/K-http.md)

**Objetivo:** observar una respuesta HTTP real y comprobar el contrato sin desplegar un servicio.

Las decisiones de arquitectura deben producir observaciones verificables. Un encabezado escrito en un ejemplo de configuración no demuestra que llega al cliente: puede ser retirado, duplicado o cambiado por mecanismos intermedios. El laboratorio usa el servidor HTTP estándar de Python únicamente dentro de una VM o entorno aislado propio, ligado a 127.0.0.1 con puerto efímero decidido por el SO; el cliente del mismo programa ejecuta tres GET secuenciales fijos, con timeouts y cierre. No hay destino configurable ni petición a terceros. No sustituirlo por un servidor publicado; no es un framework seguro de producción.

| Ruta | Resultado | Cuerpo |
|---|---|---|
| /salud | 200 | estado ok |
| /resumen | 200 | id y estado del DTO público |
| /ausente | 404 | error genérico |

Se verifica Content-Type: application/json, Content-Length exacto sobre bytes, Cache-Control: no-store, X-Content-Type-Options: nosniff y CSP con default-src 'none', frame-ancestors 'none', base-uri 'none'. No se emite Strict-Transport-Security porque este ejemplo usa HTTP sin TLS. HSTS es un mecanismo de navegador para transporte seguro; se decide y verifica separadamente en HTTPS y en el alcance de dominios correcto. No usar una prueba HTTP como demostración de HSTS o TLS.

## Qué hace cada cabecera

Content-Type describe representación; nosniff pide al navegador no inferir ciertos tipos alternativos en contextos protegidos. no-store dirige a cachés a no almacenar la respuesta, pero comprobar el valor no demuestra que todos los intermediarios y clientes se comportan correctamente. CSP describe restricciones de carga y encuadre de recursos en agentes compatibles; la política del ejemplo es muy restrictiva para JSON, no es apropiada tal cual en una web que necesite scripts, estilos o imágenes. Diseñar CSP según recursos, directivas y mecanismo de reporte, y comprobar efectos. No reemplaza validación ni codificación de salida.

El error de recurso ausente entrega estructura genérica; no se exponen detalles del registro. Los tests comprueban también el cuerpo exacto y los estados de tres rutas. No se hacen pruebas de navegador, HSTS, CORS real, TLS, autenticación, peticiones POST, tráfico concurrente o resistencia a carga. Las cabeceras estándar no certifican seguridad de la aplicación. El servidor conserva Server/Date de aula y no pretende garantizar minimización de todos los metadatos HTTP.

**Actividad:** ejecuta el programa local sin modificar rutas o destino. Observa por qué el endpoint resumen no incluye cuerpo, longitud se comprueba en bytes y la ausencia de HSTS es intencional. Identifica qué observación exigirías en un gateway HTTPS de laboratorio posteriormente. Referencias R265, R268, R285.
