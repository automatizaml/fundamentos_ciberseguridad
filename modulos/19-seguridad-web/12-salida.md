# 19.12 — Clientes HTTP de egreso: redirecciones, credenciales, presupuesto y respuesta

[Índice](README.md) · [Laboratorio 12](laboratorios/L12-salida.md) · [Código](codigo/salida.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

Una verificación al iniciar una petición no garantiza el resto del recorrido. El cliente HTTP puede seguir redirecciones, reutilizar conexiones, usar un proxy configurado por ambiente y procesar respuestas grandes o de tipo inesperado. Cada nueva interacción necesita conservar el contrato inicial. Para servicios conocidos, desactivar seguimiento automático de redirecciones si no es requisito. Si están permitidas explícitamente, revalidar cada salto, destino/dirección, esquema, identidad TLS y credenciales según política y limitar cantidad. No reenviar autenticación, cookies, headers de identidad o datos sensibles a un destino diferente. La respuesta de un proveedor tampoco es autoridad para elegir nuevas URLs o instrucciones.

Presupuesto de egreso: límite de conexiones por servicio, timeout de conexión/TLS/lectura y plazo total, límite de bytes recibidos y de bytes tras descompresión, tipos aceptados, longitud de headers y estructura JSON. Leer por streaming acotado, no cargar toda la respuesta en memoria suponiendo que Content-Length es honesto; transferencias por fragmentos y compresión pueden cambiar el volumen. Cerrar/descarte de conexión si se detiene a mitad. Limitar reintentos, jitter y circuit breaker según idempotencia, no reenviar mutaciones sin certeza. Medir tiempo total incluyendo espera de pool, no sólo una llamada. Validar esquema y tamaño de datos antes de alimentar el sistema de firma, análisis o RAG.

Separar política de respuesta de política de destino. Una respuesta JSON con status 200 y tamaño razonable no demuestra que el servidor consultado es el autorizado; depende de la validación del destino e identidad TLS. Tampoco el Content-Type es prueba de contenido ni de semántica. Para webhooks, verificar autenticidad del origen mediante contrato criptográfico y anti-replay apropiado además de control de egreso/ingreso; módulo 20 profundiza autenticación API. Para integración con servicios privados, no reutilizar credenciales de administración ni dar conectividad de red global al worker de preview.

salida.py permite, exclusivamente en modelo, respuesta 200 application/json, máximo 4096 bytes, 1500 ms y cero saltos. Son límites didácticos, no dimensionamiento recomendado. Valida tipos enteros estrictos; no ejecuta solicitud ni mide tiempo. El ejemplo 302 se rechaza, igual exceso de tamaño. El integrador combina plan de egreso y contrato de respuesta pero los deja como modelo. En HTTPX, follow_redirects y trust_env son opciones relevantes para un adaptador propio; el taller ASGI usa trust_env=False y transporte de memoria, no es cliente de egreso real. En despliegue, revisar versión y opción de validación TLS del cliente, proxies de red, reintentos y pooling; no aplicar configuración de laboratorio a producción.

**Práctica:** completa una ficha de integración indicando destino autorizado, método, credencial, redirecciones, tamaño, timeout, tipo y comportamiento ante error. Diseña caso sin respuesta, excedido, redirección no admitida y respuesta válida. Ejecuta sólo los oráculos del fixture.

## Referencias

R344, R347, R348; consultar [fuentes primarias](../../docs/referencias.md).
