# 20.19 — Tokens opacos, introspección y estado de revocación

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L18-introspeccion.md) · [Código](codigo/introspeccion.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Dos patrones de validación

Access token opaco no contiene claims interpretables por RS; se valida mediante consulta al AS o estado compartido autorizado. RFC 7662 define introspección: recurso autenticado consulta token, respuesta active y metadatos de acuerdo a autorización. JWT permite validación local bajo clave y perfil, evitando consulta por petición, pero revocación inmediata necesita estado adicional, TTL breve o señales. Ambos son bearer salvo vínculo de emisor; ambos requieren proteger credencial de transporte. No diseñar un servicio de introspección abierto que funcione como oráculo de credenciales.

| Propiedad | Opaco/introspección | JWT validado localmente |
|---|---|---|
| Dependencia online | Frecuente, posible cache | Claves/cache y estado según política |
| Latencia | Red y AS | Firma local + permisos |
| Revocación | Refleja estado si sin cache | Límite por exp o mecanismo adicional |
| Privacidad | RS sólo obtiene claims permitidos | Claims legibles al portador |
| Falla del AS | Política fail closed/cache | Depende de clave vigente, cuenta/estado |

Respuesta active=true no significa permiso de objeto. Verificar audience, cliente, cuenta, exp y scopes. RFC 7009 describe revocación; no asumir revocar refresh invalida siempre access token offline: depende tipo, mecanismo y política. Una cache de introspección reduce carga, pero su TTL no excede exp y ventana de revocación aceptada. En acciones sensibles puede requerirse consulta fresca. Errores de red no se transforman en active=true.

### Cálculo de ventana

Token expira en t=300; introspección a t=100 con cache 60; baja en 101. Si se confía en cache hasta 160, existe hasta 59 segundos de autoridad obsoleta, además de propagación o peticiones en vuelo. Si JWT válido hasta 300 y no consulta estado, ventana teórica mayor. El SLA de revocación debe considerar cache, reintentos, colas, workers y reloj; medir desde evento a último acceso autorizado. En modelo introspeccion.py estado activo sólo si recurso autorizado, token vigente, audiencia igual y no revocado; response inactive no revela sujeto. No HTTP, autenticación de recurso ni token opaco real.

**Pregunta:** ¿opaco es siempre más seguro? No: depende de online state, revocación, disponibilidad, privacidad, audiencia y autorización. Elegir de forma consciente.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L18-introspeccion.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R401, R411, R412 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
