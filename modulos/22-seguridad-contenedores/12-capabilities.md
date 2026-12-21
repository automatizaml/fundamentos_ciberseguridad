# 12. Capabilities, bounding set, NNP y root mínimo

[Índice](README.md) · [Anterior](11-cgroups.md) · [Siguiente](13-seccomp-mac.md)

**Objetivo observable:** explicar el mecanismo y sus límites; explica qué condición evalúa cada UID/GID, NNP, rootfs, caps, namespace y seccomp.

Las capabilities dividen parte de los poderes privilegiados Linux. Process permitted, effective, inheritable, ambient y bounding tienen funciones distintas; el kernel decide en syscalls y otros checks. Un daemon puede configurar el conjunto inicial de un contenedor; el usuario efectivo 0 por sí solo no determina todas las capacidades ni debe ser la opción por defecto. Para un servicio web que escucha puerto alto y accede a almacenamiento limitado, un perfil que elimina todas las capacidades y añade sólo las justificadas suele ser una base conservadora. Probar aplicación y librerías: no toda carga funciona con el mismo conjunto.

NoNewPrivileges evita que execve adquiera privilegios nuevos por ciertos mecanismos, por ejemplo setuid/file capabilities, con semántica precisa del kernel; no elimina capacidades existentes y no limita syscall por sí solo. La política de sandbox debe combinar USER, cap_drop, NNP, seccomp, AppArmor/SELinux, read-only, montajes y red. Nunca uses privileged por comodidad cuando un servicio falla: revisar syscall, permiso, ruta y operación requerida en entorno controlado; prioriza corregir diseño.

Ejemplo de perfil de aula:
~~~text
UID/GID: 10001/10001
Capabilities: conjunto vacío
NNP: true
Rootfs: sólo lectura
Namespaces: privados previstos
Seccomp: perfil soportado por herramienta
~~~

El código runtime.py no implementa el runtime OCI y evalúa campos declarativos de fixture. El perfil no comprueba que se aplicó ninguna capability ni que el usuario posea los permisos de estado; en staging observa proceso y prueba función legítima y rechazo fuera del contrato. Evita convertir el puntaje en certificación.

## Consolidación práctica

Realiza el [laboratorio 02](laboratorios/02-runtime.md) con [código original](codigo/runtime.py). Compara perfil base con UID 0 y privileged true; no ejecutar perfil mutado. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R539, R540, R517, en [referencias](../../docs/referencias.md).
