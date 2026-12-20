# Anexo D — DNS y DHCP: lectura de configuración y sintaxis

O = observar local, D = documentación, L condicional = consulta a un **DNS autoritativo propio, aislado, previamente configurado en 127.0.0.1 puerto 5300, sin recursión ni forwarding externo**, con la zona ficticia sad.example. Este módulo **no instala ni ejecuta** dicho DNS. Las consultas L son referencia para futura práctica supervisada; si no existe ese servicio propio y confirmado, NO ejecutarlas. No consultar resolutores públicos, enumerar registros externos, transferir zonas ni renovar/liberar DHCP. Los nombres/interfaces reales son sensibles. R62–R68, R72, R76.


## Linux: configuración y estado sin consultas DNS nuevas (O)

| Comando / expresión | Interpretación y límite |
|---|---|
| `cat /etc/resolv.conf` | Configuración stub; puede apuntar a servicio local |
| `readlink -f /etc/resolv.conf` | Ruta efectiva si symlink |
| `grep '^hosts:' /etc/nsswitch.conf` | Orden de fuentes, no resuelve |
| `resolvectl status` | Estado local systemd-resolved, si existe |
| `resolvectl dns` | DNS por interfaz |
| `resolvectl domain` | Dominios por interfaz |
| `resolvectl statistics` | Estadísticas caché del servicio |
| `resolvectl default-route` | Estado ruta DNS por interfaz |
| `nmcli device status` | Dispositivos gestionados si NetworkManager |
| `nmcli device show IFACE` | Datos interfaz propia, incluyendo DNS/DHCP si presentes |
| `nmcli -f GENERAL,IP4,IP6,DHCP4,DHCP6 device show IFACE` | Campos y opciones conocidas |
| `networkctl list` | Interfaces de systemd-networkd si existe |
| `networkctl status IFACE` | Configuración/enlace propia |
| `ip -4 addr show dev IFACE` | Dirección/prefijo; no prueba fuente |
| `ip -6 addr show dev IFACE` | IPv6 y tiempos reportados |
| `ip -4 route show default` | Puerta enlace actual |
| `ip -6 route show default` | Ruta IPv6; no implica DHCPv6 |
| `systemctl status systemd-resolved --no-pager` | Estado servicio local |
| `systemctl status systemd-networkd --no-pager` | Estado networkd |
| `journalctl -u systemd-resolved -n 20 --no-pager` | Últimos eventos autorizados; redactar nombres |
| `journalctl -u systemd-networkd -n 20 --no-pager` | Eventos de red/lease si disponibles |
| `journalctl -u NetworkManager -n 20 --no-pager` | Eventos local manager si instalado |
| `resolvectl --help` | D; sintaxis |
| `man resolv.conf` | D; configuración |
| `man nsswitch.conf` | D; orden fuentes |
| `man systemd.network` | D; DHCP/RA según versión |
| `nmcli --help` | D; ayuda |

## Windows y macOS: observaciones locales (O)

| Comando / expresión | Interpretación y límite |
|---|---|
| `Get-DnsClientServerAddress` | DNS configurados por interfaz |
| `Get-DnsClientServerAddress -AddressFamily IPv4` | IPv4 |
| `Get-DnsClientServerAddress -AddressFamily IPv6` | IPv6 |
| `Get-DnsClient` | Configuración cliente por interfaz |
| `Get-DnsClientGlobalSetting` | Configuración global del cliente |
| `Get-DnsClientCache` | Caché local; nombres sensibles |
| `Get-DnsClientCache \| Group-Object Status` | Agregado de estado caché, plataforma |
| `Get-NetIPConfiguration` | Direcciones, gateways y DNS |
| `Get-NetIPAddress \| Select-Object IPAddress,PrefixLength,PrefixOrigin,SuffixOrigin,AddressState` | Evidencia origen y estado |
| `Get-NetIPInterface \| Select-Object InterfaceAlias,AddressFamily,Dhcp` | Estado DHCP |
| `Get-NetIPInterface -AddressFamily IPv4` | IPv4 |
| `Get-NetIPInterface -AddressFamily IPv6` | IPv6 |
| `ipconfig /all` | DHCP enabled, lease, DNS, detalles |
| `ipconfig /displaydns` | Caché Windows; no publicar |
| `Get-Help Get-DnsClientCache -Examples` | D |
| `Get-Help Resolve-DnsName -Detailed` | D; no resuelve al pedir ayuda |
| `scutil --dns` | Resolvedores macOS visibles |
| `scutil --nwi` | Estado red macOS |
| `networksetup -listallhardwareports` | Mapea dispositivos |
| `networksetup -listallnetworkservices` | Nombres servicios |
| `networksetup -getdnsservers 'SERVICIO'` | DNS manual del servicio propio; scutil muestra vista efectiva |
| `networksetup -getinfo 'SERVICIO'` | Estado configuración del servicio |
| `ipconfig getpacket IFACE` | Lease DHCPv4 conocido en macOS si existe |
| `ipconfig getoption IFACE domain_name_server` | Opción DNS si soporte/lease |
| `ipconfig getoption IFACE lease_time` | Duración lease si soporte |
| `ifconfig IFACE` | Dirección interfaz propia |
| `man scutil` | D |
| `man ipconfig` | D; manual macOS |
| `man networksetup` | D |

