# Anexo A — Routing, RPDB, vecinos y namespace en Linux

O = observación local, D = ayuda. No modifica rutas, interfaz, vecinos ni reglas, no hace consultas de red. Las consultas get son decisión de ruta, no envío; solo loopback propio. IFACE/PID/TABLA/VRF son valores del laboratorio propio identificados antes; no consultar otros namespaces ni divulgar salida real. Los comandos dependen de iproute2/kernel. El entorno de verificación denegó netlink: no escalamos permisos. R30, R56, R88.


## Tablas y rutas (O)

| Comando / expresión | Interpretación y límite |
|---|---|
| `ip -4 route show` | Tabla IPv4 principal |
| `ip -6 route show` | Tabla IPv6 principal |
| `ip -4 route show table main` | IPv4 main explícita |
| `ip -6 route show table main` | IPv6 main explícita |
| `ip -4 route show table local` | Rutas a IP locales IPv4 |
| `ip -6 route show table local` | Rutas locales IPv6 |
| `ip -4 route show table default` | Tabla default, distinta a prefijo default |
| `ip -6 route show table default` | Tabla default IPv6 |
| `ip -4 route show table all` | Todas visibles IPv4 |
| `ip -6 route show table all` | Todas visibles IPv6 |
| `ip -4 route show default` | Ruta prefijo default en vista principal |
| `ip -6 route show default` | Default IPv6 |
| `ip -4 route show table main proto kernel` | Rutas originadas kernel |
| `ip -6 route show table main proto kernel` | Rutas kernel IPv6 |
| `ip route show proto static` | Rutas con protocolo static |
| `ip route show scope link` | Rutas alcance enlace |
| `ip route show scope host` | Rutas alcance host si visibles en tabla |
| `ip route show table local type local` | Destinos locales |
| `ip route show table main type blackhole` | Rutas descarte en main |
| `ip route show table main type unreachable` | Rutas no alcanzable |
| `ip route show table main type prohibit` | Rutas administrativamente prohibidas |
| `ip -4 route show dev lo` | Rutas principales por loopback |
| `ip -6 route show dev lo` | Rutas IPv6 por loopback |
| `ip -4 route show table local dev lo` | Rutas locales IPv4 loopback |
| `ip -6 route show table local dev lo` | Rutas locales IPv6 loopback |
| `ip -4 route show dev IFACE` | Rutas por interfaz propia |
| `ip -6 route show dev IFACE` | IPv6 por interfaz propia |
| `ip route show table TABLA` | Tabla conocida propia |
| `ip -6 route show table TABLA` | Tabla IPv6 propia |
| `ip -j -4 route show` | JSON para lectura programática |
| `ip -j -6 route show` | JSON IPv6 |
| `ip -j route show table all` | JSON tablas IPv4 |
| `ip -o route show` | Una línea por ruta |
| `ip -details route show` | Detalles de rutas |
| `ip -statistics route show` | Detalles/estadísticas si soportado |
| `ip -4 route get 127.0.0.1` | Lookup loopback sin enviar |
| `ip -6 route get ::1` | Lookup IPv6 loopback |
| `ip -4 route get 127.0.0.1 from 127.0.0.1` | Contexto origen loopback |
| `ip -6 route get ::1 from ::1` | Origen IPv6 |
| `ip -4 route get 127.0.0.1 oif lo` | Contexto salida local |
| `ip -4 route get fibmatch 127.0.0.1` | Ruta FIB en vez de destino resuelto, según versión |
| `ip -j route get 127.0.0.1` | JSON lookup propio |
| `ip -4 route get 127.0.0.1 ipproto tcp sport 49152 dport 443` | Selectores de flujo ficticios; no conecta |
| `ip -4 route get 127.0.0.1 ipproto udp sport 49152 dport 443` | Protocolo distinto, no envía |
| `ip nexthop show` | Objetos next hop si versión soporta |
| `ip -j nexthop show` | JSON nexthop |
| `ip route help` | D; sintaxis |
| `man ip-route` | D; manual |
| `man ip-nexthop` | D; manual |

## RPDB, namespaces y vecinos (O salvo ayuda)

