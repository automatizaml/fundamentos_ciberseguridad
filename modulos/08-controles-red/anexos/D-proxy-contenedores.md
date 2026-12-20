# D — Proxies, Docker y revisión de políticas de workloads

[Índice](../README.md) · [Referencias](../../../docs/referencias.md)

Consultas de inventario propias, no ejecutar cambios, pull, run, exec, build, restart, port-forward, captura o peticiones externas. No usar docker inspect general sin filtro (puede contener secretos env/mounts), no exportar logs ni nginx -T (puede revelar configuración). Docker socket otorga privilegios elevados: consulta únicamente si autorizado. Contexto Docker propio local; consultar contexto antes; en cluster Kubernetes solo documentación conceptual, no comandos contra API. Los catálogos no fueron ejecutados en esta unidad salvo programas Python. R90, R101, R106, R109, R110.

## Proxy e ingreso: contexto local

Consultas Linux y herramientas locales; comandos de validación de configuración productiva quedan fuera. No lanzar curl a un servicio ajeno.

| Consulta o expresión | Interpretación / precaución |
|---|---|
| `nginx -v` | Versión. |
| `nginx -V` | Módulos compilados/opciones build. |
| `nginx -h` | Ayuda local. |
| `command -v nginx` | Binario disponible. |
| `command -v haproxy` | Binario disponible. |
| `haproxy -v` | Versión. |
| `haproxy -vv` | Capacidades build de HAProxy. |
| `command -v caddy` | Binario disponible. |
| `caddy version` | Versión. |
| `caddy list-modules` | Módulos disponibles. |
| `apachectl -v` | Versión Apache si disponible. |
| `apachectl -M` | Módulos, puede leer configuración; usar solo entorno autorizado. |
| `systemctl status nginx --no-pager` | Estado local y mensajes de unidad. |
| `systemctl status haproxy --no-pager` | Estado local. |
| `systemctl status caddy --no-pager` | Estado local. |
| `journalctl -u nginx -n 10 --no-pager` | Mensajes acotados, sensibles. |
| `journalctl -u haproxy -n 10 --no-pager` | Mensajes acotados. |
| `journalctl -u caddy -n 10 --no-pager` | Mensajes acotados. |
| `ss -lnt` | Listeners TCP. |
| `ss -lnu` | Listener UDP si HTTP/3 previsto. |
| `ss -lnt 'sport = :443'` | Listeners locales 443 TCP. |
| `ss -lnu 'sport = :443'` | Listeners locales 443 UDP. |
| `ss -lnt 'sport = :8443'` | Backend hipotético. |
| `ss -lnt 'sport = :5432'` | DB hipotética, no prueba exposición. |
| `ss -4 -lnt` | IPv4 listener. |
| `ss -6 -lnt` | IPv6 listener. |
| `curl --version` | Versión curl y protocolos (sin red). |
| `curl --help all` | Manual opciones local, no ejecutar consulta externa. |
| `python3 -B codigo/proxy_local.py` | Único ejemplo de HTTP activo propio loopback acotado, ver lab. |

## Docker: inventario limitado

Primero asegurar contexto local propio. No ejecutar consultas Docker contra contextos remotos. Nombres sad-proxy, sad-app y redes ficticios; si no existen no crearlos.

