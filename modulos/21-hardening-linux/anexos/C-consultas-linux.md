# Anexo C — Catálogo Linux de consultas y preflight

**NO EJECUTADO:** referencia para VM propia y expresamente autorizada con ficheros/unidades sintéticas preexistentes; no es un script ni una secuencia para ejecutar de golpe. No buscar datos reales; no exportar resultados crudos, secretos o logs completos. Comandos con sudo requieren autorización explícita, consola, alcance y permisos; pueden autenticar y registrar eventos. Revisar versión, disponibilidad, código de salida y man local. No instalar herramientas para completar este catálogo en el host.

## Identidad y versión

| ID | Comando | Propósito y límite |
|---:|---|---|
| C001 | `uname -r` | Kernel en ejecución; no versión de paquete. |
| C002 | `uname -m` | Arquitectura; determina ABI. |
| C003 | `cat /etc/os-release` | Edición de la VM sin datos de usuario. |
| C004 | `id -u` | UID efectivo propio. |
| C005 | `id -g` | GID efectivo propio. |
| C006 | `id -G` | Grupos propios numéricos. |
| C007 | `getent passwd "$(id -u)"` | Registro NSS propio; no lista global ni secreto. |
| C008 | `getent group "$(id -g)"` | Grupo previsto; limitar salida. |
| C009 | `umask` | Máscara de shell actual, no del servicio. |
| C010 | `systemd --version` | Edición instalada; no servicios. |
| C011 | `bash --version` | Versión shell. |
| C012 | `python3 --version` | Versión intérprete. |
| C013 | `dpkg --version` | Versión comparador. |
| C014 | `ssh -V` | Versión cliente, no servidor. |
| C015 | `man 5 login.defs` | Valores; no equivalen a PAM efectivo. |
| C016 | `man 5 pam.conf` | Controles de una pila. |
| C017 | `man 5 nsswitch.conf` | Orden de fuentes NSS. |
| C018 | `man 7 credentials` | Identidades de proceso/kernel. |

## Rutas y permisos

| ID | Comando | Propósito y límite |
|---:|---|---|
| C019 | `stat -c '%a %u %g %s %F' ./fixture.txt` | Solo archivo propio preparado por alumno. |
| C020 | `stat -c '%i %h' ./fixture.txt` | Inode y hardlinks; no prueba ACL. |
| C021 | `ls -ld ./fixture-dir` | Metadatos directorio de fixture. |
| C022 | `ls -l ./fixture.txt` | Modo y propietario; '+' puede indicar ACL. |
| C023 | `namei -l ./fixture-dir/fixture.txt` | Permisos de componentes de ruta propia. |
| C024 | `readlink ./fixture-link` | Destino de enlace propio; no seguir a secretos. |
| C025 | `realpath -e ./fixture.txt` | Nombre canonicalizado; susceptible a carrera si luego se abre. |
| C026 | `getfacl -p ./fixture.txt` | ACL propia; herramienta opcional. |
| C027 | `getfacl -p ./fixture-dir` | Máscara/default ACL de directorio. |
| C028 | `find ./fixture-dir -maxdepth 1 -type f -printf '%m %f\n'` | Inventario acotado; solo nombres sintéticos. |
| C029 | `test -r ./fixture.txt` | Resultado efectivo para proceso propio; no otro actor. |
| C030 | `test -w ./fixture.txt` | Capacidad de escritura observada; no escribe. |
| C031 | `test -x ./fixture-dir` | Búsqueda de directorio; no lectura. |
| C032 | `sha256sum ./fixture.txt` | Hash de contenido sintético. |
| C033 | `cmp -s ./fixture.txt ./fixture-copy.txt` | Compara dos fixtures; retorno 0 si iguales. |
| C034 | `man 7 path_resolution` | Resolución por kernel. |
| C035 | `man 5 acl` | Reglas de selección y máscara. |
| C036 | `man 2 openat` | Apertura relativa. |
| C037 | `man 2 openat2` | Restricciones de resolución; disponibilidad según kernel. |
| C038 | `man 2 rename` | Publicación atómica bajo condiciones. |
| C039 | `man 2 fsync` | Persistencia, distinguir directorio. |
| C040 | `man 2 flock` | Bloqueos cooperativos. |

