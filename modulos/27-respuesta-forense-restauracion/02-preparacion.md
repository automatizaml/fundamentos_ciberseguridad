# 02. Preparación: inventario, BIA, playbooks y responsables

[Índice](README.md) · [Código relacionado](codigo/dependencias.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Preparar respuesta antes del incidente evita improvisar privilegios y tomar decisiones bajo presión. Un inventario útil une activo, función de negocio, propietario, alcance, proveedor, tenant, criticidad, datos, dependencias, backup probado y observabilidad. En tus servicios SaaS, Nginx, FastAPI, Postgres, almacenamiento documentos, correo transaccional y firma son funciones diferentes; un fallo del SMTP puede dejar firmas pendientes sin corromper DB. Deepquery depende además de vector store, embeddings, proveedores y colas, no sólo frontend.

BIA (Business Impact Analysis) identifica pérdidas por servicio y tiempo: indisponibilidad, integridad, evidencia, incumplimiento y efectos a terceros. Define RPO/RTO objetivo, tolerancia de degradación y prioridad de restauración. No prometer RTO de 30 minutos si backup tarda 2 horas. Un playbook define criterios de activación, autoridad, qué evidencia preservar, acciones candidatas, dependencias, stop, rollback, comunicación y retest. No receta de ejecutables sin contexto.

Matriz mínima: jefe de incidente coordina; técnico de infraestructura ejecuta cambios autorizados; seguridad analiza; owner funcional valida; responsable privacidad/legal decide notificaciones con dirección; custodio preserva. Si equipo reducido, una persona puede tener varios roles, pero aprobación de cambios de alto impacto debe ser diferenciada. Un contacto alternativo y canal fuera de infraestructura afectada evitan depender de correo posiblemente caído.

Practicar tabletop: se pierde DB, no se sabe si error o ataque. Identificar dependencias para recuperar servicio sin exponer credenciales ni otros tenants. Entregables antes de incidente: índice de playbooks, RACI, contactos actualizados, mapa de recuperación, pruebas y acuerdos de autoridad.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con dependencias.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R835 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada a CSF 2.0; sustituye r2.
- R837 — [NIST SP 800-184 (2016)](https://csrc.nist.gov/pubs/sp/800/184/final). Planificación recuperación.
