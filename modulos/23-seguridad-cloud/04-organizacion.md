# Lección 04 — Landing zone: cuentas, proyectos, suscripciones y guardrails

[Índice](README.md) · [Anterior](03-vps.md) · [Siguiente](05-iam.md)

Una landing zone establece fronteras de administración, identidades, redes, registros, políticas y costos antes de crear cargas. AWS Organizations agrupa accounts/OUs; Azure management groups y subscriptions organizan Azure RBAC y Policy; Google Cloud organization/folders/projects estructuran políticas y recursos; OCI tenancy/compartments tiene su modelo. No son equivalencias semánticas exactas. Las jerarquías permiten policy heredada y límites, pero cada plataforma tiene excepciones, roles y servicios que deben consultarse específicamente.

Ejemplo de pequeño SaaS: entorno dev con datos sintéticos y CI read-only; staging con identidad de prueba y presupuesto; producción con permisos mínimos y release protegido; backup/logging con autoridad separada y acceso de emergencia. Si sólo hay una cuenta VPS, separa al menos identidades, redes, tokens, almacenamiento/backup y repositorios según capacidades, registra limitaciones y plan de migración. No crear múltiples cuentas sin gobernanza ni owner. El aislamiento por cuenta reduce blast radius administrativo; no sustituye roles de aplicación.

~~~text
organización ficticia
├── sandbox/dev (no datos reales)
├── staging (artefacto probado, release sin efecto comercial)
├── producción (aprobación y mínimos permisos)
└── seguridad/backup (retención y recuperación independientes)
~~~

Guardrail es límite que impide o detecta una clase de cambios no deseados, según herramienta. Ejemplos: impedir publicación de DB, prohibir desactivar auditoría, restringir regiones autorizadas, revisión de cambios de claves. Un guardrail no concede por sí mismo permisos. El script tiene deny para tres acciones, incluso approved=true, y allow de read/deploy en ámbitos elegidos. No implementa SCP, Azure Policy o GCP Org Policy reales. Una excepción de emergencia debe tener ruta separada, tiempo, audit y aprobación de dueño; no hacer bypass improvisado.

## Práctica y evidencia

- [Laboratorio 03: guardrails](laboratorios/03-guardrails.md) · [Código](codigo/guardrails.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R604, R605, R606 en el [catálogo de fuentes](../../docs/referencias.md).