## Procesos y recursos

| ID | Comando | Propósito y límite |
|---:|---|---|
| C041 | `ps -p "$$" -o pid,ppid,euid,egid,stat,comm` | Solo shell propio; no argumentos sensibles. |
| C042 | `grep -E '^(NoNewPrivs\|Seccomp\|Seccomp_filters):' /proc/self/status` | Estado de grep, no servicio ni shell. |
| C043 | `grep -E '^(CapInh\|CapPrm\|CapEff\|CapBnd\|CapAmb):' /proc/self/status` | Proceso consultante; no capacidad ajena. |
| C044 | `ulimit -Sn` | Límite blando de fd en shell. |
| C045 | `ulimit -Hn` | Límite duro de fd. |
| C046 | `ulimit -Sc` | Core dump soft limit. |
| C047 | `ulimit -Su` | Procesos soft limit; semántica depende del usuario. |
| C048 | `cat /proc/self/cgroup` | Cgroup del proceso consultante. |
| C049 | `stat -f -c '%T' /sys/fs/cgroup` | Tipo de filesystem cgroup; no límites. |
| C050 | `findmnt -t cgroup2` | Jerarquía montada, no aislamiento. |
| C051 | `man 7 capabilities` | Conjuntos y efectos. |
| C052 | `man 2 getrlimit` | Límites de recursos. |
| C053 | `man 7 namespaces` | Tipos de namespaces. |
| C054 | `man 5 proc_pid_status` | Campos del proceso. |

## Montajes y kernel

| ID | Comando | Propósito y límite |
|---:|---|---|
| C055 | `findmnt -T ./fixture-dir -o TARGET,FSTYPE,OPTIONS` | Filesystem de directorio propio; no compartir opciones sensibles. |
| C056 | `df -h ./fixture-dir` | Capacidad de filesystem de fixture. |
| C057 | `df -i ./fixture-dir` | Inodos disponibles. |
| C058 | `du -sh ./fixture-dir` | Espacio de datos sintéticos. |
| C059 | `sysctl fs.protected_symlinks` | Valor actual; no aplica cambios. |
| C060 | `sysctl fs.protected_hardlinks` | Restricción hardlinks. |
| C061 | `sysctl kernel.dmesg_restrict` | Acceso a buffer kernel. |
| C062 | `sysctl kernel.kptr_restrict` | Restricción de punteros; validar distribución. |
| C063 | `sysctl net.ipv4.ip_forward` | Forwarding efectivo IPv4. |
| C064 | `sysctl net.ipv6.conf.all.forwarding` | Forwarding v6; puede afectar routers. |
| C065 | `man 5 fstab` | Formato y opciones. |
| C066 | `man 8 findmnt` | Consulta de mounts. |
| C067 | `man 8 sysctl` | Lectura/escritura; usar solo lectura de lista. |

## SSH y sudo

| ID | Comando | Propósito y límite |
|---:|---|---|
| C068 | `ssh -G -F ./config-aula aula` | Config propia sin Match exec, canonicalización ni includes externos; sin red. |
| C069 | `ssh-keygen -lf ./aula.pub` | Fingerprint de clave pública propia. |
| C070 | `man ssh_config` | Cliente, Host, Match. |
| C071 | `man sshd_config` | Servidor, Include, Match. |
| C072 | `man sshd` | Opciones -t/-T; no arrancar. |
| C073 | `man ssh-keygen` | Formatos, huellas y claves. |
| C074 | `sudo -l` | Solo cuenta propia y VM autorizada; puede solicitar auth/registrar evento; no elevación de comando. |
| C075 | `sudo -n -l` | Misma consulta no interactiva; fallo si requiere autenticación. |
| C076 | `sudo sshd -t` | Preflight autorizado de configuración propia en staging con prerequisites; no daemon inicio. |
| C077 | `sudo sshd -T` | Configuración efectiva de staging; revisar local y minimizar exportación. |
| C078 | `sudo visudo -c` | Validación de sudoers instalado y permisos en VM; no editor ni cambio. |
| C079 | `man sudoers` | Política, argumentos y precedencia. |
| C080 | `man visudo` | Validación segura. |

