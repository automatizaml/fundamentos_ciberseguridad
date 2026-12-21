# 38. GitHub Actions: trust boundary, permisos, pin y eventos

[Índice](README.md) · [Anterior](37-git.md) · [Siguiente](39-runners.md)

**Objetivo observable:** explicar el mecanismo y sus límites; revisa permisos, evento, runner, secretos y acción fijada.

Una acción es código que se ejecuta en un runner. El workflow debe considerar quién controla fuente, eventos, parámetros, artefactos/caches y secretos. En PR desde fork o actor no confiable, no ejecutes código de ese PR en contexto privilegiado que tiene secrets o write token. Eventos como pull_request_target operan con contexto distinto y pueden ser necesarios para tareas administrativas cuidadosamente diseñadas, pero no deben combinarse con checkout/ejecución de código no confiable. Usar inputs como expresiones interpoladas dentro de shell puede convertir texto no confiable en sintaxis; tratar datos como datos, validar y evitar ejecución arbitraria.

Define permissions mínimos por workflow/job, típicamente contents: read en tests que sólo descargan fuentes. Si se necesita id-token: write para OIDC, otorgarlo al job autorizado y validar audience/subject/ref/workflow del proveedor; no significa por sí solo permiso de escritura en cloud. Un workflow con read token puede acceder a otros recursos según configuración, runner y secrets entregados; minimiza todo. Fija actions de terceros a commit SHA completo revisado, no tag mutable; actualiza pin via PR y revisión. SHA no garantiza autoría o que la acción es adecuada. Limita actions permitidas, inspecciona código y dependencias. Para PR, usa runner efímero y aislado sin acceso a red/recursos internos más allá de lo necesario.

La práctica workflow usa dos eventos simbólicos, permisos contents: read exactos, runner ephemeral, secrets vacíos y patrón acción@40hex. Rechaza evento privilegiado, tag mutable, secret y persistencia. No evalúa YAML real, composite actions o reusable workflows. No activa GitHub Actions en curso. Un ejemplo no ejecutable de pipeline con checks y etapas estará en anexo G; no desplegarlo a proyectos sin tailoring. Evita conservar logs que revelan secretos en job summaries o PR.

## Consolidación práctica

Realiza el [laboratorio 10](laboratorios/10-workflow.md) con [código original](codigo/workflow.py). Token write, tag mutable, runner persistente, trigger privilegiado y secrets de fixture se rechazan. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R589, R590, R591, en [referencias](../../docs/referencias.md).