| Consulta o expresión | Interpretación / precaución |
|---|---|
| `docker --version` | Versión CLI. |
| `docker context show` | Contexto actual, no contactar daemon. |
| `docker context ls` | Contextos declarados, metadata. |
| `docker version` | Cliente y daemon local si autorizado. |
| `docker info --format '{{.ServerVersion}}'` | Versión del engine. |
| `docker info --format '{{.OSType}}'` | SO engine. |
| `docker info --format '{{.Driver}}'` | Driver almacenamiento, no red. |
| `docker info --format '{{.Swarm.LocalNodeState}}'` | Estado Swarm. |
| `docker ps` | Contenedores en ejecución. |
| `docker ps -a` | Incluye detenidos, no inicia. |
| `docker ps --format '{{.Names}}'` | Nombres. |
| `docker ps --format '{{.Names}} {{.Ports}}'` | Puertos publicados/expone declarado. |
| `docker ps --format '{{.Names}} {{.Networks}}'` | Redes visibles. |
| `docker ps --filter name=sad-proxy` | Inventario nombre ficticio. |
| `docker ps --filter publish=443` | Contenedores que reportan publicación 443 según filtro. |
| `docker ps --filter network=sad-ingreso` | Contenedores conectados a red ejemplo. |
| `docker port sad-proxy` | Mapeos del contenedor específico. |
| `docker port sad-proxy 443/tcp` | Mapeo TCP ejemplo. |
| `docker container inspect --format '{{.HostConfig.NetworkMode}}' sad-proxy` | Modo red solamente. |
| `docker container inspect --format '{{json .NetworkSettings.Ports}}' sad-proxy` | Binding de puertos. |
| `docker container inspect --format '{{json .NetworkSettings.Networks}}' sad-proxy` | Redes/IP metadata, sensible. |
| `docker container inspect --format '{{.State.Status}}' sad-proxy` | Estado. |
| `docker container inspect --format '{{.State.Running}}' sad-proxy` | Flag runtime. |
| `docker container inspect --format '{{.HostConfig.Privileged}}' sad-proxy` | Privileged flag, no auditoría completa. |
| `docker container inspect --format '{{.HostConfig.PublishAllPorts}}' sad-proxy` | Publicación automática declarada. |
| `docker container inspect --format '{{json .Config.ExposedPorts}}' sad-proxy` | EXPOSE declarado. |
| `docker container inspect --format '{{json .HostConfig.PortBindings}}' sad-proxy` | Bindings configurados. |
| `docker container inspect --format '{{.HostConfig.ReadonlyRootfs}}' sad-proxy` | Rootfs declarado solo lectura. |
| `docker network ls` | Red y driver. |
| `docker network ls --filter driver=bridge` | Redes bridge. |
| `docker network ls --format '{{.Name}} {{.Driver}} {{.Scope}}'` | Nombre, driver, scope. |
| `docker network inspect --format '{{.Driver}}' sad-ingreso` | Driver específico. |
| `docker network inspect --format '{{.Internal}}' sad-ingreso` | Flag internal. |
| `docker network inspect --format '{{.EnableIPv6}}' sad-ingreso` | IPv6 declarada. |
| `docker network inspect --format '{{json .IPAM.Config}}' sad-ingreso` | Prefijos. |
| `docker network inspect --format '{{range .Containers}}{{.Name}} {{end}}' sad-ingreso` | Miembros, metadata. |
| `docker network inspect --format '{{.Scope}}' sad-ingreso` | Alcance. |
| `docker compose version` | Versión plugin. |
| `docker compose ls` | Proyectos en contexto autorizado. |
| `docker compose ps` | Estado proyecto propio. |
| `docker compose ps --services` | Servicios según proyecto. |
| `docker compose ps --format json` | Metadatos estructurados. |
| `docker compose config --services` | Servicios declaración local; no imprimir config interpolada completa. |
| `docker compose config --networks` | Redes declaradas. |
| `docker compose config --profiles` | Perfiles definidos. |
| `docker compose config --quiet` | Valida composición local, no despliega; datos del proyecto propio. |

## Correlación Linux (Docker backend)

Solo observar si backend aplicable; no editar cadenas administradas.

| Consulta o expresión | Interpretación / precaución |
|---|---|
| `sudo iptables -S FORWARD` | Vista forwarding backend iptables. |
| `sudo iptables -S DOCKER-USER` | Cadena propia iptables si existe. |
| `sudo iptables -S DOCKER-FORWARD` | Cadena Docker si existe. |
| `sudo iptables -t nat -S DOCKER` | Reglas NAT Docker si existe. |
| `sudo ip6tables -S FORWARD` | IPv6 forwarding. |
| `sudo ip6tables -S DOCKER-USER` | Cadena IPv6 si existe. |
| `sudo nft list tables` | Ver familias/tabla backend nft. |
| `sudo nft -a list ruleset` | Prioridad/handles de reglas; sensible. |
| `ip -d link show type bridge` | Puentes Linux. |
| `bridge link show` | Puertos/estado bridge. |
| `bridge vlan show` | Membresía de VLAN si configurada. |
| `ip -4 route show` | Rutas. |
| `ip -6 route show` | Rutas IPv6. |
| `sysctl net.ipv4.ip_forward` | Forwarding configurado. |
| `sysctl net.ipv6.conf.all.forwarding` | Forwarding IPv6. |
| `kubectl version --client` | Versión cliente sin consultar cluster. |
| `kubectl config current-context` | Nombre local del contexto; no contactar cluster. |
| `kubectl config get-contexts -o name` | Lista nombres contexto, metadata. |

**Total:** 93 ejemplos. No aplicar cambios de configuración como parte de esta unidad.
