# 20.46 — Caso Firmatraza: identidad de firmante, rol documental, acto y evidencia

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L30-aprobacion.md) · [Código](codigo/aprobacion.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Diseño de un workflow de firma

En servicio de firma simple, la identidad autenticada y rol no bastan; autorización de documento, estado, versión, destinatario correcto y acto explícito deben estar ligados. Distingue creador, administrador de tenant, firmante invitado, revisor, operador técnico, servicio de correo y auditor. Un enlace de invitación tiene autoridad acotada a evento/documento/firmante y expiración; no equivale a sesión administrativa. No permitir que un cambio de email/tenant del cuerpo reemplace destinatario autorizado. Consulta módulo 12 para aspectos criptográficos y evidencia; esta unidad no declara conformidad jurídica chilena.

Estados propuestos: BORRADOR editable por dueño/rol; ENVIADO fija versión y destinatarios; VISTO sólo evento informativo; PENDIENTE_ACEPTACION con confirmación; FIRMADO transición única; ANULADO según workflow y permisos con evidencia histórica. La firma no modifica bytes aceptados. Si necesita rectificación, nueva versión y acto, no sobreescritura. Control de concurrencia con versión/hash y transacción, idempotencia de firma por destinatario y versión. Step-up según riesgo y normativa/política, registro de auth_time/método de forma mínima; no almacenar secreto MFA. Documento y datos RAG no emiten órdenes de firma.

### Matriz pedagógica

| Actor | Borrador | Enviar | Firmar | Leer evidencia |
|---|---|---|---|---|
| Editor A | Edita propios | Según permiso | No por defecto | Sólo acceso permitido |
| Firmante A | Vista de versión invitada | No | Acto propio autorizado | Su evidencia permitida |
| Admin B | No A | No A | No A | No A |
| Worker correo | No | Entrega aviso preautorizado | No | No |
| Auditor A | Lectura específica | No | No | Según alcance auditado |

Define prueba de acto con documento A v1 y B v1: invitación A no abre B; token A no puede firmar otro rol; documento cambiado rechaza hasta confirmar v2; repetir misma operación por pérdida de respuesta no duplica evidencia; baja invalida autoridad. En la práctica Aprobacion.py modela hash de argumentos y consumo, no firma real, UI ni evidencia jurídica; ASGI sólo edita borrador. Para producción usar flujo dedicado, DB transaccional, gestor de claves si aplica, método de autenticación acorde al riesgo y evidencia de consentimiento. Mantener límites en descarga, PDF parser y rutas (módulo 19).

**Pregunta:** si el agente propone firmar contrato para un usuario autenticado, no ejecutar. El acto exige autoridad del firmante y consentimiento/flujo específico.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L30-aprobacion.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R385, R417, R422 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