## DNS: comandos L condicionales (BIND dig, solo mismo servidor propio 5300)

| Comando / expresión | Interpretación y límite |
|---|---|
| `dig @127.0.0.1 -p 5300 portal.sad.example. A +norecurse +time=1 +tries=1` | Pregunta A |
| `dig @127.0.0.1 -p 5300 portal.sad.example. AAAA +norecurse +time=1 +tries=1` | Pregunta AAAA |
| `dig @127.0.0.1 -p 5300 api.sad.example. CNAME +norecurse +time=1 +tries=1` | Alias |
| `dig @127.0.0.1 -p 5300 sad.example. SOA +norecurse +time=1 +tries=1` | SOA |
| `dig @127.0.0.1 -p 5300 sad.example. NS +norecurse +time=1 +tries=1` | Autoridad |
| `dig @127.0.0.1 -p 5300 sad.example. MX +norecurse +time=1 +tries=1` | Correo documental |
| `dig @127.0.0.1 -p 5300 sad.example. TXT +norecurse +time=1 +tries=1` | TXT, posible NODATA |
| `dig @127.0.0.1 -p 5300 portal.sad.example. CAA +norecurse +time=1 +tries=1` | CAA si existe |
| `dig @127.0.0.1 -p 5300 portal.sad.example. HTTPS +norecurse +time=1 +tries=1` | HTTPS RR si versión |
| `dig @127.0.0.1 -p 5300 ausente.sad.example. A +norecurse +time=1 +tries=1` | NXDOMAIN esperado en zona de ejemplo si ausente |
| `dig @127.0.0.1 -p 5300 portal.sad.example. A +tcp +norecurse +time=1 +tries=1` | Transporte TCP a autoridad propia |
| `dig @127.0.0.1 -p 5300 portal.sad.example. A +norecurse +time=1 +tries=1 +noall +answer` | Solo respuesta, no diagnostica errores por sí sola |
| `dig @127.0.0.1 -p 5300 portal.sad.example. A +norecurse +time=1 +tries=1 +noall +comments +question +answer` | Pregunta/código y respuesta |
| `dig @127.0.0.1 -p 5300 portal.sad.example. A +norecurse +time=1 +tries=1 +short` | Dato breve, pierde contexto de error |
| `dig @127.0.0.1 -p 5300 portal.sad.example. A +norecurse +time=1 +tries=1 +noedns` | Sin EDNS solo fixture autorizado |
| `dig @127.0.0.1 -p 5300 portal.sad.example. A +norecurse +time=1 +tries=1 +bufsize=1232` | Tamaño UDP anunciado, no garantiza PMTU |
| `dig @127.0.0.1 -p 5300 portal.sad.example. A +norecurse +time=1 +tries=1 +dnssec` | Solicita datos DNSSEC, no demuestra validación |
| `dig -v` | D; versión |
| `dig -h` | D; ayuda |
| `man dig` | D; manual |
| `man nslookup` | D; manual local si instalado |
| `man host` | D; manual |
| `python3 -B codigo/dns_binario.py` | Offline fixture (recomendado) |
| `python3 -B codigo/dns_cache.py` | Offline TTL |
| `python3 -B codigo/dhcp_concesion.py` | Offline lease |

**Total: 81 ejemplos.**

No ejecutar L sin DNS propio especial; +norecurse no garantiza por sí solo ausencia de tráfico del servicio si está mal configurado. Nunca usar +trace, AXFR, renovaciones/releases, flush de caché, cambio de DNS o broadcast en esta unidad. Consulta referencias de comandos según versión/OS; no se verificaron Windows, macOS ni DNS/DHCP real.