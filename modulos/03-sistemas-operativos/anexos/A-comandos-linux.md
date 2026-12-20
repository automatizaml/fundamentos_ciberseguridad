# Anexo 03-A — Catálogo de comandos Linux y Bash

[Volver al módulo](../README.md) · [Windows](B-comandos-powershell.md) · [Recetas](D-recetas.md)

Referencia de consulta, no una lista para ejecutar en bloque. Sintaxis de Bash y utilidades GNU en Debian/Ubuntu. BusyBox, Alpine, macOS/BSD y distribuciones con diferente init o empaquetado pueden tener otras opciones. Revisa `man comando` o `comando --help` antes de usar. Si un comando no existe o no tienes permiso, registra «no observado». No se necesita sudo para los ejercicios del módulo.

**Claves:** O = observación/lectura, L = modifica exclusivamente laboratorio propio, C = consulta que puede requerir una herramienta instalada, permisos de lectura adicionales o un subsistema activo. Sin autorización específica, no amplíes el alcance. O no significa que la salida sea pública; una consulta puede revelar datos de red, nombres, rutas o configuración.

## Preparar ejemplos locales

Ejecuta los ejemplos con `$d` y `$f` en una sesión Bash de práctica propia, no en un directorio de producción:

```bash
umask 077
d="$(mktemp -d)"
f="$d/registro.txt"
printf 'registro de prueba\nsegunda linea\n' > "$f"
printf '%s\n' "$d"
```

Mantén variables entre comillas. En esta guía los comandos con rutas de sistema son solo consultas limitadas. La sesión de Bash y su umask son locales; no modifiques configuraciones del host. Al finalizar, elimina únicamente los nombres que creaste y elimina el directorio si está vacío (ver final).

## 1. Ayuda, terminal y entorno

| Tipo | Comando y ejemplo | Qué comprueba / precaución |
|---|---|---|
| O | `help cd` | Ayuda de la función interna Bash. |
| C | `man 1 stat` | Manual de utilidad; sección evita ambigüedad con syscall. |
| C | `apropos filesystem` | Busca temas del índice manual, si está instalado. |
| O | `type -a printf` | Diferencia función interna y ejecutable. |
| O | `command -v python3` | Qué ruta o comando resolvería la shell. |
| O | `bash --version` | Versión Bash; registra para reproducibilidad. |
| O | `uname -srm` | Kernel, release y máquina reportados; no es inventario físico. |
| O | `cat /etc/os-release` | Distribución y edición declaradas. |
| C | `hostnamectl status` | Metadatos de host con systemd-hostnamed; no publicar identidad del equipo. |
| O | `date -u '+%Y-%m-%dT%H:%M:%SZ'` | Hora UTC observada; no prueba sincronización. |
| O | `uptime` | Tiempo activo y carga; interpretar según el ámbito. |
| O | `pwd -P` | Ruta actual resolviendo enlaces físicos. |
| O | `printf '%s\n' "$SHELL"` | Shell declarada en entorno; puede no ser la shell actual. |
| O | `echo "$?"` | Estado del comando inmediatamente anterior; cero no implica integridad. |
| O | `locale` | Localización y codificación; puede influir en texto parseado. |
| L | `cd -- "$d"` | Cambia directorio actual de la shell, no archivos. |

## 2. Archivos y rutas

| Tipo | Comando y ejemplo | Qué comprueba / precaución |
|---|---|---|
| O | `ls -ld -- "$d" "$f"` | Modo, propietario y grupo del objeto sin listar todo el árbol. |
| O | `stat -c '%a %F %s' -- "$f"` | Modo octal, tipo y bytes; formato GNU. |
| C | `file -- "$f"` | Tipo inferido por contenido y otras heurísticas; no certifica inocuidad. |
| O | `basename -- "$f"` | Último componente del nombre. |
| O | `dirname -- "$f"` | Componente de directorio del nombre. |
| O | `realpath -- "$f"` | Ruta resuelta al momento de consulta; no garantiza ausencia de carreras. |
| O | `readlink -- "$f"` | Obtiene destino si es enlace simbólico; en archivo normal devuelve estado no exitoso. |
| C | `namei -l -- "$f"` | Componentes de ruta y modos; util-linux. |
| O | `find "$d" -maxdepth 1 -type f -print` | Archivos en ese directorio, no busca todo el disco. |
| O | `test -f "$f" && printf 'archivo\n'` | Prueba de tipo; el resultado puede cambiar entre operaciones. |
| O | `cat -- "$f"` | Muestra archivo sintético; no usar sobre secretos ni binarios desconocidos. |
| O | `head -n 1 -- "$f"` | Primera línea. |
| O | `tail -n 1 -- "$f"` | Última línea de prueba. |
| O | `wc -l -- "$f"` | Número de caracteres LF (líneas terminadas). |
| O | `wc -c < "$f"` | Número de bytes; distinto de caracteres. |
| O | `od -An -tx1 -- "$f"` | Representación hexadecimal de bytes. |
| O | `grep -nF 'registro' "$f"` | Coincidencia literal y número de línea. |
| O | `sed -n '1,2p' "$f"` | Imprime rango sin modificar archivo. |
| O | `awk '{print NR, length($0)}' "$f"` | Número de línea y longitud según awk/localización. |
| O | `sort -- "$f"` | Ordenación a salida; no modifica la fuente. |
| O | `sort -- "$f" \| uniq -c` | Agrupa líneas iguales contiguas tras ordenar. |
| O | `cut -d ' ' -f 1 "$f"` | Primera columna delimitada por espacio; no CSV general. |
| O | `tr '[:lower:]' '[:upper:]' < "$f"` | Transformación de entrada hacia salida. |
| O | `sha256sum -- "$f"` | Huella de bytes; requiere referencia confiable para integridad. |
| L | `cp -- "$f" "$d/copia.txt"` | Copia sintética; sobrescribe nombre destino si existe. |
| O | `cmp -- "$f" "$d/copia.txt"` | Comparación exacta tras copiar. |
| O | `diff -u -- "$f" "$d/copia.txt"` | Diferencias de texto; retorno 1 significa diferencia, no fallo de herramienta. |
| L | `touch -- "$d/marca.txt"` | Crea archivo vacío o actualiza tiempos. |
| L | `mkdir -- "$d/sub"` | Crea un directorio de prueba. |
| L | `rmdir -- "$d/sub"` | Elimina directorio solo si vacío. |
| L | `mv -- "$d/copia.txt" "$d/renombrado.txt"` | Renombra copia dentro del laboratorio; revisa destino. |
| L | `rm -- "$d/renombrado.txt"` | Elimina únicamente esa copia conocida; sin recursión. |

