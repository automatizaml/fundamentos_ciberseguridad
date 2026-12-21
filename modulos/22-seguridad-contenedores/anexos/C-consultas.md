# Anexo C — Catálogo amplio de Docker, Compose y supply chain

**NO EJECUTADO.** Sintaxis de referencia, sólo VM de laboratorio expresamente autorizada, con contexto verificado, proyecto/servicios sintéticos preexistentes, herramientas y edición local comprobadas. No ejecutar como script ni instalar herramientas en producción. Todos son consultas, ayuda, inventario o validación estática; algunos acceden al daemon, pueden consultar estado sensible o requerir permisos. No publicar secretos, configuración efectiva completa, logs crudos, endpoints, argumentos ni datos de otros proyectos. Ayuda/versión no garantiza disponibilidad en instalación. Los pasos que crean recursos se encuentran separados en el taller de sonda.

## Versión y contexto

| ID | Consulta | Resultado / precaución |
|---:|---|---|
| C001 | `docker --version` | Versión CLI; no prueba daemon. |
| C002 | `docker version` | CLI/API/Engine de VM autorizada; sí consulta daemon. |
| C003 | `docker compose version` | Plugin Compose instalado. |
| C004 | `docker buildx version` | Plugin Buildx disponible. |
| C005 | `docker context show` | Nombre de contexto; verificar overrides y endpoint antes de consultar. |
| C006 | `docker context ls --format '{{.Name}}'` | Nombres contextos; no seleccionar ni exportar endpoints. |
| C007 | `docker context inspect aula22 --format '{{.Name}}'` | Contexto específico preexistente; no asumir que es seguro. |
| C008 | `docker info --format '{{.ServerVersion}}'` | Versión daemon autorizado. |
| C009 | `docker info --format '{{.Driver}}'` | Storage driver; comprobar image store/snapshotter por edición. |
| C010 | `docker info --format '{{.CgroupVersion}}'` | Versión cgroup daemon. |
| C011 | `docker info --format '{{.CgroupDriver}}'` | Driver cgroup. |
| C012 | `docker info --format '{{json .SecurityOptions}}'` | Opciones reportadas; no enforcement por servicio. |
| C013 | `docker info --format '{{.LoggingDriver}}'` | Driver por defecto; puede diferir por servicio. |
| C014 | `docker info --format '{{.OSType}}/{{.Architecture}}'` | OS/arch daemon, no cliente. |
| C015 | `docker run --help` | Sintaxis local sin iniciar. |
| C016 | `docker inspect --help` | Opciones consulta. |
| C017 | `docker compose config --help` | Preflight; evitar salida resuelta de secretos. |
| C018 | `docker buildx build --help` | Sintaxis build; no ejecuta build. |

## Inventario acotado

| ID | Consulta | Resultado / precaución |
|---:|---|---|
| C019 | `docker ps --filter label=com.docker.compose.project=aula22 --format '{{.Names}} {{.Status}}'` | Sólo proyecto sintético. |
| C020 | `docker ps -a --filter label=com.docker.compose.project=aula22 --format '{{.Names}} {{.Status}}'` | Incluye detenidos; estado no salud. |
| C021 | `docker compose -p aula22 -f compose.yaml ps --all` | Proyecto ficticio exclusivamente. |
| C022 | `docker compose -p aula22 -f compose.yaml ps --services` | Nombres servicio. |
| C023 | `docker compose -p aula22 -f compose.yaml images` | Imágenes del proyecto; tag no prueba digest. |
| C024 | `docker compose -p aula22 -f compose.yaml top api` | Sólo procesos de servicio ficticio; argumentos pueden incluir datos, no exportar. |
| C025 | `docker image ls --filter reference='aula-sonda:local' --format '{{.ID}} {{.Tag}} {{.Size}}'` | Imagen fixture local. |
| C026 | `docker image inspect aula-sonda:local --format '{{.Id}}'` | ID local, no necesariamente digest de manifest. |
| C027 | `docker image inspect aula-sonda:local --format '{{json .RepoDigests}}'` | Digests registry si existen; local puede vacío. |
| C028 | `docker image inspect aula-sonda:local --format '{{.Os}}/{{.Architecture}}'` | Plataforma de imagen. |
| C029 | `docker image inspect aula-sonda:local --format '{{.Config.User}}'` | Default USER; runtime puede override. |
| C030 | `docker image inspect aula-sonda:local --format '{{json .RootFS.Layers}}'` | DiffIDs según store; no contenido capa. |
| C031 | `docker image inspect aula-sonda:local --format '{{.Size}}'` | Tamaño reportado en bytes; no uso único por deduplicación. |
| C032 | `docker image inspect aula-sonda:local --format '{{json .Config.Entrypoint}}'` | Sólo sonda sintética; en reales no exportar argumentos. |
| C033 | `docker container inspect aula22-api-1 --format '{{.Image}}'` | ID de imagen exacto runtime. |

