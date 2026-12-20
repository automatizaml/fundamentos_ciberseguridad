# Anexo A — Catálogo de transporte y sockets

O = observación local, D = documentación/ayuda. Solo equipo propio/VM autorizada. Consultas no transmiten paquetes de prueba ni alteran red; salida global puede contener información sensible, no subir a GitHub. Sustituye PUERTO/PID por valor del proceso propio (no un rango) y valida plataforma. Las consultas a netlink están restringidas en nuestro entorno; no aumentar privilegios. TCP LISTEN/UDP ligado no prueban acceso exterior. Referencias R30, R31, R56, R72.


## Linux: ss e información local (O)

| Comando / expresión | Interpretación y límite |
|---|---|
| `ss -s` | Resumen de sockets por protocolo |
| `ss -tan` | TCP numérico, todos estados |
| `ss -tln` | TCP escucha |
| `ss -uan` | UDP numérico |
| `ss -uln` | UDP sockets ligados/listening según presentación |
| `ss -4 -tan` | TCP IPv4 |
| `ss -6 -tan` | TCP IPv6 |
| `ss -4 -uan` | UDP IPv4 |
| `ss -6 -uan` | UDP IPv6 |
| `ss -tan state established` | TCP conectado |
| `ss -tan state syn-sent` | Establecimiento iniciado |
| `ss -tan state syn-recv` | Estado receptor de SYN |
| `ss -tan state time-wait` | Cierre TIME-WAIT |
| `ss -tan state close-wait` | FIN remoto, cierre local pendiente |
| `ss -tan state fin-wait-1` | FIN local pendiente |
| `ss -tan state fin-wait-2` | Espera FIN remoto |
| `ss -tan state last-ack` | Espera ACK final |
| `ss -tan state closing` | Cierre simultáneo |
| `ss -tin state established` | Detalle TCP e indicadores si visibles |
| `ss -tomn` | TCP timers y memoria, vista numérica |
| `ss -tlnp` | Listener y proceso si permiso |
| `ss -ulnp` | UDP y proceso si permiso |
| `ss -tan 'sport = :PUERTO'` | Puerto local propio exacto |
| `ss -tan 'dport = :PUERTO'` | Puerto remoto de conexión propia |
| `ss -uan 'sport = :PUERTO'` | UDP local exacto |
| `ss -tan 'src 127.0.0.1'` | Sockets con dirección local loopback |
| `ss -tan 'dst 127.0.0.1'` | Peer loopback |
| `ss -H -tln` | Sin encabezado para revisar filas |
| `ss -ltnm` | Memoria de escucha TCP visible |
| `ss -tnei` | Detalle extendido y TCP info |
| `cat /proc/net/sockstat` | Contadores sockets IPv4/contexto |
| `cat /proc/net/sockstat6` | Contadores IPv6 |
| `cat /proc/net/snmp` | Contadores por protocolo |
| `cat /proc/net/netstat` | Contadores adicionales |
| `cat /proc/sys/net/ipv4/ip_local_port_range` | Rango efímero configurado |
| `cat /proc/sys/net/ipv4/tcp_congestion_control` | Algoritmo por defecto, no necesariamente cada socket |
| `cat /proc/sys/net/ipv4/tcp_available_congestion_control` | Algoritmos disponibles |
| `cat /proc/sys/net/core/somaxconn` | Límite kernel de backlog según versión |
| `cat /proc/sys/net/ipv4/tcp_rmem` | Política búfer lectura TCP |
| `cat /proc/sys/net/ipv4/tcp_wmem` | Política búfer escritura TCP |
| `cat /proc/sys/net/ipv6/bindv6only` | Configuración dual-stack por defecto |
| `ip -s link show dev lo` | Contadores loopback |
| `ip -4 route get 127.0.0.1` | Decisión local de ruta, no envía datos |
| `ls -l /proc/self/ns/net` | Namespace del proceso que ejecuta ls, no de todos los contenedores |
| `ss --version` | D; versión |
| `ss --help` | D; opciones |
| `man ss` | D; filtros y opciones |
| `man 7 tcp` | D; interfaz Linux TCP |
| `man 7 udp` | D; interfaz Linux UDP |
| `man 7 socket` | D; API kernel |
| `man 2 accept` | D; accept |
| `man 2 recv` | D; receive |
| `man 2 shutdown` | D; half-close |

