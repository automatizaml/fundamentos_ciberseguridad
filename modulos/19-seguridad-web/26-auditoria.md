# 19.26 — Auditoría de seguridad web, logs, evidencia y privacidad

[Índice](README.md) · [Laboratorio 26](laboratorios/L26-auditoria.md) · [Código](codigo/auditoria.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

El valor de los registros es reconstruir decisiones y fallos sin introducir nuevos canales de exposición. Datos web pueden contener cookies, Authorization, tokens CSRF, capacidades temporales, títulos, query strings, cuerpos, rutas de filesystem, documentos, direcciones y credenciales de integración. Nunca registrar todo automáticamente porque "facilita diagnosticar". Logs suelen viajar a otros servicios, tienen retención distinta, acceso amplio y búsquedas; pueden constituir copia sensible fuera de la frontera de tenant. Definir campos permitidos, redacción, categorización y política de retención/acceso de acuerdo con finalidad. Sanitizar valores para formato estructurado; no concatenar registros de varias líneas desde texto libre. Adecuar protección de logs y transmisiones.

Auditar actor autenticado, tenant autorizado, acción, referencia de recurso mínima cuando se requiera, resultado, tiempo de servidor, correlación, revisión de política/código y causa categorizada. No incluir información de un recurso de otro tenant en respuesta a denegación. Un identificador opaco puede seguir siendo sensible si se vincula con otras tablas. La salida de auditoría debe ser autorizada, no una API de diagnóstico libre. Identidad de sesión, credenciales y tokens se omiten; para incidente se preserva prueba con proceso autorizado, nunca todo por defecto. Éxito se registra tras commit/resultado de efecto según contrato; el evento de negocio y log de fallo tienen diferentes persistencias. Si se detiene la operación o hay estado incierto, no etiquetar aprobado. 

Métricas relevantes: proporción de denegaciones por operación y tenant con acceso agregado adecuado, errores de contrato, cuerpos rechazados, cargas en cuarentena, tiempos de revisión/descarga, solicitudes de egreso denegadas por política y presupuesto, invalidaciones de cache, cambios de grants y ACL. No usar un pico de errores como prueba de ataque sin contexto. Correlacionar cambios, tráfico, reglas, métricas del proxy/API y dependencias. Evitar labels de alta cardinalidad que contienen usuario/documento. Reportes CSP u otros reportes de cliente son entrada no confiable: validar esquema, tamaño, protección de endpoint y evitar filtrar URLs sensibles. Distinguir report-only de violación con bloqueo efectivo.

auditoria.py genera JSON de campos exactos actor,tenant,accion,resultado,correlacion. Sólo actores/valores de fixture, no persistencia ni firma, no timestamp. Demuestra selección de campos y límites, no auditoría completa de producción ni autenticidad/inmutabilidad. El integrador guarda resultados de pruebas sin tokens o cuerpos privados. Las prácticas ASGI usan datos de aula y no registran headers completos. Para producción, diseñar almacén de logs con acceso segregado, revisión, integridad, rotación y retención conforme a requisitos. Verificar que logs de normal, error y exceptions no contengan datos fuera de contrato; revisar también reverse proxy, framework y proveedor de correo/almacenamiento.

**Práctica:** crea esquema de evento de cambio de título, caso denegado y carga de archivo. Explica campos que deliberadamente no almacenarías y cómo correlacionarías incidentes.

## Referencias

R319, R373, R374; consultar [fuentes primarias](../../docs/referencias.md).
