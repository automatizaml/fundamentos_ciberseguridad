# 03. VM, contenedor, microVM e aislamiento por hardware

[Índice](README.md) · [Anterior](02-arquitectura.md) · [Siguiente](04-oci.md)

**Objetivo observable:** explicar el mecanismo y sus límites; explica decisión de frontera según kernel y confianza, capacidad y dispositivos.

Una VM virtualiza CPU, memoria y dispositivos a través del hipervisor. En KVM, el kernel Linux aporta mecanismos de virtualización y un VMM como QEMU participa en dispositivos y gestión. El invitado dispone normalmente de su propio kernel, mientras que un contenedor Linux comparte el del host. Compartir kernel permite densidad y arranque rápido en muchos casos, pero también crea dependencia común frente a fallas de kernel. Una VM agrega otra frontera, no garantiza invulnerabilidad: existen hipervisor, dispositivos virtualizados, firmware y canal de administración.

| Aspecto | Contenedor Linux | VM convencional |
|---|---|---|
| Kernel | compartido con host Linux | independiente dentro del invitado |
| Empaquetado | capas de imagen y config | disco/imagen y SO invitado |
| Recursos | cgroups y scheduler | CPU virtual, RAM y almacenamiento |
| Parches | host más userspace imagen | host/hipervisor más SO invitado |
| Recuperación | redeploy y datos separados | aprovisionar/restore VM y datos |

Una microVM reduce el modelo de dispositivos respecto de VMs generales, según tecnología, y puede usar aislamiento de hardware. Un sandbox de userspace puede interponer una capa en syscalls. Son opciones a evaluar, no trucos universales ni promesas de seguridad sin medición. Para parsing de archivos de origen no confiable, un contenedor restringido es una capa y una VM dedicada puede reducir radio de impacto si se requiere una frontera más fuerte. Si todos los clientes usan un solo PostgreSQL multitenant dentro de contenedor, ninguno de estos mecanismos reemplaza RLS ni autorización por tenant.

Ejemplo de capacidad: VPS 8 GiB. Reserva del host 1,5 GiB. Tres servicios con 512 MiB cada uno y una DB con 2 GiB usan presupuesto de 3,5 GiB, quedarían 3 GiB nominales. Una VM adicional de 2 GiB dejaría ~1 GiB para picos, overhead y caché según unidades. No declares capacidad suficiente hasta medir consumo real. El modelo decide VM/revisar capacidad/contenedor; no calcula overhead real ni clasifica un proveedor.

## Consolidación práctica

Realiza el [laboratorio 01](laboratorios/01-virtualizacion.md) con [código original](codigo/virtualizacion.py). Caso sin capacidad para workload no confiable devuelve REVISAR_CAPACIDAD; no confiar automáticamente en contenedor. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R516, R521, R522, en [referencias](../../docs/referencias.md).
