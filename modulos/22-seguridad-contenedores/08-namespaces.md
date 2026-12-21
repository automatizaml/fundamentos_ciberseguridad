# 08. Namespaces Linux: PID, mount, UTS, IPC, network, user y cgroup

[Índice](README.md) · [Anterior](07-multiarch.md) · [Siguiente](09-pid1.md)

**Objetivo observable:** explicar el mecanismo y sus límites; verifica siete tipos de enlaces de /proc/self y que el UID propio se encuentra dentro de un rango.

Un namespace permite que procesos compartan o no una vista de una clase de recursos. PID controla números visibles y jerarquía de procesos; mount la tabla de montajes; network interfaces, rutas y sockets; UTS hostname; IPC mecanismos de IPC; user mapeos de UID/GID y contexto de capacidades; cgroup namespace vista de la jerarquía cgroup, no sus límites. Otros namespaces como time tienen propiedades específicas. El kernel compartido aplica las fronteras; no crea automáticamente un kernel por contenedor.

| Recurso | Namespace relevante | Ejemplo |
|---|---|---|
| PID 1 | PID | init/proceso principal del contenedor |
| /app | mount | rootfs y volumen |
| eth0 | net | interfaz y rutas del proceso |
| UID 0 | user | identidad dentro y traducción fuera |
| hostname | UTS | nombre independiente |
| cola IPC | IPC | visibilidad según namespace |

Una aplicación necesita usar sockets de su network namespace y podría acceder a un destino vía rutas permitidas; red separada no significa ausencia de comunicación. Un bind mount puede hacer visible un recurso externo independientemente de que exista mount namespace. Compartir namespaces host aumenta superficie; cada necesidad exige justificación y prueba. Cgroup namespace no pone una cuota por sí mismo; requiere controladores y valores efectivos.

La sonda namespaces.py consulta sólo enlaces /proc/self/ns/<tipo> y uid_map del proceso propio. Devuelve booleanos y cantidad de rangos, no IDs de namespaces de terceros. Esto verifica que los mecanismos de observación existen en ese kernel, NO que haya namespace nuevo o que la aplicación esté aislada. Para validar contenedor, compara evidencia de proceso y configuración con host en una VM de staging autorizada y usa operaciones sintéticas permitidas/rechazadas sin explorar otros procesos.

## Consolidación práctica

Realiza el [laboratorio 06](laboratorios/06-namespaces.md) con [código original](codigo/namespaces.py). No pruebes otros procesos; si tipo no existe, registra no observado. No es evidencia de aislamiento. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R520, R530, R531, en [referencias](../../docs/referencias.md).
