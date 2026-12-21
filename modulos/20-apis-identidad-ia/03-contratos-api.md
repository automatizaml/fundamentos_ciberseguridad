# 20.03 — HTTP, REST, contratos y códigos de estado

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L03-api_aula.md) · [Código](codigo/api_aula.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Semántica y efectos

HTTP describe método, destino, headers, cuerpo y respuesta; TLS protege canal y autentica endpoint, pero el servidor aún debe identificar al solicitante. GET debe ser seguro desde perspectiva de intención y no ejecutar una firma. PUT representa reemplazo según contrato; PATCH depende de formato y operación. POST crea o ejecuta y no se asume idempotente. DELETE puede ser idempotente respecto del estado aunque una repetición devuelva otro status. Idempotencia significa efecto intencionado equivalente, no idéntica respuesta ni ausencia de logs. En actos sensibles usar identificador de negocio o idempotencia ligada a actor y cuerpo, con transacción.

| Estado | Contrato |
|---|---|
| 400 | Protocolo o solicitud mal formada |
| 401 | Falta o no válida credencial; desafío apropiado |
| 403 | Acción no autorizada |
| 404 | Recurso no disponible, puede ocultar existencia conforme a política |
| 409 | Conflicto de estado, versión o idempotencia |
| 412 | Precondición fallida |
| 413 | Límite de cuerpo |
| 415 | Media type no soportado |
| 422 | Validación de representación |
| 429 | Cuota temporal |
| 503 | No disponible temporalmente |

Un 404 uniforme debe contemplar diferencias de body, metadatos y tiempos; la suite no prueba canales laterales. No revelar detalles internos en error. La API de aula usa 404 para autorización por objeto y 403 para función RAG sin scope; documentar el contrato elegido, no trasladar ciegamente.

### Entrada y salida como listas permitidas

Acota ruta, query, content type, cuerpo antes y durante lectura, schema, acción y proyección. JSON con claves repetidas es ambiguo: rechazar donde afecta contrato. Nunca copiar propiedades recibidas al ORM. Devuelve documento permitido, no registro de identidad, digests, tokens o metadatos ajenos. En RAG, la consulta es dato; la membresía sale del contexto autenticado. Query string puede llegar a logs y cachés; documentar retención y optar por otro contrato para consultas sensibles. Gateway de tamaños no sustituye parser ni cuotas. Alinear políticas de respuesta privada, caché y error con módulo 19.

**Pregunta:** un PATCH 422 sólo prueba status. Comprobar estado inicial/final, ausencia de cambio a otros tenants y no ejecución de trabajo externo prueba el invariante.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L03-api_aula.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R382, R383, R384 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