## systemd

| ID | Comando | Propósito y límite |
|---:|---|---|
| C081 | `systemd-analyze verify --man=no --generators=no --recursive-errors=no ./aula-verify.service` | Sólo unit sintético de código con flags soportados; no arranque. |
| C082 | `systemctl is-active api-aula.service` | Solo unidad de staging ya desplegada; retorno no cero no es error de consulta. |
| C083 | `systemctl is-enabled api-aula.service` | Habilitación, no salud. |
| C084 | `systemctl show api-aula.service -p LoadState -p ActiveState -p SubState` | Estados del manager. |
| C085 | `systemctl show api-aula.service -p FragmentPath -p DropInPaths` | Composición de fichero; no valores de secreto. |
| C086 | `systemctl show api-aula.service -p User -p Group -p DynamicUser` | Identidad configurada; no proceso. |
| C087 | `systemctl show api-aula.service -p NoNewPrivileges -p PrivateTmp` | Restricciones declaradas. |
| C088 | `systemctl show api-aula.service -p ProtectSystem -p ProtectHome` | Acceso fs declarado. |
| C089 | `systemctl show api-aula.service -p CapabilityBoundingSet` | Capacidades configuradas. |
| C090 | `systemctl show api-aula.service -p NRestarts -p Result -p ExecMainStatus` | Fallos/reinicio; un snapshot no tendencia. |
| C091 | `systemctl show api-aula.service -p MainPID -p ControlGroup` | Identidad de proceso y cgroup de unidad propia. |
| C092 | `systemctl show api-aula.service -p MemoryCurrent -p MemoryHigh -p MemoryMax` | Límites y uso, no peak histórico. |
| C093 | `systemctl show api-aula.service -p TasksCurrent -p TasksMax` | Procesos/hilos cgroup. |
| C094 | `systemctl show api-aula.service -p CPUQuotaPerSecUSec -p CPUWeight` | Cuota y peso. |
| C095 | `systemctl show api-aula.service -p LimitNOFILE -p UMask` | Configuración no necesariamente efectiva. |
| C096 | `systemctl show backup-aula.timer -p LastTriggerUSec -p NextElapseUSecRealtime` | Disparos, no resultado de job. |
| C097 | `systemd-analyze calendar 'Mon..Fri 02:00:00 UTC'` | Calendario; no programa timer. |
| C098 | `systemd-analyze security api-aula.service` | Heurística de exposición sin arrancar; no certificar. |
| C099 | `man systemd.unit` | Dependencias. |
| C100 | `man systemd.service` | Inicio y reinicio. |
| C101 | `man systemd.exec` | Sandbox y credenciales. |
| C102 | `man systemd.resource-control` | cgroup. |
| C103 | `man systemd.timer` | Disparos. |

## Red y MAC

| ID | Comando | Propósito y límite |
|---:|---|---|
| C104 | `ip -brief link show dev lo` | Única interfaz loopback de VM. |
| C105 | `ip -brief address show dev lo` | Direcciones loopback. |
| C106 | `ss -lnt '( sport = :443 )'` | Listener HTTPS en VM propia; no escanea. |
| C107 | `ss -lnt '( sport = :22 )'` | Listener SSH; no conecta. |
| C108 | `ss -lnt '( sport = :5432 )'` | Binding PostgreSQL; no autorización. |
| C109 | `ss -lnu '( sport = :53 )'` | Listener DNS UDP. |
| C110 | `sudo ufw status verbose` | Consulta autorizada local; no reglas nuevas. |
| C111 | `sudo nft list tables` | Inventario tablas local; no volcar global fuera de VM. |
| C112 | `sudo nft list chain inet filtro_aula entrada` | Solo cadena nominal de staging previamente creada. |
| C113 | `sudo aa-status` | Estado AppArmor local; no modificar perfiles. |
| C114 | `man nft` | Sintaxis según versión. |
| C115 | `man ufw` | Interfaz de consulta. |
| C116 | `man apparmor` | LSM y perfiles. |

