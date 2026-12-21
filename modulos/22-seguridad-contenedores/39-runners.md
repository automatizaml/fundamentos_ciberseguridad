# 39. Runners, OIDC federado, entornos y separación de autoridad

[Índice](README.md) · [Anterior](38-github-actions.md) · [Siguiente](40-pipeline.md)

**Objetivo observable:** explicar el mecanismo y sus límites; revisa permisos, evento, runner, secretos y acción fijada.

Un runner persistente autogestionado puede retener workspace, caches, credenciales, procesos y acceso de red de trabajos previos. Aislamiento de jobs es una propiedad específica de la plataforma; no asumir limpieza suficiente. No ejecutes PR desconocido en runner con acceso al Docker daemon de VPS productivo, claves SSH, registry write o redes internas. Un runner efímero asignado a una tarea y descartado ayuda, pero el plano de administración y base de runner requieren hardening. Separa grupos de runners por nivel de confianza y proyecto, limita egress y montaje de recursos. CI no necesita acceso directo a servidor donde vive DB.

OIDC workload identity permite intercambio de token de corta duración con proveedor según claims y trust policy; reduce credenciales permanentes pero no reemplaza autorización. Token con issuer/audience correcto pero subject demasiado amplio puede permitir ramas no previstas. Define repo exacto, entorno protegido, workflow, ref y otros claims soportados; valida expiración y audiencia. Otorgar write id-token a job que ejecuta código no confiable amplía capacidad. El proveedor debe emitir credencial temporal de scope acotado. No imprimir token ni usar valor en pruebas; emplea metadatos de ficción.

~~~text
PR: tests sin credencial
main aprobado: build y evidencia
release protegido: identidad federada/write limitado al registro
deploy: identidad distinta + gate + aprobación
~~~

Environments y revisores requeridos (cuando plan/configuración lo admiten) permiten separar controles de liberación; verifica configuración real. Si el mismo actor de PR puede aprobar, modificar gate y ejecutar deploy, arquitectura falla aunque YAML parezca segura. Para Firmatraza, evita permitir al runner descargar PDFs o exportar DB; usar artefactos sintéticos para tests. Para Deepquery, no usar API key de producción para pruebas de integración; fixtures de LLM. El laboratorio sólo simula permisos.

## Consolidación práctica

Realiza el [laboratorio 10](laboratorios/10-workflow.md) con [código original](codigo/workflow.py). Token write, tag mutable, runner persistente, trigger privilegiado y secrets de fixture se rechazan. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R590, R591, R592, en [referencias](../../docs/referencias.md).
