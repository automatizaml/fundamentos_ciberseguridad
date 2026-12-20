# C — VPN, rutas de túnel y diagnóstico

[Índice](../README.md) · [Referencias](../../../docs/referencias.md)

No crear túneles, claves ni conexiones. Ejemplos de consulta del SO/daemon local propio ya instalado, con permisos. wg0/tailscale0 son nombres ficticios o habituales, comprobar inventario; nunca crear para que funcione. Endpoints, peer IDs y claves públicas son metadata sensible; no publicar salida; NO usar wg dump/showconf, private-key o preshared-keys ni exportar configuración. No ejecutar tailscale netcheck/ping/up ni pruebas remotas. R102–R105. Herramientas no verificadas aquí.

## WireGuard: estado acotado y rutas

wg show con campos específicos; no solicitar secretos ni configuración completa.

| Consulta o expresión | Interpretación / precaución |
|---|---|
| `wg --version` | Versión herramienta. |
| `wg --help` | Ayuda local. |
| `sudo wg show interfaces` | Interfaces WireGuard. |
| `sudo wg show all peers` | IDs públicos, sensibles. |
| `sudo wg show all allowed-ips` | Prefijos asignados. |
| `sudo wg show all endpoints` | Endpoints actuales, sensibles. |
| `sudo wg show all latest-handshakes` | Última negociación (epoch; cero si ninguna). |
| `sudo wg show all transfer` | Bytes recibidos/enviados por peer, no éxito app. |
| `sudo wg show all listen-port` | Puertos UDP locales. |
| `sudo wg show all persistent-keepalive` | Intervalos configurados. |
| `sudo wg show wg0 peers` | Peer IDs de interfaz concreta. |
| `sudo wg show wg0 allowed-ips` | Prefijos concretos. |
| `sudo wg show wg0 latest-handshakes` | Estado temporal. |
| `sudo wg show wg0 transfer` | Bytes acumulados. |
| `sudo wg show wg0 endpoints` | Direcciones exteriores. |
| `sudo wg show wg0 listen-port` | Puerto local. |
| `sudo wg show wg0 persistent-keepalive` | Keepalive configurado. |
| `ip -d link show type wireguard` | Interfaces del tipo si kernel/versión. |
| `ip -d link show dev wg0` | MTU/flag de enlace. |
| `ip -4 addr show dev wg0` | IP interior v4. |
| `ip -6 addr show dev wg0` | IP interior v6. |
| `ip -4 route show dev wg0` | Rutas v4 de interfaz. |
| `ip -6 route show dev wg0` | Rutas v6 de interfaz. |
| `ip rule show` | Reglas por política. |
| `ip -6 rule show` | Reglas v6. |
| `ip -4 route show table all` | Buscar conflictos y rutas alternativas. |
| `ip -6 route show table all` | Rutas alternativas IPv6. |
| `ss -lnu` | Sockets UDP (kernel puede no mostrar propietario). |
| `systemctl status wg-quick@wg0 --no-pager` | Estado unidad si existe; no iniciar. |
| `journalctl -u wg-quick@wg0 -n 20 --no-pager` | Logs acotados; sensible. |

## IPsec / OpenVPN

No iniciar/rekey/destruir asociaciones. Evitar ip xfrm state sin no-key porque puede imprimir material criptográfico. Consultas daemon local propio autorizado; verificar versión.

| Consulta o expresión | Interpretación / precaución |
|---|---|
| `swanctl --version` | Versión strongSwan. |
| `swanctl --help` | Ayuda. |
| `sudo swanctl --list-sas` | IKE/CHILD SAs; identidades/metadatos sensibles. |
| `sudo swanctl --list-conns` | Conexiones configuradas, datos sensibles. |
| `sudo swanctl --list-pols` | Políticas instaladas según daemon. |
| `sudo swanctl --stats` | Estadísticas del daemon. |
| `ip xfrm help` | Ayuda de subsistema. |
| `sudo ip xfrm policy list` | Selectores de políticas; no claves SA. |
| `sudo ip -s xfrm policy list` | Políticas/contadores. |
| `sudo ip xfrm state list nokeys` | SOLO si manual local confirma nokeys, no sustituir por list sin flag. |
| `sudo ip -s xfrm state list nokeys` | Estado/estadísticas sin clave, misma precaución. |
| `cat /proc/net/xfrm_stat` | Contadores XFRM según kernel. |
| `ip -d link show type xfrm` | Interfaces XFRM si existen. |
| `systemctl status strongswan --no-pager` | Servicio si nombre coincide. |
| `journalctl -u strongswan -n 20 --no-pager` | Logs daemon, datos sensibles. |
| `openvpn --version` | Versión OpenVPN. |
| `openvpn --help` | Ayuda/sintaxis, no crear sesión. |
| `ip -d link show type tun` | Interfaces TUN identificadas. |
| `ip -br addr show` | Direcciones de túnel e interfaces. |
| `systemctl list-units 'openvpn*' --no-pager` | Unidades existentes. |
| `systemctl status openvpn-client@lab --no-pager` | Nombre ficticio, no iniciar. |
| `journalctl -u openvpn-client@lab -n 20 --no-pager` | Metadatos log, no compartir. |

## Overlay administrado y plataforma

Solo lectura local del daemon propio existente; no iniciar sesión ni consultar control plane externo. En Tailscale status puede revelar toda la red; no publicar. Windows PowerShell local.

| Consulta o expresión | Interpretación / precaución |
|---|---|
| `tailscale version` | Versión instalada. |
| `tailscale --help` | Ayuda, no modificar. |
| `tailscale status` | Estado local reportado por daemon. |
| `tailscale status --json` | Vista estructurada sensible, no compartir. |
| `tailscale ip -4` | IP local overlay v4. |
| `tailscale ip -6` | IP local overlay v6. |
| `ip -br addr show dev tailscale0` | Interfaz Linux si existe. |
| `ip -4 route show dev tailscale0` | Rutas visibles, consultar tablas además. |
| `ip -6 route show dev tailscale0` | Rutas v6 visibles. |
| `ip rule show` | Política de routing. |
| `systemctl status tailscaled --no-pager` | Servicio local. |
| `journalctl -u tailscaled -n 20 --no-pager` | Logs acotados. |
| `Get-VpnConnection` | Perfiles VPN Windows del usuario. |
| `Get-VpnConnection -AllUserConnection` | Perfiles ámbito todos usuarios, permisos. |
| `Get-VpnConnection \| Select-Object Name,ConnectionStatus,TunnelType,SplitTunneling` | Resumen, sensible. |
| `Get-NetIPsecMainModeSA` | Asociaciones Windows, metadata. |
| `Get-NetIPsecQuickModeSA` | Asociaciones de modo rápido, metadata. |
| `Get-NetIPsecRule -PolicyStore ActiveStore` | Reglas IPsec configuradas. |
| `scutil --nc list` | macOS conexiones administradas visibles. |
| `scutil --dns` | Resolución macOS, metadata sensible. |

**Total:** 72 ejemplos. No aplicar cambios de configuración como parte de esta unidad.