## Runtime

| ID | Consulta | Resultado / precaución |
|---:|---|---|
| C034 | `docker container inspect aula22-api-1 --format '{{.Config.User}}'` | Usuario efectivo configurado, no proceso Linux. |
| C035 | `docker container inspect aula22-api-1 --format '{{.HostConfig.Privileged}}'` | Privileged esperado false. |
| C036 | `docker container inspect aula22-api-1 --format '{{.HostConfig.ReadonlyRootfs}}'` | Root FS declarado read-only. |
| C037 | `docker container inspect aula22-api-1 --format '{{json .HostConfig.CapDrop}}'` | CapDrop declarado. |
| C038 | `docker container inspect aula22-api-1 --format '{{json .HostConfig.CapAdd}}'` | Añadidas; revisar necesidad. |
| C039 | `docker container inspect aula22-api-1 --format '{{json .HostConfig.SecurityOpt}}'` | NNP/seccomp/MAC configuración. |
| C040 | `docker container inspect aula22-api-1 --format '{{.HostConfig.NetworkMode}}'` | Modo de red. |
| C041 | `docker container inspect aula22-api-1 --format '{{.HostConfig.PidMode}}'` | PID mode; host implica revisión. |
| C042 | `docker container inspect aula22-api-1 --format '{{.HostConfig.IpcMode}}'` | IPC mode. |
| C043 | `docker container inspect aula22-api-1 --format '{{.HostConfig.UsernsMode}}'` | Contexto userns declarado. |
| C044 | `docker container inspect aula22-api-1 --format '{{.AppArmorProfile}}'` | Perfil reportado, no prueba real. |
| C045 | `docker container inspect aula22-api-1 --format '{{.HostConfig.Memory}}'` | Límite bytes; 0 tiene semántica motor. |
| C046 | `docker container inspect aula22-api-1 --format '{{.HostConfig.MemorySwap}}'` | Config memory+swap según flags. |
| C047 | `docker container inspect aula22-api-1 --format '{{.HostConfig.NanoCpus}}'` | CPU configurada. |
| C048 | `docker container inspect aula22-api-1 --format '{{.HostConfig.CpuQuota}}/{{.HostConfig.CpuPeriod}}'` | Cuota/período; modos alternativos pueden usar NanoCpus. |
| C049 | `docker container inspect aula22-api-1 --format '{{.HostConfig.CpuShares}}'` | Peso/shares configurado. |
| C050 | `docker container inspect aula22-api-1 --format '{{.HostConfig.PidsLimit}}'` | Límite tareas declarado. |
| C051 | `docker container inspect aula22-api-1 --format '{{json .HostConfig.Ulimits}}'` | Límites proceso previstos. |
| C052 | `docker container inspect aula22-api-1 --format '{{.HostConfig.Init}}'` | Config init, no salud. |
| C053 | `docker container inspect aula22-api-1 --format '{{.State.Status}}'` | Estado runtime. |
| C054 | `docker container inspect aula22-api-1 --format '{{.State.ExitCode}}'` | Código salida. |
| C055 | `docker container inspect aula22-api-1 --format '{{.State.OOMKilled}}'` | Indicio de OOM; correlacionar eventos. |
| C056 | `docker container inspect aula22-api-1 --format '{{.RestartCount}}'` | Reinicios; tendencia importante. |
| C057 | `docker container inspect aula22-api-1 --format '{{.HostConfig.RestartPolicy.Name}}'` | Política configurada. |
| C058 | `docker container inspect aula22-api-1 --format '{{if .State.Health}}{{.State.Health.Status}}{{else}}no-healthcheck{{end}}'` | Estado health si existe, no mensajes. |
| C059 | `docker container inspect aula22-api-1 --format '{{.HostConfig.LogConfig.Type}}'` | Driver logs, no contenido. |
| C060 | `docker container stats --no-stream --format '{{.Name}} {{.CPUPerc}} {{.MemUsage}} {{.PIDs}}' aula22-api-1` | Snapshot de recurso propio. |

