# 02. Arquitectura Docker: cliente, daemon, containerd, runtime y kernel

[Índice](README.md) · [Anterior](01-amenazas.md) · [Siguiente](03-virtualizacion.md)

**Objetivo observable:** explicar el mecanismo y sus límites; explica qué condición evalúa cada UID/GID, NNP, rootfs, caps, namespace y seccomp.

Al ejecutar una operación en Docker CLI, el cliente solicita al daemon que gestione objetos. El daemon mantiene la visión de imágenes, contenedores, redes y volúmenes; containerd gestiona operaciones de ciclo de vida de contenedores e imágenes según la implementación; un runtime OCI como runc configura el proceso y aislamiento mediante mecanismos Linux. La arquitectura exacta y almacenamiento varían por edición. El CLI no es quien impone el aislamiento directamente.

~~~text
cliente CLI / Compose -> API del Engine -> dockerd
                                    |-> imagen y registros
                                    |-> redes y almacenamiento
                                    +-> containerd -> shim/runtime
                                               +-> proceso Linux (kernel)
~~~

Un contenedor suele ser un conjunto de procesos, namespaces, cgroups, montajes y configuración de seguridad. No es una VM completa con kernel propio. En Docker Desktop para Mac/Windows los contenedores Linux operan dentro de una VM Linux; los bind mounts y la red cruzan esa frontera mediante mecanismos del producto. En Ubuntu Server Linux nativo el kernel del host gestiona los procesos directamente. Comparar resultados entre estas plataformas sin anotar arquitectura puede inducir a error. Docker Desktop no prueba que el mismo AppArmor o topología de red funcionen en un VPS Ubuntu.

La API del daemon es una frontera de alto impacto. En un daemon rootful, conceder acceso de administración equivale en términos prácticos a confiar privilegios muy amplios, capaces de afectar el host; incluso rootless puede comprometer los recursos del usuario. No entregues el socket Docker al backend web para que "administre" contenedores. Designa un actor de despliegue controlado, permisos reducidos en la medida soportada y verificación independiente. Separa identidad de CI de identidad runtime. Tampoco confíes en que un archivo de configuración del cliente garantice el endpoint: variables de entorno/contexto pueden dirigir a otro daemon. Confirma contexto antes de consultas o acciones. No se conecta al daemon en esta unidad.

## Consolidación práctica

Realiza el [laboratorio 02](laboratorios/02-runtime.md) con [código original](codigo/runtime.py). Compara perfil base con UID 0 y privileged true; no ejecutar perfil mutado. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R517, R519, R520, en [referencias](../../docs/referencias.md).
