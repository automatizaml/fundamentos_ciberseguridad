# 27. Compose de mínimo privilegio: perfil runtime completo

[Índice](README.md) · [Anterior](26-yaml.md) · [Siguiente](28-salud.md)

**Objetivo observable:** explicar el mecanismo y sus límites; explica qué condición evalúa cada UID/GID, NNP, rootfs, caps, namespace y seccomp.

Diseñar un servicio endurecido exige definir necesidades de escritura, montaje, identidad, CPU, memoria, procesos, señales, health y redes. El siguiente es un fragmento de intención que corresponde a campos comunes; revisar soporte exacto y aplicación efectiva.

~~~yaml
# fragmento aislado (sin imagen ni secrets, no despliegue)
user: "10001:10001"
read_only: true
cap_drop: [ALL]
security_opt: ["no-new-privileges:true"]
tmpfs: ["/tmp:rw,noexec,nosuid,size=16m"]
mem_limit: 256m
pids_limit: 64
cpus: 0.5
~~~

Noexec no impide toda interpretación de contenido; nosuid mitiga ciertos efectos de permisos, no elimina autoridad actual. Read_only no protege volumen rw; usuario no-root puede dañar los datos que legítimamente controla. No montar socket, /dev o directorios host salvo necesidad autorizada, acotada y comprobada. Evitar host network/PID/IPC para el servicio típico. Los perfiles por defecto de seccomp/MAC dependen de versión y plataforma. No asignar privileged o una capability amplia para solucionar fallo sin investigación.

Para un backend FastAPI, el puerto interno puede ser >1024 sin CAP_NET_BIND_SERVICE según configuración del entorno, proxy se encarga del tráfico externo. Directorio de estado preciso para archivos generados; DB no publica puerto. Ajusta worker count y pool de conexiones al cgroup; un límite pids no es tasa API. Para una cola con proceso pesado, separa servicio worker y límites. El taller scratch utiliza cuenta de 10001, rootfs read-only, cap_drop ALL, NNP, network_mode none y presupuestos bajos en una VM sin red. Observa cuatro booleanos; no prueba que los demás límites realmente se apliquen. Registra NO_EJECUTADO cuando no se puede.

## Consolidación práctica

Realiza el [laboratorio 02](laboratorios/02-runtime.md) con [código original](codigo/runtime.py). Compara perfil base con UID 0 y privileged true; no ejecutar perfil mutado. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R517, R541, R546, en [referencias](../../docs/referencias.md).