## Parches

| ID | Comando | Propósito y límite |
|---:|---|---|
| C117 | `dpkg-query -W -f='${Package} ${Version}\n' openssh-server` | Paquete específico no todos; posible ausente. |
| C118 | `dpkg-query -W -f='${Package} ${Version}\n' systemd` | Paquete específico. |
| C119 | `apt-cache policy openssh-server` | Cache local; vigencia desconocida sin refresh autorizado. |
| C120 | `apt-cache policy linux-image-generic` | Metapaquete Ubuntu si instalado. |
| C121 | `apt list --upgradable` | Vista cache; no red ni instalación, minimiza exportación. |
| C122 | `apt-get -s upgrade` | Simulación de paquetes; solo VM, no instala; resolución puede diferir. |
| C123 | `dpkg --compare-versions '1.0~rc1' lt '1.0'` | Comparación sintética; no representa aviso real. |
| C124 | `dpkg --compare-versions '1:2.0-1' gt '2.0-3'` | Epoch sintético. |
| C125 | `test -e /var/run/reboot-required` | Indicador Ubuntu cuando existe; ausencia no prueba. |
| C126 | `man apt-secure` | Cadena de confianza. |
| C127 | `man apt-get` | Simulación y operaciones; no instalar. |
| C128 | `man dpkg` | Comparación de versiones. |

## Auditoría y tiempo

| ID | Comando | Propósito y límite |
|---:|---|---|
| C129 | `journalctl -u api-aula.service -n 5 --no-pager -o short-iso-precise` | Solo VM y logs de fixture; revisar privacidad. |
| C130 | `journalctl -u api-aula.service -b -p err -n 5 --no-pager` | Errores recientes unidad; omite mensajes de otra prioridad. |
| C131 | `journalctl -u api-aula.service --since '-5 min' -n 10 --no-pager -o json` | Ventana sintética; JSON puede contener secretos; no exportar crudo. |
| C132 | `journalctl --disk-usage` | Espacio global VM aula; no borra. |
| C133 | `journalctl --list-boots --no-pager` | Arranques, sensibilidades de IDs. |
| C134 | `sudo auditctl -s` | Estado y lost/backlog; no reglas. |
| C135 | `sudo auditctl -l` | Reglas VM autorizada; no cambio. |
| C136 | `sudo ausearch -k aula -ts recent` | Solo clave de fixture ya definida; datos potencialmente sensibles. |
| C137 | `timedatectl show -p NTPSynchronized -p Timezone` | Estado y zona; no exactitud. |
| C138 | `timedatectl timesync-status` | Si systemd-timesyncd; no cambia reloj. |
| C139 | `date -u '+%Y-%m-%dT%H:%M:%SZ'` | Hora UTC actual VM. |
| C140 | `man journald.conf` | Retención y rate limiting. |
| C141 | `man journalctl` | Filtros. |
| C142 | `man auditctl` | Reglas; consulta únicamente. |
| C143 | `man ausearch` | Correlación. |
| C144 | `man logrotate` | Rotación; no ejecutar sobre configuración host. |

## Respaldo propio

| ID | Comando | Propósito y límite |
|---:|---|---|
| C145 | `tar -tf ./backup-aula.tar` | Solo tar propio generado, lista no extrae. |
| C146 | `tar -tvf ./backup-aula.tar` | Metadatos de miembros cerrados; no extrae. |
| C147 | `sha256sum ./backup-aula.tar` | Hash del archivo conocido, no autenticidad. |
| C148 | `stat -c '%a %s %y' ./backup-aula.tar` | Modo, tamaño, fecha de archivo propio. |
| C149 | `man tar` | Miembros y formatos; no extraer material externo. |

Total: 149 referencias no ejecutadas.