## Windows: PowerShell y CMD (O salvo ayuda)

| Comando / expresión | Interpretación y límite |
|---|---|
| `Get-NetTCPConnection` | Conexiones y listeners |
| `Get-NetTCPConnection -State Listen` | Escucha TCP |
| `Get-NetTCPConnection -State Established` | TCP establecido |
| `Get-NetTCPConnection -State TimeWait` | TIME-WAIT |
| `Get-NetTCPConnection -State CloseWait` | CLOSE-WAIT |
| `Get-NetTCPConnection -State SynSent` | SYN-SENT |
| `Get-NetTCPConnection -State SynReceived` | SYN-RECEIVED |
| `Get-NetTCPConnection -LocalAddress 127.0.0.1` | Endpoint IPv4 local |
| `Get-NetTCPConnection -RemoteAddress 127.0.0.1` | Peer loopback |
| `Get-NetTCPConnection -LocalAddress ::1` | Loopback IPv6 |
| `Get-NetTCPConnection -LocalPort PUERTO` | Puerto propio |
| `Get-NetTCPConnection -OwningProcess PID` | Proceso propio |
| `Get-NetTCPConnection \| Group-Object State` | Agrupa estados |
| `Get-NetTCPConnection \| Select-Object LocalAddress,LocalPort,RemoteAddress,RemotePort,State` | Tuplas y estado |
| `Get-NetTCPConnection \| Select-Object LocalPort,OwningProcess,State` | PID y estado |
| `Get-NetUDPEndpoint` | UDP local |
| `Get-NetUDPEndpoint -LocalAddress 127.0.0.1` | UDP loopback |
| `Get-NetUDPEndpoint -LocalPort PUERTO` | UDP puerto propio |
| `Get-NetUDPEndpoint -OwningProcess PID` | UDP de proceso propio |
| `Get-Help Get-NetTCPConnection -Examples` | D; ejemplos locales |
| `Get-Help Get-NetUDPEndpoint -Detailed` | D; parámetros |
| `netstat -ano` | Direcciones numéricas y PID |
| `netstat -ano -p tcp` | TCP IPv4 |
| `netstat -ano -p tcpv6` | TCP IPv6 |
| `netstat -ano -p udp` | UDP IPv4 |
| `netstat -ano -p udpv6` | UDP IPv6 |
| `netstat -s -p tcp` | Contadores TCP |
| `netstat -s -p udp` | Contadores UDP |
| `netsh int ipv4 show dynamicport tcp` | Rango TCP efímero |
| `netsh int ipv4 show dynamicport udp` | Rango UDP efímero |
| `netsh int ipv6 show dynamicport tcp` | Rango TCP IPv6 |
| `netsh int ipv6 show dynamicport udp` | Rango UDP IPv6 |
| `netstat /?` | D; ayuda |

## macOS (O salvo ayuda)

| Comando / expresión | Interpretación y límite |
|---|---|
| `netstat -an -p tcp` | TCP numérico |
| `netstat -an -p udp` | UDP numérico |
| `netstat -an -f inet` | Sockets IPv4 |
| `netstat -an -f inet6` | Sockets IPv6 |
| `netstat -s -p tcp` | Contadores TCP |
| `netstat -s -p udp` | Contadores UDP |
| `lsof -nP -a -p PID -iTCP` | Sockets TCP de proceso propio |
| `lsof -nP -a -p PID -iUDP` | UDP de proceso propio |
| `lsof -nP -a -p PID -iTCP -sTCP:LISTEN` | Listener del proceso propio |
| `ifconfig lo0` | Interfaz loopback |
| `sysctl net.inet.ip.portrange.first` | Primer puerto efímero normal según sistema |
| `sysctl net.inet.ip.portrange.last` | Último puerto efímero normal |
| `man netstat` | D; documentación BSD |
| `man lsof` | D; sintaxis |
| `man tcp` | D; documentación sistema |

**Total: 101 ejemplos.**

No usar kill, sysctl -w, netsh set ni cambios de firewall para solucionar un síntoma. No se ejecutaron exhaustivamente. Las variaciones de versión, permisos y namespaces importan.