## Red e interfaces

| ID | Consulta | Resultado / precaución |
|---:|---|---|
| C061 | `docker network ls --filter label=com.docker.compose.project=aula22 --format '{{.Name}} {{.Driver}}'` | Redes del proyecto. |
| C062 | `docker network inspect aula22_front --format '{{.Driver}} {{.Internal}}'` | Tipo e internal. |
| C063 | `docker network inspect aula22_front --format '{{range .Containers}}{{.Name}} {{end}}'` | Nombres de miembros ficticios. |
| C064 | `docker network inspect aula22_datos --format '{{.EnableIPv6}}'` | Estado IPv6 de red, no firewall. |
| C065 | `docker container inspect aula22-api-1 --format '{{range $k, $v := .NetworkSettings.Networks}}{{$k}} {{end}}'` | Pertenencia de servicio. |
| C066 | `docker container inspect aula22-api-1 --format '{{json .NetworkSettings.Ports}}'` | Binding efectivo, no acceso externo. |
| C067 | `docker port aula22-api-1` | Publicaciones host; no escaneo. |
| C068 | `docker compose -p aula22 -f compose.yaml port proxy 8443` | Binding proxy de fixture si configurado. |
| C069 | `ss -lnt '( sport = :8443 )'` | Listener seleccionado propio, sin tráfico. |
| C070 | `ss -lnt '( sport = :5432 )'` | DB objetivo de fixture, no conectividad. |
| C071 | `ip -brief link show dev lo` | Loopback del host de VM. |
| C072 | `sudo nft list tables` | Consulta autorizada VM, no reglas nuevas. |
| C073 | `sudo ufw status verbose` | Consulta no prueba tráfico Docker; privilegio explícito. |

## Almacenamiento

| ID | Consulta | Resultado / precaución |
|---:|---|---|
| C074 | `docker volume ls --filter label=com.docker.compose.project=aula22 --format '{{.Name}} {{.Driver}}'` | Sólo volúmenes proyecto fixture. |
| C075 | `docker volume inspect aula22_docs --format '{{.Driver}} {{.Scope}}'` | Driver/scope, no ruta host. |
| C076 | `docker container inspect aula22-api-1 --format '{{range .Mounts}}{{.Type}} {{.Destination}} rw={{.RW}} {{end}}'` | Tipos, destino, rw; no source secrets. |
| C077 | `docker container diff aula22-api-1` | Cambios rootfs sólo fixture; no incluye todos mounts ni secret export. |
| C078 | `docker system df` | Capacidad agregada VM dedicada; no borra. |
| C079 | `df -h .` | Capacidad filesystem de staging. |
| C080 | `df -i .` | Inodos; no eliminar. |
| C081 | `stat -c '%u %g %a %s' ./probe` | Metadatos fixture C compilado. |
| C082 | `sha256sum ./probe` | Digest binario propio, no firma. |
| C083 | `tar -tf ./backup-aula.tar` | Lista sólo tar propio conocido; no extraer. |

## Compose preflight

| ID | Consulta | Resultado / precaución |
|---:|---|---|
| C084 | `docker compose -p aula22 -f compose.yaml config --quiet` | Sintaxis config ficticia; no inicia. |
| C085 | `docker compose -p aula22 -f compose.yaml config --services` | Servicios compuestos. |
| C086 | `docker compose -p aula22 -f compose.yaml config --networks` | Nombres lógicos redes. |
| C087 | `docker compose -p aula22 -f compose.yaml config --volumes` | Nombres lógicos volúmenes. |
| C088 | `docker compose -p aula22 -f compose.yaml config --images` | Referencias de imagen del fixture; no pull. |
| C089 | `docker compose -p aula22 -f compose.yaml -f compose.override.yaml config --quiet` | Merge del fixture; no ejecutar override real ajeno. |
| C090 | `docker compose -p aula22 -f compose.yaml config --profiles` | Profiles declarados. |
| C091 | `docker compose -p aula22 -f compose.yaml config --hash` | Hashes de config según CLI, no digests imagen. |

