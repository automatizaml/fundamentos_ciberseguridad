# 19.24 — Disponibilidad y abuso de recursos: tamaño, cuota, rate limit, tiempo

[Índice](README.md) · [Laboratorio 24](laboratorios/L24-limites.md) · [Código](codigo/limites.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

La seguridad de una aplicación incluye disponibilidad y costo. Un usuario legítimo puede solicitar más datos, archivos, análisis o llamadas de IA que el servicio puede procesar. También existen entradas que producen consumo desproporcionado durante parsing, descompresión, render, query, conversión o espera de terceros. Diseñar presupuestos por ruta, actor, tenant y servicio, y límites globales. La defensa debe ocurrir antes del componente costoso y continuar durante y después de operación. Un límite de bytes en proxy no sustituye descompresión posterior; una cuota de solicitudes no mide tamaño o CPU; un timeout de red no limita memoria de parser.

Diferenciar tasa, burst, concurrencia, volumen por petición, operaciones acumuladas y costo. Rate limit puede modelarse como contador en ventana, sliding window o token bucket; cada diseño tiene criterios de borde y consistencia distribuida. Contadores deben vincular recurso y autoridad verificadas, no IP/cabecera arbitraria del cliente si proxy no es confiable. Considerar NAT, usuarios compartiendo dirección, fraude y accesibilidad; rate limiting no es autorización. Para trabajos en cola, límite de backlog, deduplicación, retry acotado, expiración y revalidación. Separar colas para preview/carga pesada del endpoint de firma. Backpressure evita saturar workers y pools de DB. Configurar límites de tiempo de lectura, conexión y operación, cancelación y limpieza; distinguir 413 tamaño, 429 tasa cuando corresponde y 503 capacidad temporal. Las respuestas de error no revelan cuotas de otra empresa.

En infraestructura, controlar tamaño y buffers del reverse proxy, streaming de uploads, CPU/memoria y temporales de contenedor, límites de solicitudes del servidor y pools de DB; un VPS pequeño requiere presupuesto realista. Los logs también consumen recursos; limitar cardinalidad, muestreo apropiado y acceso, conservar evidencia suficiente. Medir p95/p99, bytes, tiempo de cola, tasa de rechazo, saturación, uso de almacenamiento, costo IA y recuperación. No hacer pruebas de saturación contra producción ni generar carga masiva. Un ejercicio unitario verifica las fronteras de contrato, no throughput.

limites.py usa números sintéticos: 4096 bytes, 3 archivos, 1500 ms y 10 solicitudes. No crea tráfico ni contadores de tiempo real; define admisión de cuatro variables y rechaza bool. api_aula.py lee cuerpo real de mensajes ASGI con límite acumulado de 512 bytes; enseña que se puede comprobar longitud sin confiar en cabecera. No prueba servidor TCP, buffers de proxy, parser multipart ni protección real contra streams lentos. En producción, un único chunk puede haber sido recibido por una capa antes de que aplicación lo rechace, de modo que límites de ingress son necesarios aparte.

**Práctica:** para carga, preview y RAG, estima unidad de costo, cantidad máxima de solicitudes y acciones en cola. Define métricas y quién es responsable; pruebas de límites locales, no benchmark.

## Referencias

R350, R370, R371; consultar [fuentes primarias](../../docs/referencias.md).
