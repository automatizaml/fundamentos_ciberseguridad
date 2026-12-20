# Anexo A — Catálogo de diagnóstico de red en Linux

Los comandos son consultas de estado local: no cambian configuración ni transmiten tráfico de prueba. Úsalos en tu VM o servidor autorizado. Preferir `lo` para reproducir sin divulgar infraestructura; las consultas globales incluyen interfaces, vecinos y procesos ajenos al laboratorio, por lo que deben limitarse a tu entorno autorizado. Linux con iproute2; herramientas opcionales indicadas por su nombre. No agregar sudo si falla una consulta. Referencias R30 y R56. O = observación local; las consultas de ayuda son C = consulta documental. Reemplaza `IFACE` por una interfaz propia identificada previamente, no una interfaz al azar.


## Interfaces y direccionamiento (O)

| Comando o expresión | Qué observa / para qué sirve |
|---|---|
| `ip -brief link show` | Estado administrativo y enlace resumidos |
| `ip -brief address show` | Direcciones y longitud de prefijo |
| `ip link show dev lo` | Detalles de loopback |
| `ip address show dev lo` | Direcciones de loopback |
| `ip -4 address show dev lo` | Solo IPv4 local |
| `ip -6 address show dev lo` | Solo IPv6 local |
| `ip -details link show dev lo` | Detalles del tipo de enlace |
| `ip -s link show dev lo` | Contadores RX/TX |
| `ip -s -s link show dev lo` | Contadores detallados si están soportados |
| `ip -j address show dev lo` | Datos estructurados JSON |
| `ip -j -s link show dev lo` | Contadores JSON |
| `ip -o address show dev lo` | Una línea por dirección |
| `ip link show up` | Interfaces en estado administrativo UP |
| `ip address show scope global` | Direcciones de alcance global, no necesariamente públicas |
| `ip address show scope link` | Direcciones de enlace |
| `ip address show scope host` | Direcciones de alcance host |
| `ip -6 address show scope link` | IPv6 link-local |
| `ip -d link show type vlan` | Dispositivos VLAN conocidos por el kernel |
| `ip -d link show type bridge` | Puentes Linux visibles |
| `ip -d link show type veth` | Pares virtuales visibles |
| `ip link show dev IFACE` | Estado y MTU de interfaz autorizada |
| `ip -4 addr show dev IFACE` | IPv4 asignada a esa interfaz |
| `ip -6 addr show dev IFACE` | IPv6 asignada a esa interfaz |
| `cat /sys/class/net/lo/mtu` | MTU de loopback |
| `cat /sys/class/net/lo/operstate` | Estado operativo de loopback; unknown puede ser normal |
| `cat /sys/class/net/lo/statistics/rx_bytes` | Bytes recibidos acumulados |
| `cat /sys/class/net/lo/statistics/tx_bytes` | Bytes enviados acumulados |
| `cat /sys/class/net/lo/statistics/rx_dropped` | Paquetes descartados en recepción |
| `cat /sys/class/net/lo/statistics/tx_dropped` | Paquetes descartados en transmisión |
| `cat /sys/class/net/lo/statistics/rx_errors` | Errores acumulados de recepción |
| `cat /sys/class/net/lo/statistics/tx_errors` | Errores acumulados de transmisión |

## Rutas y vecinos (O)

| Comando o expresión | Qué observa / para qué sirve |
|---|---|
| `ip -4 route show` | Tabla IPv4 principal |
| `ip -6 route show` | Tabla IPv6 principal |
| `ip -4 route show table local` | Rutas IPv4 locales del kernel |
| `ip -6 route show table local` | Rutas IPv6 locales |
| `ip -4 route show default` | Rutas por defecto IPv4 |
| `ip -6 route show default` | Rutas por defecto IPv6 |
| `ip -4 route show dev lo` | Rutas principales por loopback; puede estar vacío |
| `ip -6 route show dev lo` | Rutas principales IPv6 por loopback |
| `ip -4 route get 127.0.0.1` | Resolución local de ruta, no envía paquete |
| `ip -6 route get ::1` | Resolución local de ruta IPv6 |
| `ip -j -4 route show` | Rutas IPv4 JSON |
| `ip -j -6 route show` | Rutas IPv6 JSON |
| `ip -4 rule show` | Reglas de selección de tabla IPv4 |
| `ip -6 rule show` | Reglas de selección de tabla IPv6 |
| `ip -4 neigh show` | Caché ARP local, no genera consultas ARP |
| `ip -6 neigh show` | Caché ND local |
| `ip neigh show dev lo` | Vecinos de loopback; normalmente vacío |
| `ip neigh show dev IFACE` | Vecinos conocidos en interfaz propia |
| `ip neigh show nud reachable` | Vecinos en estado alcanzable |
| `ip neigh show nud stale` | Estado STALE; no es por sí solo un error |
| `ip neigh show nud failed` | Resolución fallida registrada |
| `ip -j neigh show` | Vecinos JSON |
| `bridge link show` | Puertos de puentes Linux; requiere bridge |
| `bridge vlan show` | Configuración VLAN de puentes |
| `bridge fdb show` | Base de direcciones MAC de puentes |
| `bridge -s vlan show` | VLAN y estadísticas si el kernel las expone |

## Sockets, contadores y ayuda

| Comando o expresión | Qué observa / para qué sirve |
|---|---|
| `ss -s` | O; agregado de sockets |
| `ss -ltn` | O; escucha TCP, numérica |
| `ss -lun` | O; sockets UDP locales |
| `ss -tan` | O; estados TCP numéricos |
| `ss -uan` | O; sockets UDP numéricos |
| `ss -4 -ln` | O; sockets IPv4 en escucha |
| `ss -6 -ln` | O; sockets IPv6 en escucha |
| `ss -tin` | O; información TCP de conexiones visibles |
| `cat /proc/net/snmp` | O; contadores IPv4 y protocolos de transporte |
| `cat /proc/net/snmp6` | O; contadores IPv6 |
| `ip -Version` | C; versión iproute2 |
| `ip address help` | C; sintaxis de direcciones |
| `ip link help` | C; sintaxis de interfaces |
| `ip route help` | C; sintaxis de tabla de rutas |
| `ip neigh help` | C; sintaxis de vecinos |
| `bridge vlan help` | C; sintaxis de VLAN |
| `ss --help` | C; opciones de consulta de sockets |
| `ethtool IFACE` | O; enlace, velocidad y duplex si el controlador lo admite |
| `ethtool -i IFACE` | O; controlador de red |
| `ethtool -S IFACE` | O; contadores específicos de controlador |
| `ethtool -k IFACE` | O; capacidades y offload; no modifica |
| `ethtool --version` | C; versión instalada |
| `man ip-address` | C; documentación local de direcciones |
| `man ip-route` | C; documentación local de rutas |
| `man ip-neighbour` | C; documentación local de vecinos |

**Total: 82 ejemplos de consulta.**

No interpretar una ausencia de salida como demostración de seguridad. Contrastar con contexto, permisos, plataforma y versión. No publicar direcciones, MAC, rutas ni topología reales sin autorización.
