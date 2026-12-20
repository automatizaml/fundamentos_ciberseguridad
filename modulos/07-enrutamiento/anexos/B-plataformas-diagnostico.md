# Anexo B — Windows, macOS y diagnóstico de conectividad

O = consulta local, L = una prueba Echo **solo loopback propio** si herramienta instalada y permisos suficientes, D = ayuda. No escanear puertos, usar traceroute activo, renovar leases ni probar destinos externos. Windows PowerShell necesita NetTCPIP; macOS utilidades BSD, opciones distintas de Linux. Las plataformas no se ejecutaron. R31, R89.


## Windows PowerShell rutas y estados (O)

| Comando / expresión | Interpretación y límite |
|---|---|
| `Get-NetRoute` | Tabla de rutas |
| `Get-NetRoute -AddressFamily IPv4` | IPv4 |
| `Get-NetRoute -AddressFamily IPv6` | IPv6 |
| `Get-NetRoute -DestinationPrefix '0.0.0.0/0'` | Default IPv4 |
| `Get-NetRoute -DestinationPrefix '::/0'` | Default IPv6 |
| `Get-NetRoute -DestinationPrefix '127.0.0.0/8'` | Ruta loopback si existe |
| `Get-NetRoute -DestinationPrefix '::1/128'` | Ruta IPv6 local |
| `Get-NetRoute -InterfaceIndex INDICE` | Tabla interfaz propia |
| `Get-NetRoute -PolicyStore ActiveStore` | Rutas activas |
| `Get-NetRoute -PolicyStore PersistentStore` | Rutas persistentes visibles |
| `Get-NetRoute \| Sort-Object RouteMetric` | Ordena métrica, no reproduce LPM |
| `Get-NetRoute \| Select-Object DestinationPrefix,NextHop,InterfaceIndex,RouteMetric` | Campos clave |
| `Get-NetRoute \| Group-Object AddressFamily` | Agrupa por familia |
| `Get-NetRoute \| ConvertTo-Json -Depth 3` | JSON, no publicar |
| `Find-NetRoute -RemoteIPAddress 127.0.0.1` | Selección origen/ruta sin test activo, loopback |
| `Find-NetRoute -RemoteIPAddress ::1` | IPv6 propio |
| `Get-NetIPInterface` | Interfaz IP |
| `Get-NetIPInterface -AddressFamily IPv4` | Interfaz IPv4 |
| `Get-NetIPInterface -AddressFamily IPv6` | Interfaz IPv6 |
| `Get-NetIPInterface \| Select-Object InterfaceAlias,InterfaceMetric,NlMtu,Forwarding` | Métrica/MTU/forwarding |
| `Get-NetIPInterface -InterfaceIndex INDICE` | Interfaz propia |
| `Get-NetIPConfiguration` | IP, DNS, gateway |
| `Get-NetIPAddress` | Direcciones locales |
| `Get-NetIPAddress -IPAddress 127.0.0.1` | Loopback v4 |
| `Get-NetIPAddress -IPAddress ::1` | Loopback v6 |
| `Get-NetIPAddress \| Select-Object IPAddress,PrefixLength,AddressState` | Prefijo/estado |
| `Get-NetNeighbor` | Vecinos |
| `Get-NetNeighbor -AddressFamily IPv4` | ARP/cache |
| `Get-NetNeighbor -AddressFamily IPv6` | ND/cache |
| `Get-NetNeighbor -State Stale` | STALE no significa fallo |
| `Get-NetNeighbor -InterfaceIndex INDICE` | Vecinos interfaz |
| `Get-NetAdapter` | Adaptadores |
| `Get-NetAdapterStatistics` | Contadores |
| `Get-NetTCPConnection -State Listen` | Listeners TCP |
| `Get-NetTCPConnection -LocalAddress 127.0.0.1` | Sockets loopback |
| `Get-NetUDPEndpoint -LocalAddress 127.0.0.1` | Sockets UDP loopback |
| `Get-NetTCPConnection -OwningProcess PID` | TCP de propio PID |
| `Get-NetUDPEndpoint -OwningProcess PID` | UDP de propio PID |
| `Get-Help Get-NetRoute -Examples` | D ayuda |
| `Get-Help Find-NetRoute -Detailed` | D ayuda |
| `Get-Help Get-NetIPInterface -Detailed` | D ayuda |
| `Get-Help Test-NetConnection -Detailed` | D únicamente, no ejecutar tests a red |
| `Get-Command -Module NetTCPIP` | D catálogo cmdlets |

