# 12. Capabilities, mínimo privilegio y conjuntos de proceso

[Índice](README.md) · [Anterior](11-bash-seguro.md) · [Siguiente](13-nnp-seccomp.md)

### De root monolítico a privilegios específicos

Linux capabilities separa poderes tradicionales de superusuario. Ejemplos CAP_NET_BIND_SERVICE habilita bind de puerto privilegiado conforme configuración kernel; CAP_CHOWN permite cambios de UID/GID en ciertos contextos; CAP_SYS_PTRACE amplía operaciones ptrace; CAP_SYS_ADMIN reúne muchas operaciones y es de alto riesgo, no usar por comodidad. Un proceso tiene conjuntos permitted, effective, inheritable, bounding y ambient con reglas de transición exec y file capabilities. Effective son capacidades disponibles para decisiones actuales, permitted límite de ciertas transiciones, bounding restringe adquisición según reglas; no asumir que borrar una variable equivale a eliminar capacidad. User namespace modifica alcance. UID 0 en contexto userns no equivale universalmente a root host.

Los sets se representan por bitmask; CAP_NET_BIND_SERVICE bit 10 => 1<<10 = 1024 (0x400). En una política de ejemplo se necesita sólo esa función; si máscara incluye bit 21 (SYS_ADMIN) sobra privilegio. Capacidades.py decodifica cuatro bits conocidos sintéticos, no tool de enumeración; considera perfil mínimo si bind y no ptrace/admin, no garantiza ausencia de otros bits. Esta limitación importa: una herramienta de compliance debería validar allowlist completa y versión. Se lee /proc/self/status en otro laboratorio sólo para estructura, no revela máscara del entorno. No usar setcap en binario real de aula ni ejecutar programa con autoridad adicional.

### Diseño de aplicación

FastAPI en puerto alto privado detrás de reverse proxy no suele requerir capacidad bind a 443. Proxy front debe tener autoridad mínima según cómo se lanza; systemd puede configurar CapabilityBoundingSet y AmbientCapabilities sólo cuando función requiere. File capabilities afectan cada exec del binario y actualización/restauración, por eso documentar. No ejecutar worker PDF con SYS_ADMIN para resolver namespace. Mínimo privilegio incluye grupos, fds, mounts, sockets y secretos. Verificar identidad runtime bajo cuenta propia de staging, acceso legítimo, denegado y efecto observables. Un servicio que no necesita capacidades se beneficia de bounding vacío según unidad/perfil, pero runtime real debe verificarse.

**Pregunta:** ¿por qué otorgar SYS_ADMIN a todo contenedor es mala solución ante permiso denegado? Amplía muchos poderes sobre kernel; identificar syscall/tarea concreta y elegir mecanismo mínimo, no elevar globalmente.

## Práctica y comprobación

Realiza el [laboratorio 11](laboratorios/11-capacidades.md) con [código original](codigo/capacidades.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R441, R440, R456 en [referencias](../../docs/referencias.md).
