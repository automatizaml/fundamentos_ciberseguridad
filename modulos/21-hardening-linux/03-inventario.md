# 03. Inventario de servicios, versiones y superficies de exposición

[Índice](README.md) · [Anterior](02-modelo-linux.md) · [Siguiente](04-usuarios.md)

### Inventariar antes de corregir

Una máquina puede tener una aplicación visible y múltiples dependencias no evidentes: SSH, socket de systemd, PostgreSQL, Redis, DNS local, Nginx, jobs, agentes de backup, Docker y túneles. Identifica servicio, propietario, propósito, identidad efectiva, rutas de config/datos, puerto o socket, redes permitidas, dependencias, secretos, servicio de arranque, versión y procedimiento de recuperación. No confundir una escucha con exposición pública: binding, firewall local, rutas, proveedor VPS, IPv4/IPv6, proxy, NAT y contenedores intervienen. Si escuchas en loopback, acceso local sigue siendo autoridad, y SSRF del módulo 19 puede importar.

| Observación | Qué mide | Qué no mide |
|---|---|---|
| uname -r | kernel en ejecución | kernel instalado pero no arrancado |
| /etc/os-release | distribución declarada | estado exacto de parches |
| lista de unidades | units cargadas/estado | procesos externos al manager |
| ss (consulta autorizada) | sockets visibles en namespace | exposición externa efectiva |
| dpkg-query | paquete instalado | runtime reiniciado con bibliotecas nuevas |
| findmnt | montajes visibles | ACL de aplicación |

En el entorno de aula se observan sólo versión de herramientas y propio proceso; no inventario de su VPS. En staging propio, empezar por consultas no mutadoras limitadas al servicio. No publicar salidas con nombres de clientes, IPs, rutas secretas, token o claves. Una revisión de dependencias del servicio no requiere volcar credenciales. En servicios Docker, inventario por contenedor e imagen digest; no docker inspect indiscriminado porque puede incluir variables sensibles. El módulo 22 continúa esa frontera.

### Dos inventarios distintos

Configuración declarada (unit file, config base/drop-ins, política y paquete) frente a estado efectivo (proceso lanzado, uid, runtime, sockets, mount, limits). Un cambio sin reload puede no aplicarse, un reload no garantiza reexec de todo y servicio activo no garantiza funcionalidad. Captura versión y fecha, indica fuente primaria, contexto de namespace o host y permisos de la consulta. Compara snapshots con baseline usando campos mínimos, no raw de hosts. Si aparece servicio desconocido, identifica dueño y dependencias antes de deshabilitar; no matar procesos por nombre ciegamente.

**Pregunta:** ss muestra escucha 0.0.0.0:5432. ¿Confirmaste acceso desde Internet? No; sí hay escucha en todas las interfaces IPv4 del namespace, pero exposición depende de otras capas. Aun así debe revisarse si DB debería ser privada.

## Práctica y comprobación

Realiza el [laboratorio 01](laboratorios/01-baseline.md) con [código original](codigo/baseline.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R438, R442, R443 en [referencias](../../docs/referencias.md).
