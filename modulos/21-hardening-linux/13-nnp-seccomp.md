# 13. NoNewPrivileges, seccomp y aislamiento de syscalls

[Índice](README.md) · [Anterior](12-capabilities.md) · [Siguiente](14-namespaces.md)

### El flag de no ganar privilegios

NoNewPrivileges Linux es atributo por hilo, heredado a hijos y preservado exec, una vez fijado no se desactiva. Su propósito: execve no debe conferir privilegios que proceso no tendría sin exec (por ejemplo cambios de setuid/file caps bajo reglas). No quita privilegios que ya existan, no filtra filesystem/red, no es sandbox completo. systemd NoNewPrivileges=yes aplica atributo a procesos de unidad según soporte. Puede impedir flujos legítimos que requieren elevar durante exec, por eso verificar tarea.

Seccomp filtra syscalls según programa BPF y política; puede limitar superficie de kernel expuesta. No sustituye autorización de archivo u objeto (no interpreta todo path/contenido), seccomp por sí no es sandbox completo. Modos y acciones de filtros dependen de kernel y runtime. Evitar copiar allowlist de syscalls de otro framework sin benchmark/llamadas reales, pues Python, OpenSSL y libs pueden requerir otras. En systemd SystemCallFilter y SystemCallArchitectures son directivas con semántica particular; seleccionar tras conocer procesos, tests positivos y negativos en staging. No aplicar en host ni probar formas de eludir el filtro.

### Demostración

No_new_privs.py crea proceso hijo Python, llama prctl PR_SET_NO_NEW_PRIVS(38,1) y PR_GET_NO_NEW_PRIVS(39), compara /proc/self/status NoNewPrivs 1. El hijo termina; no modifica padre, no intenta elevar ni ejecuta binario privilegiado. Esto es mecanismo kernel real; no demuestra que systemd aplica directiva a tu API. /proc propio comprueba modo Seccomp válido, no prueba conjunto de filtros ni política real. El entorno ya puede tener filtros de contenedor; no generalizar resultado.

**Pregunta:** ¿NoNewPrivileges impide que proceso ya con CAP_SYS_ADMIN use capacidad? No. Evita adquisición por exec según reglas; bounding y sets, identidad, LSM/seccomp y mounts complementan.

## Práctica y comprobación

Realiza el [laboratorio 12](laboratorios/12-no_new_privs.md) con [código original](codigo/no_new_privs.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R457, R458, R459 en [referencias](../../docs/referencias.md).