## 3. Identidad, permisos y políticas

| Tipo | Comando y ejemplo | Qué comprueba / precaución |
|---|---|---|
| O | `id` | UID, GID y grupos del propio contexto. |
| O | `id -u` | UID efectivo. |
| O | `id -g` | GID efectivo. |
| O | `id -G` | Identificadores de grupos. |
| O | `whoami` | Nombre asociado al UID efectivo. |
| O | `groups` | Grupos del usuario actual, según herramienta. |
| O | `umask` | Máscara de creación vigente. |
| L | `umask 077` | Cambia máscara de esta sesión, no del host; no cambia archivos existentes. |
| O | `stat -c '%a %u %g' -- "$f"` | Bits y UID/GID propietarios del archivo. |
| O | `test -r "$f" && echo legible` | Comprobación en contexto propio; no predice otra identidad ni garantiza futura apertura. |
| O | `test -w "$f" && echo escribible` | Prueba de capacidad de escritura reportada en contexto propio. |
| L | `chmod 640 -- "$f"` | Asigna bits clásicos solo al archivo ficticio. |
| L | `chmod u=rw,go= -- "$f"` | Establece 600 en archivo sintético; ACL puede verse afectada. |
| C | `getfacl -- "$f"` | ACL y derechos efectivos; paquete acl, montaje compatible. |
| C | `getcap -- "$f"` | Capabilities de archivo, si herramienta disponible; vacío es normal. |
| O | `grep -E '^(NoNewPrivs\|Seccomp):' /proc/self/status` | Campos del proceso grep (self), no los de toda la shell. |
| C | `getenforce` | Modo SELinux si está instalado. |
| C | `aa-status` | Estado AppArmor cuando existe; acceso parcial según permisos. |
| C | `ls -Z -- "$f"` | Etiqueta de seguridad si soportada. |
| C | `lsattr -- "$f"` | Atributos de sistema de archivos compatible; no equivale a DAC. |

## 4. Procesos, recursos y almacenamiento

| Tipo | Comando y ejemplo | Qué comprueba / precaución |
|---|---|---|
| O | `printf '%s\n' "$$"` | PID de shell principal, en Bash; subshells pueden diferir. |
| O | `ps -p "$$" -o pid,ppid,stat,comm` | Estado y padre de la shell. |
| O | `ps -u "$(id -u)" -o pid,stat,pcpu,pmem,comm` | Procesos del UID efectivo; no muestra argumentos. Solo equipo de práctica. |
| O | `grep -E '^(State\|Threads):' "/proc/$$/status"` | Estado e hilos de la shell en procfs Linux. |
| C | `top -b -n 1 -p "$$"` | Fotografía del proceso de shell; no concluye historia. |
| O | `jobs -l` | Trabajos de shell actual si control de tareas disponible. |
| O | `ulimit -n` | Límite blando de descriptores de la shell. |
| O | `ulimit -Hn` | Límite duro de descriptores. |
| O | `free -h` | Memoria reportada; columna available orienta margen, no certeza. |
| C | `vmstat 1 3` | Tres muestras de recursos; primera fila suele resumir desde arranque. |
| O | `cat /proc/loadavg` | Carga y tareas; no igual a porcentaje CPU. |
| C | `lscpu` | Arquitectura/CPU reportadas, puede ser virtualizada. |
| O | `nproc` | Procesadores disponibles según entorno. |
| O | `df -h -- "$d"` | Uso/capacidad del FS que contiene laboratorio. |
| O | `df -i -- "$d"` | Uso de inodos si aplica; puede agotarse con bytes libres. |
| O | `du -sh -- "$d"` | Uso estimado del directorio; bloques vs tamaño aparente. |
| C | `lsblk -o NAME,SIZE,TYPE,FSTYPE` | Dispositivos vistos por el entorno; omite seriales. |
| C | `findmnt -T "$d" -o TARGET,FSTYPE` | Montaje que contiene directorio. |
| C | `iostat -d 1 2` | Estadísticas de dispositivo, paquete sysstat; primera muestra puede ser acumulada. |
| O | `time sha256sum -- "$f"` | Tiempo de una tarea pequeña; no benchmark del servidor. |

