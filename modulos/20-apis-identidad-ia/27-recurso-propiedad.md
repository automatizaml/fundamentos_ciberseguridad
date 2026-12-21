# 20.27 — Autorización por acción, transición, campo y DTO

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L03-api_aula.md) · [Código](codigo/api_aula.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Objeto no es propiedad

Un usuario puede leer un documento, pero no necesariamente editarlo, ver todos sus atributos o exportarlo. BOPLA incluye exposición excesiva y modificaciones no permitidas. DTO de entrada con lista de propiedades mutables y tipos reduce mass assignment. DTO de salida proyecta datos permitidos según rol/acción/contexto. No serializar ORM completo ni usar PATCH genérico cuyo efecto controle el cliente. La selección de objeto se hace antes de mutar y en transacción coherente. En estado firmado, edición de bytes debe rechazarse o producir nueva versión bajo workflow explícito, no modificar evidencia existente.

Ejemplo: PATCH acepta exactamente titulo string 1–80 caracteres y no tenant, dueño, estado ni rol. JSON ambiguo/clave duplicada se rechaza. Un objeto borrador de A puede editar por dueño y scope/rol; un documento firmado A no. Después del rechazo extra propiedades y cuerpo mayor que 512, todos los títulos quedan intactos. La API de aula revalida permiso tras leer body para evitar cambio de contexto durante espera asincrónica; no hay await entre nueva decisión y mutación de diccionario. No demuestra transacción DB ni carrera distribuida, que exige UPDATE con condiciones/versión y prueba de estado.

| Campo | Entrada de edición | Salida |
|---|---|---|
| id | Ruta, no mutable | Sí |
| titulo | String permitida | Sí |
| estado | No (workflow propio) | Sólo si permitido |
| tenant | No | Según contrato mínimo |
| ACL/propietario | No | Endpoint de admin específico |
| digest/secret | No | No salvo caso de evidencia autorizado |

Para concurrencia, ETag/If-Match o versión explícita puede evitar lost update; 412/409 conforme contrato. No usar precondición como autenticación. Autorización de acto ocurre nuevamente al confirmar transición, incluso si UI validó antes. Los métodos de lectura no actualizan flags de firma o aceptación sin contrato. Registrar evento de decisión y de resultado por separado: el API aula registra decisión de permiso antes de body (no éxito final), por lo que debe complementarse con evidencia de mutación y auditoría transaccional productiva.

**Pregunta:** ¿un DTO que prohíbe tenant garantiza aislamiento completo? No: también consulta/objeto, identidad, scope, DB, storage y workers.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L03-api_aula.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R381, R383, R417 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
