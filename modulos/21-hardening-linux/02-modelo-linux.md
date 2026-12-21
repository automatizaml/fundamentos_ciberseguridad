# 02. Kernel, espacio de usuario, syscalls y referencia de seguridad

[Índice](README.md) · [Anterior](01-metodo.md) · [Siguiente](03-inventario.md)

### Dónde vive la decisión

Linux es sistema multiusuario. Procesos ejecutan código en user space, solicitan al kernel operaciones mediante system calls: abrir archivo, crear proceso, mapear memoria, comunicarse o modificar credenciales. El kernel verifica contexto del proceso, tipo de objeto, permisos y mecanismos adicionales. El shell, una aplicación Python, sshd, systemd y un parser de PDF son procesos; ninguno adquiere autoridad por nombre. Root o una capability pueden modificar qué decisiones pasan, y políticas LSM como AppArmor añaden control. El aislamiento de VM establece otra frontera: kernel del guest vs hipervisor. Contenedor comparte kernel del host (módulo 22), no equivale a VM.

```mermaid
flowchart LR
 A[Proceso: UID GID caps NNP] -->|syscall| K[Kernel]
 K --> C{DAC ACL LSM y restricciones}
 C -->|Permitida| R[Objeto kernel o archivo]
 C -->|Denegada| E[errno y evento posible]
```

El proceso tiene credenciales distintas de las variables de entorno. UID real, efectivo, saved set y filesystem UID afectan contextos específicos; GID y grupos complementarios participan en DAC. Capacidades Linux separan poderes privilegiados; filtros seccomp restringen syscalls; namespaces cambian vista; cgroups controlan recursos. Ningún mecanismo aislado da seguridad completa. Un path de archivo se resuelve por componentes, mount y symlinks; abrirlo devuelve descriptor de objeto, no autorización genérica a cualquier ruta. Un descriptor ya abierto puede conservar autoridad, por lo que revocar permiso en path no significa cerrar automáticamente handles existentes.

### Observación real y alcance

Proc_propio.py lee exclusivamente /proc/self/status del propio proceso. Comprueba que Uid y Gid presentan cuatro campos, CapEff parsea como hex, NoNewPrivs tiene valor válido y Seccomp modo válido. No enumera procesos, no extrae secretos ni imprime valores de autoridad del entorno. /proc es pseudo filesystem con información dinámica del kernel, y sus campos dependen de versión, namespaces y restricciones. Para diagnóstico autorizado usa selección mínima; no volcar environ o cmdline de otros procesos, pueden contener datos sensibles.

Distingue salida observada: estado del proceso que lee, no estado de usuario SSH, systemd o servicio productivo. Una prueba de /proc de un proceso hijo no demuestra la configuración de otro. Para server staging, inspecciona PID de tu servicio específico con permiso, compara unidad efectiva y comportamiento permitido/denegado, no sólo un valor de config. Un usuario no debe necesitar root para tareas normales.

**Pregunta:** ¿por qué contenedor con UID 0 no implica necesariamente root del host, pero tampoco es seguro por sí solo? Namespaces, mappings y capabilities pueden limitar autoridad, aunque comparte kernel y configuración del runtime determina alcance.

## Práctica y comprobación

Realiza el [laboratorio 02](laboratorios/02-proc_propio.md) con [código original](codigo/proc_propio.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R439, R440, R441 en [referencias](../../docs/referencias.md).