## 5. Servicios, tareas y registros (solo lectura)

| Tipo | Comando y ejemplo | Qué comprueba / precaución |
|---|---|---|
| C | `systemctl --version` | Herramienta instalada; no prueba que PID 1 sea systemd. |
| C | `systemctl is-system-running` | Estado global reportado por gestor; puede devolver no cero. |
| C | `systemctl list-units --type=service --state=running --no-pager` | Servicios activos según gestor; no salud de app. |
| C | `systemctl list-unit-files --type=service --no-pager` | Archivos de unidad y estados de habilitación. |
| C | `systemctl is-active systemd-journald.service` | Estado de un servicio local de referencia. |
| C | `systemctl is-enabled systemd-journald.service` | Habilitación según unidad; static no significa avería. |
| C | `systemctl status systemd-journald.service --no-pager -n 3` | Resumen y últimos registros accesibles; redáctalos. |
| C | `systemctl show systemd-journald.service -p ActiveState -p SubState -p MainPID` | Propiedades acotadas, útiles para automatizar. |
| C | `systemctl list-dependencies systemd-journald.service --no-pager` | Dependencias de unidad, no toda dependencia de aplicación. |
| C | `systemctl list-timers --all --no-pager` | Timers del gestor y última/próxima activación. |
| C | `systemctl --user list-units --type=service --no-pager` | Gestor de servicios de usuario si existe. |
| C | `journalctl -u systemd-journald.service -n 10 --no-pager` | Últimos mensajes de servicio; visibilidad depende del usuario. |
| C | `journalctl -b -p warning -n 10 --no-pager` | Desde arranque, warning y prioridades más graves, cantidad acotada. |
| C | `journalctl --since '15 minutes ago' -n 10 --no-pager` | Eventos recientes accesibles; puede incluir datos privados. |
| C | `journalctl -u systemd-journald.service -n 5 -o json --no-pager` | Salida estructurada, no subir mensajes reales. |
| C | `journalctl --disk-usage` | Espacio usado por journald, no cobertura de auditoría. |
| C | `journalctl --list-boots --no-pager` | Arranques visibles; depende de retención. |
| C | `timedatectl status` | Hora, zona y sincronización reportadas. |
| C | `crontab -l` | Tareas cron propias; pueden contener datos sensibles, no compartir. |

## 6. Software y red local

| Tipo | Comando y ejemplo | Qué comprueba / precaución |
|---|---|---|
| O | `python3 --version` | Versión de intérprete disponible. |
| C | `dpkg-query -W bash coreutils` | Versiones instaladas Debian/Ubuntu. |
| C | `apt-cache policy bash` | Versión instalada y candidatas según caché local; no actualiza índices. |
| C | `apt list --upgradable` | Candidatas según índices existentes; no instala. |
| C | `rpm -q bash` | Paquete en distribuciones RPM; no instala. |
| C | `apk info -v bash` | Paquete en Alpine, si instalado. |
| C | `ip -brief address show` | Interfaces y direcciones propias; mantener evidencia privada. |
| C | `ip route show` | Tabla local de rutas; no verifica alcance remoto. |
| C | `ip -s link show` | Contadores de interfaces, acumulados. |
| C | `ss -ltn` | TCP en escucha, numérico; no escanea terceros. |
| C | `ss -lun` | UDP en escucha, numérico. |
| C | `ss -s` | Resumen de sockets en ámbito visible. |
| O | `cat /etc/resolv.conf` | Configuración resolutora visible; puede ser enlace gestionado. |
| C | `resolvectl status` | Configuración DNS del resolved activo, sin lanzar consulta externa. |

No se incluyen instrucciones de apertura de puertos, desactivación de controles, cambio de usuarios del host, instalación automática ni actualización de producción. Se abordarán tareas pertinentes en módulos posteriores con alcance, aprobación y rollback.

## Cierre seguro

Si ejecutaste los ejemplos anteriores, elimina solo los archivos que realmente creaste. Evita usar patrones recursivos o rutas vacías:

```bash
cd /
rm -f -- "$f" "$d/marca.txt" "$d/copia.txt" "$d/renombrado.txt"
# Si existe el subdirectorio vacío y no lo quitaste, usa rmdir "$d/sub".
rmdir -- "$d"
unset f d
```

Si rmdir falla, inspecciona la carpeta privada y decide qué hacer; no fuerces una eliminación recursiva. Consulte [referencias R15–R22, R30](../../../docs/referencias.md). Ejemplos de comandos seleccionados comprobados; el catálogo no fue ejecutado íntegramente.
