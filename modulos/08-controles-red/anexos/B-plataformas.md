# B — Windows, macOS y revisión cloud

[Índice](../README.md) · [Referencias](../../../docs/referencias.md)

Usar PowerShell con NetSecurity/NetTCPIP en Windows propio autorizado; consultar ayuda instalada y permisos. macOS: sintaxis depende versión y gestión, PF de solo lectura. Las consultas muestran configuración, no prueba conectividad. Comandos no ejecutados aquí. Nunca exportar GPO/eventos/identificadores reales a GitHub, no modificar perfiles/política. R99, R100.

## Windows: perfiles, listeners y contexto

PowerShell. Sin cambios; detalles pueden requerir sesión administrativa autorizada.

| Consulta o expresión | Interpretación / precaución |
|---|---|
| `Get-Command -Module NetSecurity` | Cmdlets disponibles. |
| `Get-Help Get-NetFirewallRule -Full` | Sintaxis local. |
| `Get-Help Get-NetFirewallProfile -Examples` | Ejemplos documentales. |
| `Get-NetFirewallProfile` | Configuración por perfil. |
| `Get-NetFirewallProfile -PolicyStore ActiveStore` | Configuración agregada si soportada. |
| `Get-NetFirewallProfile \| Select-Object Name,Enabled,DefaultInboundAction,DefaultOutboundAction` | Políticas principales. |
| `Get-NetFirewallProfile \| Select-Object Name,LogAllowed,LogBlocked` | Opciones de logging. |
| `Get-NetConnectionProfile` | Categorías de red. |
| `Get-NetConnectionProfile \| Select-Object Name,InterfaceAlias,NetworkCategory` | Perfiles/interfaz. |
| `Get-NetIPConfiguration` | IP gateway DNS; metadata sensible. |
| `Get-NetIPAddress -AddressFamily IPv4` | IP locales v4. |
| `Get-NetIPAddress -AddressFamily IPv6` | IP locales v6. |
| `Get-NetAdapter \| Select-Object Name,Status,InterfaceDescription` | Interfaces. |
| `Get-NetRoute -AddressFamily IPv4` | Tabla local. |
| `Get-NetRoute -AddressFamily IPv6` | Tabla local. |
| `Get-NetIPInterface \| Select-Object InterfaceAlias,AddressFamily,Forwarding,NlMtu` | Contexto y MTU. |
| `Get-NetTCPConnection -State Listen` | Listeners TCP. |
| `Get-NetTCPConnection -State Listen \| Select-Object LocalAddress,LocalPort,OwningProcess` | Dirección, puerto, PID. |
| `Get-NetTCPConnection -State Established` | Sesiones TCP locales. |
| `Get-NetUDPEndpoint` | Sockets UDP. |
| `Get-NetUDPEndpoint \| Select-Object LocalAddress,LocalPort,OwningProcess` | Inventario. |
| `netstat -ano` | Sockets y PID; no escaneo. |
| `route print` | Rutas. |
| `ipconfig /all` | Configuración, no compartir salida. |
| `Get-Service -Name MpsSvc` | Servicio Windows Firewall. |
| `Get-Service -Name BFE` | Base Filtering Engine. |

## Windows: reglas y filtros

Los filtros asociados se consultan por canalización. ActiveStore es política efectiva agregada, puede depender de GPO; no hacer Set/New/Remove.

