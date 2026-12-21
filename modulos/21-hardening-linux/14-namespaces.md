# 14. Namespaces, cgroups y límites de frontera de aislamiento

[Índice](README.md) · [Anterior](13-nnp-seccomp.md) · [Siguiente](15-rlimits.md)

### Vistas distintas, mismo kernel

Namespaces permiten variar vista de PID, mount, network, user, IPC, UTS, cgroup y time según soporte. No agregan autorización de negocio; un proceso aislado puede tener acceso a socket o mount concedido y operar sobre él. En user namespace UID 0 local puede mapear a UID no privilegiado externo, pero reglas/kernel, capabilities y configuración importan. Mount namespace puede hacer rutas distintas o read-only; network namespace separa interfaces/rutas; PID namespace limita vista, no garantiza aislamiento de todos recursos. Contenedores combinan namespaces/cgroups/LSM/seccomp, VM agrega kernel separado. Módulo 22 profundiza.

cgroups administra jerarquías de procesos y contabilidad/limitación de CPU, memoria, pids, IO según v1/v2 y controladores activos. No confundir quota de CPU con % instantáneo de una aplicación: mediante scheduling y period/quota se limita tiempo agregado. Weight es reparto relativo bajo contención, no límite absoluto. MemoryHigh ejerce presión/reclaim, MemoryMax límite duro según kernel y política OOM, TasksMax limita tareas/hilos en cgroup. Un límite en servicio protege vecinos, pero si demasiado bajo puede producir OOM/restart loops. Un proceso puede tener RLIMIT y cgroup, diferentes niveles. No tratar cgroup como control de identidad.

### Modelo de presupuesto y práctica

Cgroups_modelo.py modela 256 MiB, 8 unidades de tareas y crédito CPU 100 abstracto; reserva 100/2/30 queda 156/6/70 y rechaza solicitud que excede o negativa sin modificar. No escribe /sys/fs/cgroup ni usa unshare; no prueba memoria real. Para staging propio mide consumo p95 picos y concurrencia, define MemoryHigh/Max, TasksMax y CPUWeight/Quota según necesidad. Prueba carga pequeña y controlada con datos artificiales dentro de entorno aislado, no agotar recursos del host. Define comportamiento de OOM y restart, retest de latencia. El servicio de DB tiene perfil diferente a worker de OCR; no límites universales.

**Pregunta:** ¿un contenedor con MemoryMax protege los archivos frente a otra cuenta? No. Capacidad y aislamiento de datos son contratos distintos.

## Práctica y comprobación

Realiza el [laboratorio 13](laboratorios/13-cgroups_modelo.md) con [código original](codigo/cgroups_modelo.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R460, R461, R462 en [referencias](../../docs/referencias.md).