## Build y artefactos

| ID | Consulta | Resultado / precaución |
|---:|---|---|
| C092 | `docker buildx ls` | Builders de VM dedicada, revisar localmente no exportar endpoints. |
| C093 | `docker buildx inspect aula-builder` | Builder preexistente propio, no bootstrap ni inicio. |
| C094 | `docker buildx du --builder aula-builder` | Caché propio; no prune. |
| C095 | `docker buildx imagetools inspect --help` | Sintaxis de consulta registry; no invocar destino. |
| C096 | `docker buildx build --check --help` | Consultar disponibilidad únicamente. |
| C097 | `docker compose build --help` | Referencias --sbom/--provenance según versión. |
| C098 | `docker manifest inspect --help` | Consulta ayuda sin registry. |
| C099 | `readelf -h ./probe` | Arquitectura/ELF fixture propio. |
| C100 | `readelf -l ./probe` | Segmento INTERP y program headers. |
| C101 | `file ./probe` | Clasificación; no ejecutar binario desconocido. |
| C102 | `gcc --version` | Toolchain local. |
| C103 | `sha256sum ./Dockerfile` | Hash contextual, no autenticidad. |
| C104 | `git rev-parse HEAD` | Commit de repo sintético, no fuente de release sin aprobación. |
| C105 | `git status --porcelain` | Working tree repo fixture. |
| C106 | `git log -1 --format=%H` | Commit actual; no mensaje. |
| C107 | `git show -s --format=%P HEAD` | Padres. |
| C108 | `git diff --stat HEAD^ HEAD` | Resumen de cambios propios, no secretos. |
| C109 | `git verify-commit --help` | Ayuda; firma de commits si configurada. |

## Supply chain

| ID | Consulta | Resultado / precaución |
|---:|---|---|
| C110 | `syft version` | Versión de generador, no escaneo. |
| C111 | `syft scan --help` | Targets/modelos de catálogo; no escaneo. |
| C112 | `grype version` | Versión scanner. |
| C113 | `grype db status` | Estado local DB; no actualizar. |
| C114 | `grype --help` | Sintaxis y targets. |
| C115 | `trivy --version` | Versión. |
| C116 | `trivy image --help` | Flags, comprobar offline según versión. |
| C117 | `trivy sbom --help` | Scanner de SBOM, no se ejecuta. |
| C118 | `cosign version` | Edición (v2/v3 pueden variar). |
| C119 | `cosign verify --help` | Identidad, issuer, digest, bundle y trust. |
| C120 | `cosign verify-blob --help` | Verificación de blob; no firma. |
| C121 | `cosign verify-attestation --help` | Attestation; no registry real. |
| C122 | `oras version` | Versión CLI opcional; no registry. |
| C123 | `oras discover --help` | Referrers; no llamadas. |
| C124 | `skopeo --version` | Versión CLI opcional. |
| C125 | `skopeo inspect --help` | Digest/plataforma; no llamadas. |
| C126 | `python3 -m json.tool ./sbom-aula.json` | Pretty print sólo SBOM propia y sintética; no validación esquema. |

## Logs y disponibilidad

| ID | Consulta | Resultado / precaución |
|---:|---|---|
| C127 | `docker logs --tail 10 --since 5m --timestamps aula22-api-1` | Sólo fixture controlado, revisar localmente. |
| C128 | `docker compose -p aula22 -f compose.yaml logs --tail 10 --since 5m api` | Logs sintéticos, no copiar credenciales/reales. |
| C129 | `docker events --since 5m --until 0s --filter label=com.docker.compose.project=aula22` | Ventana acotada del fixture si CLI soporta 0s; no live global. |
| C130 | `journalctl -u docker.service -n 10 --no-pager` | Daemon de VM aula dedicada, puede ser sensible; no exportar. |
| C131 | `timedatectl show -p NTPSynchronized -p Timezone` | Reloj de VM, no precisión exacta. |

Total: 131 referencias no ejecutadas. Para scanner y registro, el catálogo limita el uso a ayuda/versión/preflight; los resultados deben generarse en staging sobre artefactos propios y bases autorizadas, conforme a versiones exactas.
