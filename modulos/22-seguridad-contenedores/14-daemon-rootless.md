# 14. Daemon, socket, contextos y frontera administrativa

[Índice](README.md) · [Anterior](13-seccomp-mac.md) · [Siguiente](15-red-bridge.md)

**Objetivo observable:** explicar el mecanismo y sus límites; revisa permisos, evento, runner, secretos y acción fijada.

El socket de Docker da acceso a la API del daemon, con alcance de autoridad determinado por su configuración. Una aplicación que tiene acceso a la API puede producir efectos sobre recursos de otros servicios del mismo daemon. No montarlo en API, worker, proxy o agente de IA. Un contenedor que contiene CLI no necesita acceso por el hecho de empaquetar CLI; separa tarea de operación y aplicación. Un proxy al socket es también un componente privilegiado: no tratarlo como protección automática; necesita limitar métodos, identidad y objetivo, y considerar efectos indirectos.

En Linux, pertenecer al grupo docker suele dar acceso amplio al daemon rootful. Administra usuarios nominativos, revisión y revocación, endpoint local o remoto autenticado según política; evita exponer API TCP sin protección. Rootless reduce la autoridad global del daemon, pero protege mal contra un proceso que ya controla todos los recursos de ese mismo usuario. Divide VMs o daemons si los dominios de confianza lo requieren. La red del daemon no constituye autorización del negocio. Para backup, evita entregar control del daemon a una tarea que sólo necesita leer un volumen mediante procedimiento acotado. El contexto CLI apunta a endpoint; comprobar su nombre no basta si variables apuntan distinto. Usa consulta de staging y autorización, no inspección de servidores existentes.

Si construyes una herramienta SaaS para despliegues, el service account debe ser externo al frontend, versiones fijadas, operaciones de liberación limitadas a recursos aprobados, autorización separada y registro; un LLM no debe emitir comandos arbitrarios al daemon. El modelo workflow ayuda a pensar identidades efímeras y permisos de CI, no sustituye política de daemon.

## Consolidación práctica

Realiza el [laboratorio 10](laboratorios/10-workflow.md) con [código original](codigo/workflow.py). Token write, tag mutable, runner persistente, trigger privilegiado y secrets de fixture se rechazan. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R517, R535, R544, en [referencias](../../docs/referencias.md).
