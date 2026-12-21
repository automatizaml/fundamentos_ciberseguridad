# 20.32 — Aprovisionamiento JML, SCIM y revocación en cadena

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L26-provision.md) · [Código](codigo/provision.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Joiner, mover, leaver

Alta de empleado/cliente, movimiento de rol o empresa y baja son transiciones de autoridad. SCIM (RFC 7643/7644) define esquemas y protocolo de gestión de identidades/grupos; no sustituye autenticación. SaaS puede sincronizar estado desde IdP o directorio, mapear grupos locales y reaccionar a baja. Define fuente autoritativa, identificador estable, versión, tenant, roles permitidos y reconciliación. No autoprovisionar administración por grupo sin aprobación. Evitar cuenta huérfana de integraciones de un trabajador que salió; reasignar propiedad a servicio autorizado, no mantener credencial personal.

| Evento | Efecto en aplicación | Retest |
|---|---|---|
| Alta | Membresía y rol mínimos | Accede sólo A |
| Movimiento | Cambiar versión y roles | Token anterior no permite |
| Baja | Desactivar, quitar roles y sesiones | No lectura/acción nueva |
| Cambio de IdP | Vínculo controlado | Sin apropiación por correo |
| Reconciliación | Detectar deriva/faltantes | Estado esperado restaurado |

La baja puede llegar por webhook, sincronización o admin, pero debe ser autenticada, tenant correcto, deduplicada y ordenada para no reactivar desde evento viejo. Reconciliar periódicamente fuentes y detectar drift. Propagación incluye sesiones, refresh family, API keys personales, invitaciones, caches, RAG, colas y acciones pendientes. Estado del documento/evidencia histórico se conserva por política, no eliminar sin criterio. Métrica SLA baja = último acceso aceptado menos instante de baja; verificar con reloj, revisión y pruebas negativas. Evitar cache de permisos de larga duración sin invalidación o revalidación sensible.

Provision.py usa cuenta inmutable, versión incremento y baja; token con antigua versión falla, nuevo pasa y cuenta desactivada falla. No SCIM, IdP, directorio, reintentos, red ni DB. Staging debe probar callback y propagación entre réplicas, rechazar eventos de tenant distinto, repetidos/desordenados. La API ASGI verifica baja real del fixture mediante versión/principal inactivo, no distribución.

**Pregunta:** ¿exp corto basta? No si se necesita revocación más rápida que exp, ni cancela trabajo autorizado anteriormente. Diseña y mide política de invalidación.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L26-provision.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R378, R423, R417 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
