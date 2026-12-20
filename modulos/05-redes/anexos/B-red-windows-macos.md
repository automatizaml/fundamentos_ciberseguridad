# Anexo B — Windows, PowerShell y macOS

Consultas de estado local (O), no cambios de configuración ni pruebas contra destinos. Ejecuta solamente en tu equipo/VM autorizados. Las consultas globales revelan información sensible; no compartas la salida de producción. PowerShell en Windows requiere los módulos NetTCPIP y NetAdapter propios de Windows: PowerShell instalado en macOS o Linux no implica disponibilidad. macOS usa BSD, no `ip` de Linux. Estas plataformas no se ejecutaron en esta entrega; consulta ayuda local (C). Referencias R31 y R56.


## Windows PowerShell; adaptadores, direcciones y rutas (O)

| Comando o expresión | Qué observa / para qué sirve |
|---|---|
| `Get-NetAdapter` | Estado de adaptadores |
| `Get-NetAdapter -Physical` | Adaptadores físicos |
| `Get-NetAdapter -IncludeHidden` | Incluye adaptadores ocultos |
| `Get-NetAdapter \| Select-Object Name,Status,LinkSpeed` | Estado y velocidad declarada |
| `Get-NetAdapterStatistics` | Contadores de adaptadores |
| `Get-NetAdapter \| Where-Object Status -eq Up` | Adaptadores operativos |
| `Get-NetIPConfiguration` | Configuración IP por interfaz |
| `Get-NetIPConfiguration -All` | Incluye interfaces virtuales y desconectadas |
| `Get-NetIPAddress` | Direcciones asignadas |
| `Get-NetIPAddress -AddressFamily IPv4` | Direcciones IPv4 |
| `Get-NetIPAddress -AddressFamily IPv6` | Direcciones IPv6 |
| `Get-NetIPAddress -IPAddress 127.0.0.1` | IPv4 loopback |
| `Get-NetIPAddress -IPAddress ::1` | IPv6 loopback |
| `Get-NetIPAddress \| Select-Object IPAddress,PrefixLength,InterfaceIndex` | Selección de columnas |
| `Get-NetIPInterface` | Interfaces IP y métricas |
| `Get-NetIPInterface -AddressFamily IPv4` | Interfaces IPv4 |
| `Get-NetIPInterface -AddressFamily IPv6` | Interfaces IPv6 |
| `Get-NetIPInterface \| Select-Object InterfaceAlias,AddressFamily,NlMtu,InterfaceMetric` | MTU y métricas |
| `Get-NetRoute -AddressFamily IPv4` | Rutas IPv4 |
| `Get-NetRoute -AddressFamily IPv6` | Rutas IPv6 |
| `Get-NetRoute -DestinationPrefix '0.0.0.0/0'` | Ruta por defecto IPv4 |
| `Get-NetRoute -DestinationPrefix '::/0'` | Ruta por defecto IPv6 |
| `Get-NetRoute \| Select-Object DestinationPrefix,NextHop,RouteMetric,InterfaceIndex` | Tabla seleccionada |
| `Get-NetNeighbor` | Caché de vecinos, no fuerza resolución |
| `Get-NetNeighbor -AddressFamily IPv4` | Vecinos ARP |
| `Get-NetNeighbor -AddressFamily IPv6` | Vecinos ND |
| `Get-NetNeighbor -State Stale` | Vecinos con evidencia de alcanzabilidad antigua |
| `Get-NetNeighbor \| Select-Object IPAddress,LinkLayerAddress,State,InterfaceIndex` | Columnas de vecinos |
| `Get-NetTCPConnection -State Listen` | Sockets TCP en escucha |
| `Get-NetTCPConnection -State Established` | Conexiones TCP establecidas |
| `Get-NetUDPEndpoint` | Sockets UDP locales |
| `Get-NetUDPEndpoint -LocalAddress 127.0.0.1` | UDP local IPv4 |
| `Get-DnsClientServerAddress` | Configuración de resolutores, sin consulta externa |
| `Get-NetIPAddress \| ConvertTo-Json -Depth 3` | Serializar objetos al stdout |
| `Get-Command -Module NetTCPIP` | C; catálogo instalado |
| `Get-Help Get-NetRoute -Examples` | C; ejemplos locales |
| `Get-Help Get-NetNeighbor -Detailed` | C; parámetros documentados |

## Windows CMD (O salvo ayuda)

| Comando o expresión | Qué observa / para qué sirve |
|---|---|
| `ipconfig` | Configuración abreviada |
| `ipconfig /all` | Configuración detallada |
| `arp -a` | Caché ARP |
| `route print` | Tabla de rutas |
| `route print -4` | Rutas IPv4 |
| `route print -6` | Rutas IPv6 |
| `netstat -ano` | Sockets numéricos y PID |
| `netstat -rn` | Tabla de rutas numérica |
| `netstat -e` | Estadística Ethernet |
| `netstat -s` | Estadísticas por protocolo |
| `netstat -s -p tcp` | Estadística TCP |
| `netstat -s -p udp` | Estadística UDP |
| `ipconfig /?` | C; ayuda |
| `arp /?` | C; ayuda |
| `route /?` | C; ayuda |
| `netstat /?` | C; ayuda |

## macOS (O salvo ayuda)

| Comando o expresión | Qué observa / para qué sirve |
|---|---|
| `ifconfig lo0` | Interfaz loopback |
| `ifconfig -a` | Interfaces locales |
| `ifconfig -l` | Nombres de interfaces |
| `ifconfig en0` | Solo si en0 existe y es propia |
| `netstat -rn` | Rutas numéricas |
| `netstat -rn -f inet` | Rutas IPv4 |
| `netstat -rn -f inet6` | Rutas IPv6 |
| `route -n get 127.0.0.1` | Ruta local sin tráfico de prueba |
| `route -n get default` | Ruta predeterminada IPv4 registrada |
| `arp -an` | Caché ARP numérica |
| `ndp -an` | Vecinos IPv6 numéricos |
| `netstat -ibn` | Interfaces y contadores |
| `netstat -s` | Contadores por protocolo |
| `netstat -an -p tcp` | Sockets TCP |
| `netstat -an -p udp` | Sockets UDP |
| `scutil --dns` | Configuración del resolvedor |
| `scutil --nwi` | Estado de interfaces de red |
| `networksetup -listallhardwareports` | Correspondencia entre servicios y dispositivos |
| `networksetup -listallnetworkservices` | Servicios de red |
| `sysctl net.inet.ip.forwarding` | Valor local de forwarding IPv4 |
| `sysctl net.inet6.ip6.forwarding` | Valor local de forwarding IPv6 |
| `man ifconfig` | C; ayuda BSD |
| `man route` | C; ayuda BSD |
| `man netstat` | C; ayuda BSD |
| `man arp` | C; ayuda BSD |
| `man ndp` | C; ayuda BSD |

**Total: 79 ejemplos de consulta.**

No interpretar una ausencia de salida como demostración de seguridad. Contrastar con contexto, permisos, plataforma y versión. No publicar direcciones, MAC, rutas ni topología reales sin autorización.
