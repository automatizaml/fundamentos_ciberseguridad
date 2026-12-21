# 20.38 — Human-in-the-loop, acciones sensibles y preview vinculada

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L30-aprobacion.md) · [Código](codigo/aprobacion.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Separar propuesta, revisión y ejecución

Un agente puede preparar borrador de un correo, resumen, solicitud de revisión o tarea. Esto no equivale a autorización para enviar, firmar, borrar, revelar o modificar pagos. Define acciones de bajo impacto automatizables, mediano impacto con límites/revisión y alto impacto con aprobación contextual explícita. La aprobación no debe ser "sí a cualquier cosa"; presenta destinatario, objeto, versión, argumentos relevantes, impacto y quién actúa. Evitar mostrar secretos o datos no autorizados al aprobador. La interfaz no debe presionar ni ocultar efecto.

Registro de aprobación contiene actor/tenant, acción, hash de representación acordada de argumentos, versión, expiración, estado y aprobador. Al ejecutar, verifica misma intención/argumentos, cuenta vigente, scopes/ACL, estado, versión y política, consume una vez atómicamente. Si modelo cambia argumentos, requiere nueva aprobación. Si rol revoca después de aprobación, deniega aunque token aprobación no expiró. Un hash confirma identidad de representación según canonicalización, no que los datos sean correctos ni que usuario haya entendido. Proyecta confirmación legible y concreta.

### TOCTOU

Caso: t=0 se presenta doc1 versión 1, t=1 humano aprueba solicitar revisión, t=2 doc cambia v2, t=3 agente intenta ejecutar con v1. Revalidar versión y permiso rechaza, no autoriza cualquier versión. Dos jobs con la misma aprobación compiten, sólo uno consume y crea efecto único (ledger/outbox). Una aprobación caducada no se renueva automáticamente. La persona aprobadora debe tener autoridad independiente para acto; el agente no genera autoaprobación. Para casos de firma, no confundir aprobación de herramienta con consentimiento/acto de firma y mecanismos jurídicos del módulo 12.

Aprobacion.py liga contexto y hash a acción solicitar_revision e ID, demuestra cambio de args denegado y segundo consumo falso. Es modelo secuencial sin UI, firma, usuario real, DB ni efecto. No incluye identidad de aprobador separada porque representa quien está autorizado; para doble control modelar solicitante y aprobador distintos y verificar permisos de ambos. En staging, prueba expiración, cambio de args/versión, baja, doble consumo, cambio de destinatario/tenant, fallo entre aprobación y efecto y recuperación transaccional.

**Pregunta:** una aprobación no amplía permiso. Si usuario no tenía acceso a B, revisar y confirmar una propuesta de B no le concede acceso.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L30-aprobacion.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R428, R417, R422 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
