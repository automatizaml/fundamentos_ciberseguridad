# 07 · Host Linux: baseline y seguridad de administración

El host es frontera compartida por contenedores y datos. Si el administrador del host se compromete, la mayoría de controles de aplicación no lo separan de secretos. Aplicar módulo 21: inventario, actualización, usuarios de servicio, SSH, sudo, systemd, permisos, firewall, NTP, journal, filesystem y backup.

Proceso seguro en VPS nuevo autorizado: snapshot inicial (no único backup), consola de proveedor accesible, cuenta admin no root con clave y permisos revisados, prueba de segunda sesión antes de endurecer SSH, parches en ventana, servicios mínimos, firewall con allowlist coherente con control cloud, prueba de acceso y reversión. No copiar reglas de un host ajeno, no cambiar acceso de producción desde este curso.

Usar una cuenta dedicada para el laboratorio, no agregarla indiscriminadamente al grupo docker: ese acceso puede equivaler a privilegios elevados de host. Si se usa Docker rootless, probar limitaciones y runtime específicos. La base Compose propone UID/GID de usuario no root y no usa socket Docker, pero el host sigue siendo dominante.

**Comprobación:** ejecutar en VM propia consultas id, ss -lnt, systemctl --failed, timedatectl, findmnt, stat. Documentar significado y versión. Un puerto escucha en loopback vs todas las interfaces, y Docker puede tener reglas de firewall distintas de procesos nativos. Verificar exposición mediante cliente autorizado de red de staging, no escaneo sin permiso. El [catálogo](anexos/C-catalogo-comandos.md) distingue consultas de cambios.
