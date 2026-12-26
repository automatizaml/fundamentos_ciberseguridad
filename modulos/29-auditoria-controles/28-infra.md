# 28. Auditoría de VPS Linux, Docker y red

[Índice](README.md)

**Objetivo: planificar verificación por capa.**

## Desarrollo

Para VPS: inventario/versiones, unidad de servicio, usuario runtime, derechos de escritura, SSH y cuentas cloud; Nginx proxy y TLS según M11; exposición desde inventario autorizado, no escanear. Confirmar estado firewall mediante evidencia de configuración y pruebas benignas propias ya autorizadas; no cambiar reglas. Docker: digest, usuario runtime, mounts mínimos, no socket privilegiado, secrets, compatibilidad y dependencia. Verificar versiones y logs de aula, no leer configuraciones privadas. 

Diseñar matriz control / esperado / examinar / probar / evidencia / negativo. Ejemplo runtime no root: examine Compose y usuario de imagen/runtime conocido; test en contenedor de aula verifica UID y escritura sólo en ruta dada, no prueba toda fuga. Si versión difiere, documentación de M22. TLS: revisar certificado de fixture/política, hostname/fecha, prueba nativa de servidor loopback si autorizada en módulo 11, no conectarse a dominios reales. 

Un único comando que lista status no demuestra control; registrar fuente, scope y versión. Gate con faltante NO_EJECUTADO. 

## Práctica y referencias

Ejercicio: construir cinco pruebas priorizadas para arquitectura Nginx/FastAPI/Postgres, una negativa cada una. Referencias CIS, M21–23.

[Fuentes oficiales](referencia/fuentes.md).