| Comando / expresión | Interpretación y límite |
|---|---|
| `ip -4 rule show` | RPDB IPv4 |
| `ip -6 rule show` | RPDB IPv6 |
| `ip -j -4 rule show` | JSON reglas IPv4 |
| `ip -j -6 rule show` | JSON reglas IPv6 |
| `ip -4 rule show table main` | Reglas que consultan main según versión |
| `ip -4 rule show pref 0` | Regla prioridad cero si existe |
| `ip rule help` | D |
| `man ip-rule` | D |
| `ip netns list` | Namespaces nombrados, pueden no mostrar todos contenedores |
| `ls -l /proc/self/ns/net` | Namespace del proceso de consulta |
| `ls -l /proc/PID/ns/net` | Proceso propio, permiso requerido |
| `readlink /proc/self/ns/net` | Identificador de namespace visible |
| `ip -d link show type vrf` | Dispositivos VRF |
| `ip vrf show` | VRF y tablas si soporte |
| `ip -d link show type bridge` | Puentes visibles |
| `ip -d link show type veth` | Interfaces veth visibles |
| `ip -d link show dev lo` | Datos de loopback |
| `ip -brief link show` | Resumen enlaces |
| `ip -brief address show` | Direcciones locales |
| `ip -4 addr show dev IFACE` | IPv4/prefijo de interfaz propia |
| `ip -6 addr show dev IFACE` | IPv6/prefijo de interfaz propia |
| `ip -s link show dev IFACE` | Rx/Tx y errores |
| `ip -4 neigh show` | Caché de vecinos IPv4 |
| `ip -6 neigh show` | ND |
| `ip neigh show dev IFACE` | Vecinos conocidos, no sondea |
| `ip neigh show nud failed` | Vecinos fallo conocido |
| `ip neigh show nud stale` | Vecinos STALE, normal según actividad |
| `ip neigh show nud reachable` | Estado alcanzable temporal |
| `ip -j neigh show` | JSON vecinos |
| `bridge link show` | Puertos de bridges |
| `bridge vlan show` | Configuración VLAN en bridge |
| `bridge fdb show` | FDB visible, no tabla de rutas |
| `ip netns help` | D |
| `man ip-netns` | D |
| `man ip-vrf` | D |
| `man ip-neighbour` | D |

## Parámetros y contadores sólo lectura (O)

| Comando / expresión | Interpretación y límite |
|---|---|
| `cat /proc/sys/net/ipv4/ip_forward` | Reenvío IPv4 global; no cambiar |
| `cat /proc/sys/net/ipv6/conf/all/forwarding` | Reenvío IPv6 global |
| `cat /proc/sys/net/ipv4/conf/all/rp_filter` | Reverse path filtering global |
| `cat /proc/sys/net/ipv4/conf/default/rp_filter` | Valor por defecto interfaces |
| `cat /proc/sys/net/ipv4/conf/IFACE/rp_filter` | Parámetro de interfaz propia |
| `cat /proc/sys/net/ipv4/conf/all/src_valid_mark` | Interacción marca con validación, según kernel |
| `cat /proc/sys/net/ipv4/conf/IFACE/accept_redirects` | Estado redirect IPv4 |
| `cat /proc/sys/net/ipv6/conf/IFACE/accept_ra` | RA de interfaz |
| `cat /sys/class/net/lo/mtu` | MTU loopback |
| `cat /sys/class/net/IFACE/mtu` | MTU interfaz propia |
| `cat /sys/class/net/IFACE/operstate` | Estado operativo |
| `cat /proc/net/route` | Tabla IPv4 vista procfs, formatos hex |
| `cat /proc/net/ipv6_route` | Tabla IPv6 de procfs |
| `cat /proc/net/snmp` | Contadores IPv4/ICMP |
| `cat /proc/net/snmp6` | IPv6/ICMPv6 |
| `cat /proc/net/netstat` | Contadores adicionales |
| `ip -Version` | D versión |
| `man 7 ip` | D interfaz IPv4 |
| `man 7 ipv6` | D interfaz IPv6 |

**Total: 104 ejemplos.**

No usar cambios sysctl, route add/del/flush, ip rule add/del, ip netns exec de contexto ajeno ni tocar rutas de administración remota. Los comandos no se ejecutaron exhaustivamente.