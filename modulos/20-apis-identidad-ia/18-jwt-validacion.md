# 20.18 — Pipeline de validación JWT, tipos, reloj y errores

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L17-jwt_seguro.md) · [Código](codigo/jwt_seguro.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Verificar antes de autorizar

Un pipeline completo rechaza tokens demasiado largos, representación inválida, perfil no permitido, key desconocida, firma incorrecta, issuer/aud equivocadas, tiempos incoherentes, claims obligatorios ausentes o tipo incorrecto, y estado de cuenta no vigente. Lee header sólo para elegir entre claves preaprobadas, comprueba algoritmo y tipo de token según configuración. No recuperar key siguiendo URL enviada. Usa biblioteca con allowlist de algoritmos, nunca configuración que desactive verificación ni audiencia en API privada. Reglas de ID token y access token deben ser mutuamente excluyentes según perfil (BCP JWT).

### Oráculos de aceptación

| Caso | Fallo esperado | Efecto |
|---|---|---|
| Token ausente | 401 | No leer ni mutar |
| Otra firma | 401 | No usar claims |
| Issuer distinto | 401 | No buscar identidad local |
| Audience id token | 401 | No aceptar por tipo correcto sólo |
| exp vencido / nbf futuro | 401 | No ampliar ventana |
| scope insuficiente | 403/404 por contrato | Sin efecto |
| tenant incorrecto | 404 uniforme | No información B |
| baja o versión obsoleta | 401 según perfil | No usar identidad antigua |

Usar reloj sincronizado. Leeway pequeño y justificado absorbe desfase, no duplica vigencia. No registrar token completo en error; instrumentar motivo interno limitado, correlación y versión de política. Cliente recibe desafío apropiado sin detalles sensibles. Si varias credenciales en header o formatos ambiguos, deniega en vez de elegir una. El servidor debe verificar que un token emitido ayer no se renueve por manipular iat; la relación exp-iat y política de tiempo máximo importan, además de exp.

### Validación de claims locales

Un tipo JSON bool puede ser subtipo int en Python; para time/version de aula se exige type exacto int. Scope string se separa por espacios y se evalúa con pertenencia exacta, no substring. Tenant es contexto acotado por servidor, se contrasta principal. Un claim rol firmado sigue siendo snapshot, por lo que decisiones de alto riesgo necesitan estado vigente. El lector no obtiene permisos por añadir campos JSON a una solicitud. Para multitenant modela issuer, audience y asignaciones por tenant; no apliques llave global sin verificar quién puede emitir para qué tenant.

PyJWT 2.13.0 probada; documentación pública consultada puede corresponder a versión posterior. La función valida signature con RS256 y claims estándar; su perfil no implementa duplicados JOSE ni todos los requisitos RFC 9068. En despliegue usar librería mantenida y perfil de emisor completo, regresión tras upgrades. No parsear tokens de terceros durante aula. La API ASGI comprueba token de audiencia incorrecta, ausencia y baja; estado no cambia.

**Pregunta:** exp correcto pero aud incorrecto sigue siendo credencial no válida para ese RS. El alcance del token no se decide por URL solicitada sino por su perfil de audiencia y autorización.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L17-jwt_seguro.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R407, R408, R410 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