## Windows CMD (O salvo D/L)

| Comando / expresión | Interpretación y límite |
|---|---|
| `route print` | Tabla |
| `route print -4` | IPv4 |
| `route print -6` | IPv6 |
| `ipconfig` | Config IP |
| `ipconfig /all` | Detalles lease DNS y adaptador |
| `arp -a` | Caché ARP |
| `netstat -rn` | Rutas sin nombres |
| `netstat -ano` | Sockets y PID |
| `netstat -s -p ip` | Contadores IPv4 |
| `netstat -s -p ipv6` | Contadores IPv6 |
| `netstat -s -p icmp` | Contadores ICMPv4 |
| `netstat -s -p icmpv6` | Contadores ICMPv6 |
| `netstat -s -p tcp` | TCP |
| `netstat -s -p udp` | UDP |
| `netsh interface ipv4 show interfaces` | Interfaz y métrica |
| `netsh interface ipv6 show interfaces` | IPv6 |
| `netsh interface ipv4 show route` | Tabla IPv4 |
| `netsh interface ipv6 show route` | Tabla IPv6 |
| `netsh interface ipv4 show subinterfaces` | MTU reportada |
| `netsh interface ipv6 show subinterfaces` | MTU IPv6 |
| `ping -n 1 127.0.0.1` | L Echo único local opcional |
| `ping -n 1 ::1` | L Echo IPv6 local opcional |
| `ping /?` | D |
| `tracert /?` | D |
| `pathping /?` | D |
| `route /?` | D |
| `netstat /?` | D |

## macOS y Linux herramientas (O salvo D/L)

| Comando / expresión | Interpretación y límite |
|---|---|
| `netstat -rn` | Rutas macOS numéricas |
| `netstat -rn -f inet` | IPv4 |
| `netstat -rn -f inet6` | IPv6 |
| `route -n get 127.0.0.1` | Lookup local |
| `route -n get default` | Default registrado IPv4 |
| `route -n get -inet6 ::1` | Lookup local IPv6 |
| `ifconfig lo0` | Interfaz local macOS |
| `ifconfig -a` | Interfaces |
| `ifconfig -l` | Nombres |
| `ifconfig IFACE` | Interfaz propia y MTU |
| `arp -an` | Caché ARP |
| `ndp -an` | Vecinos IPv6 |
| `netstat -s -p icmp` | Contadores ICMP |
| `netstat -s -p icmp6` | ICMPv6 si disponible |
| `netstat -ibn` | Interfaces, contadores |
| `scutil --nwi` | Estado de interfaces macOS |
| `networksetup -listallhardwareports` | Nombres físicos |
| `sysctl net.inet.ip.forwarding` | Reenvío IPv4, consulta |
| `sysctl net.inet6.ip6.forwarding` | Reenvío IPv6 |
| `ping -c 1 127.0.0.1` | L Echo local una solicitud |
| `ping6 -c 1 ::1` | L macOS si instalado |
| `ping -6 -c 1 ::1` | L Linux iputils si instalado |
| `ping -h` | D ayuda iputils/BSD según versión |
| `man ping` | D |
| `man traceroute` | D; no ejecutar traceroute activo |
| `man traceroute6` | D macOS |
| `man mtr` | D; no ejecutar mtr activo |
| `man route` | D macOS |
| `man netstat` | D |
| `man ndp` | D |
| `man arp` | D |

**Total: 101 ejemplos.**

Las consultas pueden revelar IP, rutas, interfaces y procesos. No publicar resultados reales. Ping en loopback no prueba salida a Internet. No usar cambios de rutas/interfaz ni forwarding.