| Consulta o expresión | Interpretación / precaución |
|---|---|
| `Get-NetFirewallRule -PolicyStore ActiveStore` | Lista agregada. |
| `Get-NetFirewallRule -PolicyStore PersistentStore` | Reglas locales persistentes. |
| `Get-NetFirewallRule -Enabled True` | Reglas habilitadas en store consultado. |
| `Get-NetFirewallRule -Direction Inbound` | Entrada. |
| `Get-NetFirewallRule -Direction Outbound` | Salida. |
| `Get-NetFirewallRule -Action Block` | Bloqueos. |
| `Get-NetFirewallRule -Action Allow` | Permisos. |
| `Get-NetFirewallRule -PolicyStore ActiveStore \| Group-Object Direction,Action` | Agregado por dirección/acción. |
| `Get-NetFirewallRule -PolicyStore ActiveStore \| Group-Object Enabled` | Estado. |
| `Get-NetFirewallRule -PolicyStore ActiveStore \| Select-Object Name,DisplayName,Enabled,Direction,Action,Profile` | Resumen. |
| `Get-NetFirewallRule -PolicyStore ActiveStore \| Select-Object Name,PolicyStoreSource,PolicyStoreSourceType` | Origen política. |
| `Get-NetFirewallRule -Direction Inbound -Enabled True \| Get-NetFirewallPortFilter` | Puertos/protocolo asociados. |
| `Get-NetFirewallRule -Direction Inbound -Enabled True \| Get-NetFirewallAddressFilter` | Direcciones asociadas. |
| `Get-NetFirewallRule -Direction Outbound -Enabled True \| Get-NetFirewallApplicationFilter` | Programas asociados. |
| `Get-NetFirewallRule -Enabled True \| Get-NetFirewallServiceFilter` | Servicios asociados. |
| `Get-NetFirewallRule -Enabled True \| Get-NetFirewallInterfaceFilter` | Interfaces asociadas. |
| `Get-NetFirewallRule -Enabled True \| Get-NetFirewallInterfaceTypeFilter` | Tipo interfaz. |
| `Get-NetFirewallRule -Enabled True \| Get-NetFirewallSecurityFilter` | Filtros de seguridad si módulo disponible. |
| `Get-NetFirewallPortFilter \| Where-Object { $_.LocalPort -eq '443' }` | Filtro explícito 443; no recoge rangos/Any. |
| `Get-NetFirewallAddressFilter \| Select-Object LocalAddress,RemoteAddress` | Direcciones, no inferir alcance sin regla. |
| `Get-NetFirewallRule -PolicyStore ActiveStore \| Measure-Object` | Número objetos, no flujos. |
| `netsh advfirewall show allprofiles` | Vista perfiles. |
| `netsh advfirewall show currentprofile` | Perfil actual según herramienta. |
| `netsh advfirewall firewall show rule name=all` | Listado histórico, sensible. |
| `Get-WinEvent -ListLog '*Firewall*'` | Logs disponibles, nombres pueden variar. |
| `Get-WinEvent -LogName 'Microsoft-Windows-Windows Firewall With Advanced Security/Firewall' -MaxEvents 10` | Eventos acotados si habilitado/autorizado. |

## macOS: firewall aplicación / PF

Manual local y versión. Consultas PF pueden necesitar sudo; no pfctl -e/-d/-f/-F. No modificar reglas/anchors.

| Consulta o expresión | Interpretación / precaución |
|---|---|
| `sw_vers` | Versión SO. |
| `uname -a` | Kernel. |
| `ifconfig -a` | Interfaces. |
| `netstat -rn -f inet` | Rutas IPv4. |
| `netstat -rn -f inet6` | Rutas IPv6. |
| `netstat -anv -p tcp` | Sockets TCP. |
| `netstat -anv -p udp` | Sockets UDP. |
| `lsof -nP -iTCP -sTCP:LISTEN` | Listeners y proceso según permisos. |
| `lsof -nP -iUDP` | UDP local. |
| `sysctl net.inet.ip.forwarding` | Forwarding v4. |
| `sysctl net.inet6.ip6.forwarding` | Forwarding v6. |
| `man pfctl` | Manual instalado. |
| `man pf.conf` | Sintaxis local. |
| `sudo pfctl -s info` | Estado y contadores. |
| `sudo pfctl -s rules` | Reglas filter. |
| `sudo pfctl -v -s rules` | Detalle/contadores. |
| `sudo pfctl -s nat` | Reglas de traducción. |
| `sudo pfctl -s states` | Estado, sensible. |
| `sudo pfctl -s Tables` | Tablas según versión. |
| `sudo pfctl -s Anchors` | Anchors según versión. |
| `sudo pfctl -s Interfaces` | Interfaces según PF. |
| ` /usr/libexec/ApplicationFirewall/socketfilterfw --getglobalstate` | Firewall de aplicaciones, estado. |
| ` /usr/libexec/ApplicationFirewall/socketfilterfw --getblockall` | Bloqueo entrante global. |
| ` /usr/libexec/ApplicationFirewall/socketfilterfw --getstealthmode` | Modo stealth. |
| ` /usr/libexec/ApplicationFirewall/socketfilterfw --getallowsigned` | Aplicaciones firmadas según herramienta. |
| ` /usr/libexec/ApplicationFirewall/socketfilterfw --listapps` | Apps registradas, sensible. |

**Total:** 78 ejemplos. No aplicar cambios de configuración como parte de esta unidad.
