# 21. Evidencia cloud y contenedores: identidad, scope y control plane

[Índice](README.md) · [Código relacionado](codigo/cloud_fixture.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Cloud separa control plane (acciones API de administración) y data plane (tráfico/aplicación). Un cambio de rol administrativo, política de red o snapshot tiene identidad de cuenta, región, recurso, versión y hora. El actor de aplicación puede ser distinto de identidad cloud. Una bitácora de API muestra acción observada y resultado, no motivo. Proveedor retiene datos por servicio y configuración, no presumir que existe histórico. En contenedores, imagen, runtime, volúmenes, log driver y secrets son cosas diferentes; reiniciar contenedor puede perder estado efímero sin afectar volumen; recrear imagen no restaura datos.

Forense cloud requiere autorización de cuenta, tenant, recurso y ventana, canal de exportación aprobado, metadata de procedencia, hash/ID export, restricciones legales y contrato. No ingresar a cuentas reales ni exportar configuración/credenciales/metadata sensible en este curso. En caso de proveedor, preservar evidencia mediante API oficial por rol específico y soporte autorizado. No asumir snapshot de volumen consistente entre varios servicios; registrar tipo de snapshot y coordinación de DB. Conservar imagen por digest y versión de config/secret referencia (no valor), evitar usar imagen no confiable para recuperar.

Fixture cloud.json cuenta sandbox, tenant a, role_change ok sin ticket. Modelo devuelve REVIEW_CHANGE; ticket ficticio MATCH_TICKET_REVIEW, no autoriza acto. Scope b se rechaza, error NOT_CONFIRMED. Aun con ticket, comprobar autor, estado y objeto real; si faltan audit logs, desconocido. No ejecutar endpoints cloud. Caso Deepquery: un cambio de ACL del vector store debe contrastarse con política app y auditoría retrieval; log cloud no demuestra documentos recuperados.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con cloud_fixture.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R843 — [SWGDE cloud acquisition](https://www.swgde.org/documents/published-complete-listing/23-f-004-best-practices-for-digital-evidence-acquisition-preservation-and-analysis-from-cloud-service-providers/). Procedencia y límites cloud.
- R858 — [Docker volumes](https://docs.docker.com/engine/storage/volumes/). Volúmenes y persistencia, docs dinámica.
