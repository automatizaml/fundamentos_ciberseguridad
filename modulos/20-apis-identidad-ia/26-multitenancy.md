# 20.26 — Multitenancy, autorización de objeto, RLS y pertenencia

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L02-politica.md) · [Código](codigo/politica.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Evitar confusión de tenant

Hay distintos modelos: base por tenant (aislamiento fuerte pero operación/migración costosa), schema por tenant, tabla compartida con tenant_id y Row Level Security. Cada uno requiere identidad y control de acceso en API, conexiones, storage, colas, caché, backups y logs. El modelo compartido es eficiente pero hace crucial la consistencia de tenant en joins y FK. Un ID global o UUID impredecible no es autorización. Un usuario con múltiples membresías elige tenant mediante flujo validado y contexto distinto; no usar claim edtable ni body como autoridad.

El módulo 18 profundiza PostgreSQL: roles de aplicación mínimos, RLS, FORCE ROW LEVEL SECURITY según diseño y restricciones del dueño/superuser/BYPASSRLS, SET LOCAL contexto dentro de transacción controlada y limpieza en pool, políticas USING y WITH CHECK. RLS no define por sí sola permiso funcional, transición de estado, almacenamiento de archivos, acceso RAG o auditoría. Una FK simple sin tenant podría cruzar relaciones; FK compuesta y tenant consistente ayudan integridad. No permitir SQL arbitrario desde API. Usa consultas parametrizadas y transacción.

### Prevención en cascada

En API, construir consulta con tenant validado y relación/acción, retornar proyección mínima. En DB, rol y política restringen filas aunque error en consulta. En worker, trabajo contiene referencia de tenant/sujeto bajo mensaje confiable; revalida autoridad antes de acción y en persistencia. En objeto privado, key generada con asociación a tenant, no prefijo de cliente como única defensa. En vector store, filtro aplicado antes de recuperar; no invocar LLM con candidatos de otros tenants. En caché, incluir tenant, sujeto/ACL, versión, contexto y corpus; invalidación si baja. En respaldo, restaurar datos con separación y acceso auditado, no compartir dumps completos a soporte.

Ejemplo módulo: A token scope doc:edit no puede cambiar documento B. API ASGI comprueba objeto y principal; estado B permanece intacto en memoria. No DB ni RLS ejecutados; laboratorio anterior PostgreSQL tampoco se ejecutó. En adopción, probar motor real con usuarios de aplicación, pool y dos tenants, pruebas negativas y transacciones sin datos privados. No ejecutar consultas sobre bases productivas sin autorización.

**Pregunta:** RLS de tenant A no impide que lector A lea todo A si regla no contiene ACL. Define capas complementarias; verificar ambas fronteras.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L02-politica.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R381, R417, R418 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
