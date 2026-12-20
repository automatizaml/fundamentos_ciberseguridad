# Anexo D — Inventario local de NAT, firewall y publicación Docker

O = consulta de estado local solo en entorno propio con acceso previamente autorizado; D = manual; M = código/lectura offline. Las consultas firewall/NAT y daemon Docker pueden exigir permisos elevados y revelar topología, IP, puertos e incluso configuraciones sensibles; no aumentar privilegios, no publicar salidas, no consultar contenedor ajeno. Sustituye CONT/RED/PID por valores propios. NO crear reglas ni contenedores, no exponer puertos ni vaciar conntrack. R82–R84, R90–R92.


## Netfilter y conntrack: observaciones declarativas

| Comando / expresión | Interpretación y límite |
|---|---|
| `nft --version` | D versión |
| `nft --help` | D opciones |
| `nft list tables` | O tablas si acceso autorizado |
| `nft list ruleset` | O vista completa sensible; solo VM propia |
| `nft -a list ruleset` | O añade handles, sensible |
| `nft -j list ruleset` | O JSON, no publicar |
| `nft list table ip nat` | O solo si tabla llamada nat existe |
| `nft list chain ip nat prerouting` | O si existe con ese nombre, traducción declarada |
| `nft list chain ip nat postrouting` | O si existe |
| `nft list table inet filter` | O si existe |
| `iptables --version` | D backend/version |
| `iptables -t nat -S` | O reglas de NAT v4, no cambiarlas |
| `iptables -t nat -L -n -v` | O reglas NAT/contadores |
| `iptables -t nat -L PREROUTING -n -v` | O entrada NAT |
| `iptables -t nat -L POSTROUTING -n -v` | O salida NAT |
| `iptables -t filter -S` | O política filter |
| `iptables -t filter -L FORWARD -n -v` | O tránsito |
| `iptables -t filter -L INPUT -n -v` | O entrada local |
| `iptables -t filter -L OUTPUT -n -v` | O salida originada local |
| `ip6tables --version` | D |
| `ip6tables -t filter -S` | O v6 |
| `ip6tables -t filter -L FORWARD -n -v` | O tránsito IPv6 |
| `conntrack -V` | D versión |
| `conntrack -h` | D ayuda |
| `conntrack -C` | O conteo de entradas si permisos |
| `conntrack -S` | O estadísticas kernel |
| `cat /proc/sys/net/netfilter/nf_conntrack_count` | O ocupación si existe |
| `cat /proc/sys/net/netfilter/nf_conntrack_max` | O límite si existe |
| `cat /proc/sys/net/netfilter/nf_conntrack_udp_timeout` | O configuración timeout UDP, no recomendación |
| `cat /proc/sys/net/netfilter/nf_conntrack_udp_timeout_stream` | O timeout UDP según estado |
| `cat /proc/sys/net/netfilter/nf_conntrack_tcp_timeout_established` | O timeout TCP estado estimado |
| `man nft` | D |
| `man iptables` | D |
| `man conntrack` | D |

## Docker: inventario mínimo de contenedor y publicación

| Comando / expresión | Interpretación y límite |
|---|---|
| `docker version` | O versión cliente/servidor si conexión autorizada local |
| `docker --help` | D ayuda |
| `docker network --help` | D |
| `docker port --help` | D |
| `docker inspect --help` | D |
| `docker ps --format '{{.Names}} {{.Ports}}'` | O nombres/puertos, solo daemon local propio |
| `docker ps --filter name=CONT --format '{{.Names}} {{.Ports}}'` | O filtra por nombre, puede coincidir más de uno |
| `docker network ls` | O redes locales, topología sensible |
| `docker network ls --filter name=RED` | O red propia, verifica selección |
| `docker port CONT` | O mapeos publicados, no prueba acceso |
| `docker port CONT 8000/tcp` | O mapeo específico si existe |
| `docker inspect --format '{{.HostConfig.NetworkMode}}' CONT` | O modo de red |
| `docker inspect --format '{{json .NetworkSettings.Ports}}' CONT` | O puertos publicados |
| `docker inspect --format '{{json .Config.ExposedPorts}}' CONT` | O metadatos EXPOSE, no publicación |
| `docker inspect --format '{{json .HostConfig.PortBindings}}' CONT` | O bindings solicitados |
| `docker inspect --format '{{json .NetworkSettings.Networks}}' CONT` | O redes/direcciones sensibles, solo propio |
| `docker network inspect --format '{{.Driver}}' RED` | O driver |
| `docker network inspect --format '{{.Internal}}' RED` | O indicador internidad |
| `docker network inspect --format '{{json .IPAM.Config}}' RED` | O prefijos/gateway |
| `docker network inspect --format '{{.Scope}}' RED` | O scope |
| `docker network inspect --format '{{.EnableIPv6}}' RED` | O IPv6 configurado |
| `docker compose version` | D |
| `docker compose ps` | O solo proyecto propio autorizado |
| `docker compose ps --format json` | O metadatos del proyecto propio |
| `docker context show` | O contexto activo; si no local autorizado, no usar demás |
| `docker info --format '{{.Driver}}'` | O storage driver, no prueba network driver |
| `docker network inspect --help` | D |
| `docker compose ps --help` | D |
| `docker compose port --help` | D |
| `docker compose port SERVICIO 8000` | O mapeo servicio propio, si existe |
| `docker container ls --format '{{.Names}} {{.Status}}'` | O estado de contenedores, no prueba health |
| `docker ps --format '{{.Names}} {{.Networks}}'` | O nombres red, sensibles |

## Observación local de exposición y límites

| Comando / expresión | Interpretación y límite |
|---|---|
| `ss -ltn` | O TCP escucha |
| `ss -lun` | O UDP |
| `ss -4 -ltn` | O TCP IPv4 |
| `ss -6 -ltn` | O TCP IPv6 |
| `ss -tlnp` | O proceso si permiso |
| `ss -tan 'sport = :PUERTO'` | O puerto propio exacto |
| `ss -uan 'sport = :PUERTO'` | O UDP propio |
| `cat /proc/sys/net/ipv4/ip_local_port_range` | O rango efímero del SO (no pool NAT) |
| `ip -d link show type bridge` | O bridge |
| `ip -d link show type veth` | O veth |
| `ip -4 route show table all` | O rutas visibles |
| `ip -6 route show table all` | O rutas IPv6 |
| `python3 -B codigo/nat_estado.py` | M tabla ficticia NAPT |
| `python3 -B codigo/dnat_modelo.py` | M publicación/política ficticia |
| `python3 -B codigo/diagnostico.py` | M evidencia sintética |
| `python3 -B -m unittest discover -s tests -v` | M regresión |

**Total: 82 ejemplos.**

Las reglas observadas pueden no ser el único datapath (offload, cloud, namespace, Docker). No usar docker run -p, cambios de iptables/nft, conntrack -F, sysctl -w, apertura de puertos ni cambios en daemon. No se probaron consultas Docker/firewall/NAT real. Verificar versión y alcance del contexto local antes de cada consulta.