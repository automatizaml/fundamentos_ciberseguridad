# 11 · Contenedores, aislamiento y runtime

Una imagen empaqueta código y dependencias; un contenedor es proceso con namespaces y controles del kernel. No es equivalente a una VM. read_only limita filesystem raíz pero no bind mounts ni tmpfs. cap_drop ALL reduce capacidades, no-new-privileges limita elevación, UID no root reduce privilegios; cada uno tiene supuestos y deben verificarse en el daemon.

La aplicación de referencia almacena DB/llaves en directorio privado; Compose monta sólo el directorio runtime, dejando credenciales ficticias de seed en archivo hermano. El usuario del contenedor se configura con UID/GID non-root del host para permisos del sandbox; no generalizar a Windows/macOS o userns remap sin prueba. No montar socket Docker ni modo privilegiado. API no publica puerto host. Prometheus usa tmpfs de aula; no es estrategia durable de monitoreo.

El Dockerfile usa tags y versiones de paquete observadas en local; **falta** fijar digest de imagen y lock con hashes y comprobar advisories y construcción. No instalar una versión por ser «la última» sin evaluación. La imagen candidata no se construyó en este entorno. CI de referencia tampoco se instaló como workflow activo.

Distinguir inspección de YAML (local) de docker compose config, build, runtime, control de user/caps/rootfs efectivos y límites cgroup (staging). Validar también servicio no privilegiado, healthcheck y reinicio, observando que el backup/restore no dependa de ciclo de vida del contenedor.
