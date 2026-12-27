# Referencias y control de fuentes

Consulta inicial: 19-12-2026. Las fuentes respaldan conceptos; no se incorporan textos de terceros. Se revisarán versiones, erratas y vigencia al preparar nuevas lecciones.

| ID | Organización / documento | Uso |
|---|---|---|
| R01 | NIST. [CSRC Glossary: Information Security](https://csrc.nist.gov/glossary/term/information_security) | Principios de seguridad de la información |
| R02 | NIST. [Cybersecurity Framework 2.0, CSWP 29](https://csrc.nist.gov/pubs/cswp/29/the-nist-cybersecurity-framework-csf-20/final), 26-02-2024 | Resultados de ciberseguridad y seis funciones |
| R03 | NIST. [CSF 2.0: Guía de inicio rápido para pequeñas empresas (SP 1300 spa)](https://doi.org/10.6028/NIST.SP.1300.spa), 2024 | Ejemplo de inventario, priorización y gestión |
| R04 | Center for Internet Security. [CIS Controls Navigator, v8.1](https://www.cisecurity.org/controls/CIS-controls-navigator) | Inventario y controles técnicos |
| R05 | Python Software Foundation. [hashlib, documentación Python 3.12](https://docs.python.org/3.12/library/hashlib.html) | Uso de algoritmo SHA-256 |
| R06 | Biblioteca del Congreso Nacional de Chile. [Ley 21.459](https://www.bcn.cl/leychile/Navegar?idNorma=1177743), 2022 y modificaciones | Alcance jurídico de acceso y otras conductas; revisar texto vigente |
| R07 | ANCI Chile. [Ley Marco de Ciberseguridad](https://anci.gob.cl/normativa/ley-marco-ciberseguridad/), Ley 21.663 de 2024 | Marco institucional; aplicabilidad por entidad |
| R08 | Remzi H. Arpaci-Dusseau y Andrea C. Arpaci-Dusseau. [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/), v1.10 | Virtualización, concurrencia, memoria y persistencia |
| R09 | Intel. [Intel 64 and IA-32 Architectures Software Developer's Manuals](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html), volúmenes 1 y 3; [Vol. 3A, diciembre 2024](https://cdrdv2-public.intel.com/843856/253668-sdm-vol-3a-dec-24.pdf) | Arquitectura x86, protección, paginación e interrupciones |
| R10 | Arm. [Learn the Architecture: Exception model](https://developer.arm.com/-/media/Arm%20Developer%20Community/PDF/Learn%20the%20Architecture/Exception%20model.pdf), v1.0, 2019 | Niveles de excepción y modelo AArch64 |
| R11 | Python Software Foundation. [struct, Python 3.12](https://docs.python.org/3.12/library/struct.html) | Formato binario, endianidad y tamaños |
| R12 | ISO/IEC JTC 1/SC 22/WG 14. [N1570, borrador del comité de C11](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf), 12-04-2011, §§ 6.2.6, 6.3.1.3 y 7.24.2.1 | Representación de objetos, conversiones enteras y memcpy |
| R13 | Python Software Foundation. [os, Python 3.12](https://docs.python.org/3.12/library/os.html) | fsync, replace e identificación del proceso |
| R14 | NIST. [SP 800-193: Platform Firmware Resiliency Guidelines](https://csrc.nist.gov/pubs/sp/800/193/final), mayo 2018 | Protección, detección y recuperación de firmware |
| R15 | Linux man-pages. [credentials(7)](https://man7.org/linux/man-pages/man7/credentials.7.html) | Identificadores y credenciales de procesos |
| R16 | Linux man-pages. [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html) | Resolución de rutas y verificaciones |
| R17 | Linux man-pages. [proc_pid_status(5)](https://man7.org/linux/man-pages/man5/proc_pid_status.5.html) y [ps(1), procps-ng](https://man7.org/linux/man-pages/man1/ps.1.html) | Estado, credenciales y campos de procesos |
| R18 | Linux man-pages. [capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html) | Facultades de privilegio Linux |
| R19 | Manual Linux ACL. [acl(5)](https://man7.org/linux/man-pages/man5/acl.5.html) | ACL extendidas, máscara, ACL predeterminadas |
| R20 | Linux man-pages. [umask(2)](https://man7.org/linux/man-pages/man2/umask.2.html) | Máscara de creación y ACL predeterminada |
| R21 | systemd. [systemctl](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html), documentación consultada v263; comprobar versión instalada | Estado de unidades, habilitación y dependencias |
| R22 | Python Software Foundation. [subprocess](https://docs.python.org/3.12/library/subprocess.html) y [os](https://docs.python.org/3.12/library/os.html), Python 3.12 | Procesos, retorno, timeout y operaciones del sistema |
| R23 | Microsoft. [Access control components](https://learn.microsoft.com/en-us/windows/win32/secauthz/access-control-components) y [Access control lists](https://learn.microsoft.com/en-us/windows/desktop/SecAuthZ/access-control-lists) | Tokens, SID, DACL y SACL |
| R24 | Microsoft. [How AccessCheck Works](https://learn.microsoft.com/en-us/windows/win32/secauthz/how-dacls-control-access-to-an-object) | Evaluación ordenada de solicitudes de acceso |
| R25 | Microsoft. [How User Account Control works](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/user-account-control/how-it-works) | UAC y tokens administrativos |
| R26 | Microsoft. [AD DS overview](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/active-directory-domain-services), Windows Server 2016–2025 | Directorio, dominios, políticas y servicios relacionados |
| R27 | Microsoft. [Service Control Manager](https://learn.microsoft.com/en-us/windows/win32/services/service-control-manager) | Gestión de servicios Windows |
| R28 | Microsoft. [Management](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/?view=powershell-7.5), [Get-Acl](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-acl?view=powershell-7.5) y [Get-FileHash](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-filehash?view=powershell-7.5), referencia PowerShell 7.5 | Inventario, objetos y metadatos |
| R29 | systemd. [journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html), v263 consultada; Microsoft. [Get-WinEvent](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.diagnostics/get-winevent?view=powershell-7.5), PowerShell 7.5 | Consulta de eventos con filtros |
| R30 | Manuales GNU/Linux. [stat(1)](https://man7.org/linux/man-pages/man1/stat.1.html), [ip(8)](https://man7.org/linux/man-pages/man8/ip.8.html), [ss(8)](https://man7.org/linux/man-pages/man8/ss.8.html) | Catálogo local; verificar manuales y versiones de otras utilidades |
| R31 | Microsoft. [NetTCPIP](https://learn.microsoft.com/en-us/powershell/module/nettcpip/?view=windowsserver2025-ps), [ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/?view=windowsserver2025-ps), Windows Server 2025 | Cmdlets de red e identidad, requisitos dependientes del módulo |
| R32 | Microsoft. [Windows commands](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands), [wevtutil](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/wevtutil), [auditpol](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/auditpol) | Utilidades nativas Windows |
| R33 | Python Software Foundation. [The Python Tutorial](https://docs.python.org/3.12/tutorial/index.html), Python 3.12 | Tipos, control de flujo, funciones, módulos y excepciones |
| R34 | Python Software Foundation. [re](https://docs.python.org/3.12/library/re.html), Python 3.12 | Motor regex, grupos, flags, coincidencia completa |
| R35 | Python Software Foundation. [csv](https://docs.python.org/3.12/library/csv.html) y [json](https://docs.python.org/3.12/library/json.html), Python 3.12 | Formatos, lectores, serialización y límites |
| R36 | Python Software Foundation. [pathlib](https://docs.python.org/3.12/library/pathlib.html) y [hashlib](https://docs.python.org/3.12/library/hashlib.html), Python 3.12 | Rutas, objetos y hashing incremental |
| R37 | Python Software Foundation. [argparse](https://docs.python.org/3.12/library/argparse.html), Python 3.12 | Interfaz CLI y validación de opciones |
| R38 | Python Software Foundation. [unittest](https://docs.python.org/3.12/library/unittest.html), Python 3.12 | Descubrimiento, aserciones, fixtures y resultados |
| R39 | Python Software Foundation. [socket](https://docs.python.org/3.12/library/socket.html), Python 3.12 | Pares locales, sendall, recv y timeout |
| R40 | Python Software Foundation. [venv](https://docs.python.org/3.12/library/venv.html), Python 3.12 | Entornos virtuales e intérpretes |
| R41 | Proyecto Git. [git](https://git-scm.com/docs/git), [git-diff](https://git-scm.com/docs/git-diff) y [gitignore](https://git-scm.com/docs/gitignore), documentación consultada 19-12-2026; versión local 2.56.1 | Historial, índice, diferencias y archivos ignorados |
| R42 | GNU Bash. [Manual bash(1)](https://man7.org/linux/man-pages/man1/bash.1.html), consultado 19-12-2026; versión local Bash 5.2.37 | Expansiones, códigos de estado, pipelines y opciones |
| R43 | Microsoft. [about_Try_Catch_Finally](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_try_catch_finally?view=powershell-7.5) y [about_Automatic_Variables](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_automatic_variables?view=powershell-7.5), documentación PowerShell 7.5 | Excepciones y variables de estado nativo |

| R44 | ITU-T. [Recomendación X.200, modelo de referencia OSI](https://www.itu.int/ITU-T/recommendations/rec.aspx?lang=es&rec=2820), 1994; IETF [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122), 1989 | Modelos y arquitectura de Internet |
| R45 | IETF [RFC 9542](https://www.rfc-editor.org/info/rfc9542/), 2024; IANA [IEEE 802 Numbers](https://www.iana.org/assignments/ieee-802-numbers/ieee-802-numbers.xhtml) | Identificadores de enlace y EtherType |
| R46 | IETF [RFC 826](https://www.rfc-editor.org/rfc/rfc826), 1982 | ARP, resolución IPv4/Ethernet |
| R47 | IETF [RFC 791](https://www.rfc-editor.org/rfc/rfc791), 1981; [RFC 4632](https://www.rfc-editor.org/rfc/rfc4632), 2006; [RFC 3021](https://www.rfc-editor.org/rfc/rfc3021), 2000 | IPv4, CIDR y /31 punto a punto; RFC 791 tiene actualizaciones |
| R48 | IETF [RFC 1918](https://www.rfc-editor.org/rfc/rfc1918), 1996; [RFC 5737](https://www.rfc-editor.org/rfc/rfc5737), 2010; [RFC 3849](https://www.rfc-editor.org/rfc/rfc3849), 2004 | IPv4 privada y bloques IPv4/IPv6 de documentación |
| R49 | IETF [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200), 2017; [RFC 4291](https://www.rfc-editor.org/rfc/rfc4291), 2006 | IPv6, cabecera y direcciones |
| R50 | IETF [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861), 2007 | Neighbor Discovery y alcance de enlace |
| R51 | IEEE 802.1. [IEEE 802.1Q revision 2022](https://1.ieee802.org/maintenance/p802-1q-rev/); [página histórica 802.1Q](https://www.ieee802.org/1/pages/802.1Q.html) | Puentes y VLAN; no sustituye el texto normativo |
| R52 | IETF [RFC 768](https://www.rfc-editor.org/rfc/rfc768), 1980; [RFC 1071](https://www.rfc-editor.org/rfc/rfc1071), 1988 | UDP y cálculo de checksum |
| R53 | IETF OPSAWG [PCAP Capture File Format](https://datatracker.ietf.org/doc/draft-ietf-opsawg-pcap/), borrador -09 consultado | Estructura PCAP clásico; documento en proceso, no citar como RFC definitivo |
| R54 | Wireshark [User's Guide](https://www.wireshark.org/docs/wsug_html_chunked/); [Wireshark display filters](https://www.wireshark.org/docs/man-pages/wireshark-filter.html); [TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html) | Filtros de visualización y lectura; comprobar campos y versión instalada; para BPF consultar man tcpdump y man pcap-filter |
| R55 | Python Software Foundation [ipaddress](https://docs.python.org/3.12/library/ipaddress.html), Python 3.12 | Direcciones, interfaces, subredes y operaciones de prefijos |
| R56 | Linux [ip-neighbour(8)](https://man7.org/linux/man-pages/man8/ip-neighbour.8.html), [bridge(8)](https://man7.org/linux/man-pages/man8/bridge.8.html), Microsoft [NetTCPIP](https://learn.microsoft.com/en-us/powershell/module/nettcpip/?view=windowsserver2025-ps) | Consultas de red local; macOS consultar manuales instalados; verificar compatibilidad de comandos y permisos |

| R57 | IETF [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html), STD 7, 2022 | TCP: cabecera, secuencias, establecimiento y estados |
| R58 | IETF [RFC 768](https://www.rfc-editor.org/info/rfc768/), STD 6, 1980 (consultar actualizaciones); [RFC 8085](https://www.rfc-editor.org/info/rfc8085/), BCP 145, 2017 | UDP, datagramas y uso responsable/congestión |
| R59 | IETF [RFC 5681](https://www.rfc-editor.org/info/rfc5681/), 2009; [RFC 6298](https://www.rfc-editor.org/info/rfc6298/), 2011 | Congestión TCP clásica y cálculo de RTO |
| R60 | IETF [RFC 7323](https://www.rfc-editor.org/rfc/rfc7323.html), 2014; [RFC 2018](https://www.rfc-editor.org/rfc/rfc2018.html), 1996 | Window scaling, timestamps y selective acknowledgments |
| R61 | IETF [RFC 1071](https://www.rfc-editor.org/rfc/rfc1071.html), 1988; RFC 9293 | Checksum y cálculo aritmético de TCP, complementos al R52 |
| R62 | IETF [RFC 1034](https://www.rfc-editor.org/info/rfc1034/) y [RFC 1035](https://www.rfc-editor.org/info/rfc1035/), 1987; numerosas actualizaciones (consultar índices) | Arquitectura, RR y formato wire DNS |
| R63 | IETF [RFC 2308](https://www.rfc-editor.org/info/rfc2308/), 1998 (consultar actualizaciones) | Caché negativa y respuestas |
| R64 | IETF [RFC 6891](https://www.rfc-editor.org/rfc/rfc6891.html), 2013; [RFC 7766](https://www.rfc-editor.org/rfc/rfc7766.html), 2016 | EDNS(0), transporte DNS sobre TCP |
| R65 | IETF [RFC 4033](https://www.rfc-editor.org/rfc/rfc4033.html), 2005 (y documentos asociados 4034/4035 y actualizaciones) | Introducción y requisitos de DNSSEC |
| R66 | IETF [RFC 7858](https://www.rfc-editor.org/info/rfc7858/), 2016; [RFC 8484](https://www.rfc-editor.org/info/rfc8484/), 2018; [RFC 9250](https://www.rfc-editor.org/info/rfc9250/), 2022 | DoT, DoH, DoQ; protección del tramo de transporte |
| R67 | IETF [RFC 2131](https://www.rfc-editor.org/info/rfc2131/) y [RFC 2132](https://www.rfc-editor.org/info/rfc2132/), 1997 | DHCPv4, mensajes, estado y opciones |
| R68 | IETF [RFC 9915](https://www.rfc-editor.org/info/rfc9915/), STD 102, enero de 2026, obsoleta RFC 8415 | DHCPv6 actualizado; comparar ND/SLAAC, R49–R50 |
| R69 | IETF [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) y [RFC 9111](https://www.rfc-editor.org/info/rfc9111/), 2022 | Semántica y caching de HTTP |
| R70 | IETF [RFC 9112](https://www.rfc-editor.org/info/rfc9112/) y [RFC 9113](https://www.rfc-editor.org/info/rfc9113/), 2022 | HTTP/1.1 y HTTP/2, mensajes, frames y multiplexación |
| R71 | IANA [Service Name and Transport Protocol Port Number Registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml), consultado 20-12-2026 | Puertos registrados; significado no valida servicio |
| R72 | Python Software Foundation [socket](https://docs.python.org/3.12/library/socket.html), [http.server](https://docs.python.org/3.12/library/http.server.html), [http.client](https://docs.python.org/3.12/library/http.client.html), Python 3.12; [man ss](https://man7.org/linux/man-pages/man8/ss.8.html); Microsoft [Get-NetTCPConnection](https://learn.microsoft.com/en-us/powershell/module/nettcpip/get-nettcpconnection?view=windowsserver2025-ps), [Get-NetUDPEndpoint](https://learn.microsoft.com/en-us/powershell/module/nettcpip/get-netudpendpoint?view=windowsserver2025-ps), [Get-DnsClientServerAddress](https://learn.microsoft.com/en-us/powershell/module/dnsclient/get-dnsclientserveraddress) | API práctica, comandos de observación local; no producción http.server |
| R73 | IETF [RFC 9000](https://www.rfc-editor.org/info/rfc9000/), 2021 | QUIC v1, conexión, varint, frames, streams, migración |
| R74 | IETF [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446.html), 2018; [RFC 9001](https://www.rfc-editor.org/rfc/rfc9001.html), 2021 | TLS 1.3, protección QUIC, handshake, 0-RTT |
| R75 | IETF [RFC 9002](https://www.rfc-editor.org/info/rfc9002/), 2021; [RFC 9114](https://www.rfc-editor.org/rfc/rfc9114.html), 2022; [RFC 9204](https://www.rfc-editor.org/info/rfc9204/), 2022 | Recuperación/congestión QUIC, HTTP/3 y QPACK |
| R76 | curl [manual](https://curl.se/docs/manpage.html); Wireshark [TCP fields](https://www.wireshark.org/docs/dfref/t/tcp.html), [DNS fields](https://www.wireshark.org/docs/dfref/d/dns.html), [referencia de filtros](https://www.wireshark.org/docs/dfref/); ISC [BIND 9 manpages](https://bind9.readthedocs.io/en/latest/manpages.html) (rama dev consultada, usar manual de versión instalada) | Sintaxis de catálogos, campos y opciones; no ejecutar fuera de alcance |

| R77 | IETF [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812), 1995, consultar actualizaciones | Requisitos y comportamiento de routers IPv4, LPM, forwarding, TTL, ICMP |
| R78 | IETF [RFC 4632](https://www.rfc-editor.org/rfc/rfc4632), 2006; [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200), 2017 | CIDR, prefijos y cabecera IPv6; complementa R47–R49 |
| R79 | IETF [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122), 1989; [RFC 826](https://www.rfc-editor.org/rfc/rfc826), 1982; [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861), 2007 | Requisitos de hosts IPv4, ARP y ND, complementa R44/R46/R50 |
| R80 | IETF [RFC 2328](https://www.rfc-editor.org/rfc/rfc2328), 1998, y actualizaciones | OSPFv2, link-state, SPF, áreas |
| R81 | IETF [RFC 4271](https://www.rfc-editor.org/rfc/rfc4271), 2006; [RFC 6811](https://www.rfc-editor.org/rfc/rfc6811), 2013, consultar actualizaciones de ambos | BGP-4, atributos y selección; validación de origen de prefijos |
| R82 | IETF [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022), 2001, informativo | NAT tradicional, Basic NAT y NAPT |
| R83 | IETF [RFC 4787](https://www.rfc-editor.org/rfc/rfc4787), 2007; [RFC 5382](https://www.rfc-editor.org/rfc/rfc5382), 2008; [RFC 5508](https://www.rfc-editor.org/rfc/rfc5508), 2009 (ver actualizaciones) | Requisitos de comportamiento NAT para UDP, TCP e ICMP; no confundir con modelo de aula |
| R84 | Netfilter [nftables](https://netfilter.org/projects/nftables/), [conntrack-tools](https://netfilter.org/projects/conntrack-tools/), documentación consultada 20-12-2026 | Estado y traducción en Linux, herramientas y documentación oficial |
| R85 | IETF [RFC 6598](https://www.rfc-editor.org/rfc/rfc6598), 2012; [RFC 4193](https://www.rfc-editor.org/rfc/rfc4193), 2005 | Espacio compartido CGN 100.64/10 y ULA IPv6 |
| R86 | IETF [RFC 792](https://www.rfc-editor.org/rfc/rfc792), 1981; [RFC 4443](https://www.rfc-editor.org/rfc/rfc4443), 2006; [RFC 6633](https://www.rfc-editor.org/rfc/rfc6633), 2012 | ICMPv4/v6 y obsolescencia de Source Quench |
| R87 | IETF [RFC 1191](https://www.rfc-editor.org/rfc/rfc1191), 1990; [RFC 8201](https://www.rfc-editor.org/rfc/rfc8201), 2017; [RFC 8899](https://www.rfc-editor.org/rfc/rfc8899), 2020 | PMTUD IPv4, IPv6, DPLPMTUD |
| R88 | Linux iproute2 [ip-route(8)](https://man7.org/linux/man-pages/man8/ip-route.8.html), [ip-rule(8)](https://man7.org/linux/man-pages/man8/ip-rule.8.html), [ip-neighbour(8)](https://man7.org/linux/man-pages/man8/ip-neighbour.8.html), consulta 20-12-2026 | Consulta de rutas, reglas y vecinos; contrastar sintaxis versión local |
| R89 | Microsoft [Get-NetRoute](https://learn.microsoft.com/en-us/powershell/module/nettcpip/get-netroute?view=windowsserver2025-ps), [Find-NetRoute](https://learn.microsoft.com/en-us/powershell/module/nettcpip/find-netroute?view=windowsserver2025-ps), [ping](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ping), Windows Server 2025; macOS manuales instalados route, netstat, ping, traceroute | Consultas y diagnóstico; no verificar equivalencia por similitud de flags |
| R90 | Docker [Port publishing and mapping](https://docs.docker.com/engine/network/port-publishing/), [Bridge network driver](https://docs.docker.com/engine/network/drivers/bridge/), consulta 20-12-2026 | Publicación y diferencias según implementación/configuración |
| R91 | Netfilter [nft(8)](https://netfilter.org/projects/nftables/manpage.html), consulta 20-12-2026; consultar manual local | Hooks, prioridad, tablas, cadenas NAT, sintaxis de consulta |
| R92 | IETF [RFC 3704](https://www.rfc-editor.org/rfc/rfc3704), 2004 (ver actualizaciones); Linux [IP Sysctl](https://docs.kernel.org/networking/ip-sysctl.html), consulta 20-12-2026 | Filtrado de origen, forwarding y rp_filter |
| R93 | IETF [RFC 6146](https://www.rfc-editor.org/rfc/rfc6146), [RFC 6147](https://www.rfc-editor.org/rfc/rfc6147), 2011; [RFC 6877](https://www.rfc-editor.org/rfc/rfc6877), 2013; [RFC 6296](https://www.rfc-editor.org/rfc/rfc6296), 2011, experimental | Stateful NAT64, DNS64, 464XLAT y NPTv6 |
| R94 | Wireshark [ICMP fields](https://www.wireshark.org/docs/dfref/i/icmp.html), [IPv4 fields](https://www.wireshark.org/docs/dfref/i/ip.html), consulta 20-12-2026; R54 | Interpretación del PCAP y sintaxis de filtros de visualización (ver versión) |

| R95 | NIST [SP 800-41 Rev. 1, Guidelines on Firewalls and Firewall Policy](https://csrc.nist.gov/pubs/sp/800/41/r1/final), septiembre 2009 | Fundamentos y gestión de política de firewall, lectura histórica; contrastar implementación moderna |
| R96 | NIST [SP 800-207, Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final), agosto 2020 | Principios, PE/PA/PEP y acceso centrado en recursos |
| R97 | Netfilter [nftables manual](https://netfilter.org/projects/nftables/manpage.html), [conntrack-tools](https://netfilter.org/projects/conntrack-tools/); Linux [iptables(8)](https://man7.org/linux/man-pages/man8/iptables.8.html), [ip-xfrm(8)](https://man7.org/linux/man-pages/man8/ip-xfrm.8.html), consulta 20-12-2026 | Hooks, prioridad, veredictos, consultas, estados y políticas IPsec; contrastar manual instalado y no exportar claves |
| R98 | Ubuntu Server [Firewall/UFW](https://documentation.ubuntu.com/server/how-to/security/firewalls/); firewalld [firewall-cmd](https://firewalld.org/documentation/man-pages/firewall-cmd.html), consulta 20-12-2026 | Gestores y diferencias runtime/permanent |
| R99 | Microsoft [Windows Firewall Rules](https://learn.microsoft.com/en-us/windows/security/operating-system-security/network-security/windows-firewall/rules), [Get-NetFirewallRule](https://learn.microsoft.com/en-us/powershell/module/netsecurity/get-netfirewallrule?view=windowsserver2025-ps), consulta 20-12-2026 | Precedencia, perfiles, políticas y consultas NetSecurity |
| R100 | Apple [Block connections to your Mac with a firewall](https://support.apple.com/guide/mac-help/block-connections-to-your-mac-with-a-firewall-mh34041/mac), consulta 20-12-2026; consultar manuales PF de la versión instalada | Firewall de aplicaciones macOS y límites de equivalencia |
| R101 | Docker [Packet filtering and firewalls](https://docs.docker.com/engine/network/packet-filtering-firewalls/), [Docker with iptables](https://docs.docker.com/engine/network/firewall-iptables/), [Docker with nftables](https://docs.docker.com/engine/network/firewall-nftables/), consulta 20-12-2026 | Puertos publicados, bridge, DOCKER-USER y backend nftables documentado como experimental desde 29.0.0; verificar versión |
| R102 | WireGuard [sitio y descripción](https://www.wireguard.com/), [Protocol & Cryptography](https://www.wireguard.com/protocol/), [wg(8)](https://man7.org/linux/man-pages/man8/wg.8.html), consulta 20-12-2026 | Cryptokey routing, AllowedIPs, consulta de estado sin claves privadas |
| R103 | IETF [RFC 4301](https://www.rfc-editor.org/rfc/rfc4301), 2005; [RFC 7296](https://www.rfc-editor.org/rfc/rfc7296), 2014 (ver actualizaciones); strongSwan [swanctl list-sas](https://docs.strongswan.org/docs/latest/swanctl/swanctlListSas.html), documentación 6.2 consultada | Arquitectura IPsec, IKEv2, consultas de asociaciones |
| R104 | OpenVPN [2.6 manual](https://openvpn.net/community-docs/community-articles/openvpn-2-6-manual/), consulta 20-12-2026 | Arquitectura y manual versión 2.6, no equivalencia configuración WireGuard |
| R105 | Tailscale [CLI reference](https://tailscale.com/docs/reference/tailscale-cli), consulta 20-12-2026 | Overlay administrado y consultas de daemon local; no exportar metadatos ni realizar pruebas externas |
| R106 | Nginx [ngx_http_proxy_module](https://nginx.org/en/docs/http/ngx_http_proxy_module.html), [ngx_http_limit_req_module](https://nginx.org/en/docs/http/ngx_http_limit_req_module.html), consulta 20-12-2026 | Proxy, cabeceras, timeout y limitación; revisar versión instalada |
| R107 | IETF [RFC 7239, Forwarded HTTP Extension](https://www.rfc-editor.org/rfc/rfc7239), 2014; [RFC 6585](https://www.rfc-editor.org/rfc/rfc6585), 2012 | Metadata de proxy y 429; no confiar sin contrato de borde |
| R108 | IETF [RFC 8446 TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446), 2018; [RFC 9110 HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110), 2022; R96 | Tramos TLS, semántica HTTP y separación de autenticación/autorización |
| R109 | OWASP [Core Rule Set](https://coreruleset.org/), consulta 20-12-2026 | Principios de WAF y reglas generales, no prueba completa de seguridad de aplicación |
| R110 | Kubernetes [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/), [Ingress](https://kubernetes.io/docs/concepts/services-networking/ingress/), consulta 20-12-2026 | CNI enforcement, combinación de políticas y exposición L7; API Ingress congelada, Gateway recomendado |
| R111 | NIST [SP 800-82 Rev. 3, Guide to Operational Technology Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final), septiembre 2023; nota de borrador Rev.4 consultada 20-12-2026 | OT, seguridad física, zonas y segmentación; no aplicar pruebas activas |

| R112 | A. Menezes, P. van Oorschot y S. Vanstone, *Handbook of Applied Cryptography*, 1996, [cap. 2](https://cacr.uwaterloo.ca/hac/about/chap2.pdf), [cap. 4](https://cacr.uwaterloo.ca/hac/about/chap4.pdf) | Fundamentos matemáticos y primalidad; citar, no redistribuir el texto |
| R113 | Python 3.12: [tipos incorporados](https://docs.python.org/3.12/library/stdtypes.html), [pow](https://docs.python.org/3.12/library/functions.html#pow), [math](https://docs.python.org/3.12/library/math.html) | Representaciones, módulo, MCD, combinatoria y potencia |
| R114 | G. Jaeschke, [On strong pseudoprimes to several bases](https://cr.yp.to/bib/1993/jaeschke.pdf), *Mathematics of Computation* 61(204), 1993, pp. 915–926 | Cota de bases para Miller–Rabin; leer dominio exacto |
| R115 | NIST [FIPS 186-5, Digital Signature Standard](https://csrc.nist.gov/pubs/fips/186-5/final), 2023 | Primalidad y parámetros reales, no equivalentes al modelo |
| R116 | IETF [RFC 6090, Fundamental Elliptic Curve Cryptography Algorithms](https://www.rfc-editor.org/info/rfc6090/), 2011 | Álgebra de puntos y modelos |
| R117 | NIST [FIPS 197, Advanced Encryption Standard](https://csrc.nist.gov/pubs/fips/197/final), actualización editorial mayo 2023 | GF(2^8) y operaciones de AES |
| R118 | C. E. Shannon, [A Mathematical Theory of Communication](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf), 1948; Python 3.12 [fractions](https://docs.python.org/3.12/library/fractions.html); R112 | Información, combinatoria y cálculo racional |
| R119 | NIST [SP 800-90B](https://csrc.nist.gov/pubs/sp/800/90/b/final), 2018; IETF [RFC 4086](https://www.rfc-editor.org/info/rfc4086/), 2005 | Entropía de fuentes, requisitos de aleatoriedad |
| R120 | NIST [SP 800-90A Rev. 1](https://csrc.nist.gov/pubs/sp/800/90/a/r1/final), 2015; [SP 800-90C](https://csrc.nist.gov/pubs/sp/800/90/c/final) | DRBG y construcciones de generación de bits aleatorios; verificar ediciones vigentes |
| R121 | Python 3.12 [secrets](https://docs.python.org/3.12/library/secrets.html) | API para aleatoriedad criptográfica |
| R122 | Python 3.12 [random](https://docs.python.org/3.12/library/random.html) | Simulación determinista, no para secretos |
| R123 | R112, [cap. 9 del Handbook of Applied Cryptography](https://cacr.uwaterloo.ca/hac/about/chap9.pdf) | Colisiones, preimágenes y propiedades de funciones hash |
| R124 | NIST [SP 800-57 Part 1 Rev. 5](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final), 2020 | Fuerza criptográfica y gestión de claves, edición referenciada |
| R125 | P. W. Shor, [Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer](https://arxiv.org/abs/quant-ph/9508027); L. K. Grover, [A fast quantum mechanical algorithm for database search](https://arxiv.org/abs/quant-ph/9605043) | Modelos de coste cuántico, no afirmación sobre hardware actual |
| R126 | IETF [RFC 8017, PKCS #1 v2.2](https://www.rfc-editor.org/rfc/rfc8017), 2016 | Esquemas RSA normalizados |
| R127 | NIST [SP 800-56A Rev. 3](https://csrc.nist.gov/pubs/sp/800/56/a/r3/final), 2018 | Acuerdo de claves y requisitos adicionales |
| R128 | NIST [FIPS 203, Module-Lattice-Based Key-Encapsulation Mechanism Standard](https://csrc.nist.gov/pubs/fips/203/final), 2024 | ML-KEM; consultar erratas antes de una implementación |
| R129 | O. Regev, [On Lattices, Learning with Errors, Random Linear Codes, and Cryptography](https://doi.org/10.1145/1568318.1568324), JACM, 2009 | Fundamentos de LWE, hipótesis y reducciones |

| R130 | NIST [FIPS 180-4, Secure Hash Standard](https://csrc.nist.gov/pubs/fips/180-4/upd1/final), 2015; [FIPS 202, SHA-3 Standard](https://csrc.nist.gov/pubs/fips/202/final), 2015 | SHA-2, SHA-3, SHAKE; consultar revisiones y erratas |
| R131 | Python 3.12 [hashlib](https://docs.python.org/3.12/library/hashlib.html), [hmac](https://docs.python.org/3.12/library/hmac.html), [base64](https://docs.python.org/3.12/library/base64.html) | API incremental, comparación de etiquetas, codificación |
| R132 | IETF [RFC 2104, HMAC](https://www.rfc-editor.org/rfc/rfc2104), 1997 | Construcción HMAC; usar hash y perfil actuales pertinentes |
| R133 | NIST [SP 800-38A](https://csrc.nist.gov/pubs/sp/800/38/a/final), 2001; [SP 800-38E](https://csrc.nist.gov/pubs/sp/800/38/e/final), 2010 | Modos ECB/CBC/CTR y XTS, no garantizan autenticación de mensaje |
| R134 | NIST [SP 800-38D, GCM and GMAC](https://csrc.nist.gov/pubs/sp/800/38/d/final), 2007; revisión anunciada 2024 | GCM, GHASH, IV y límites; curso tag de 128 bits e IV de 96 |
| R135 | IETF [RFC 8439, ChaCha20 and Poly1305](https://www.rfc-editor.org/rfc/rfc8439), 2018 | ARX, autenticador polinómico y AEAD, vectores |
| R136 | IETF [RFC 5869, HKDF](https://www.rfc-editor.org/rfc/rfc5869), 2010 | Extract/Expand y vectores |
| R137 | Cryptography [AEAD](https://cryptography.io/en/stable/hazmat/primitives/aead/), [KDF](https://cryptography.io/en/stable/hazmat/primitives/key-derivation-functions/), [RSA](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/rsa/), [X25519](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/x25519/), [key wrapping](https://cryptography.io/en/stable/hazmat/primitives/keywrap/), consultadas 20-12-2026 | Contratos API; versión ejecutada en aula 50.0.0, documentación estable puede ser posterior |
| R138 | IETF [RFC 8018, PKCS#5 v2.1](https://www.rfc-editor.org/rfc/rfc8018), 2017; [RFC 7914, scrypt](https://www.rfc-editor.org/rfc/rfc7914), 2016 | PBKDF2 y scrypt |
| R139 | IETF [RFC 9106, Argon2](https://www.rfc-editor.org/rfc/rfc9106), 2021 | Argon2id, parámetros y diseño |
| R140 | OWASP [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), consultada 20-12-2026 | Recomendaciones y parámetros sujetos a calibración y vigencia |
| R141 | IETF [RFC 7748, Elliptic Curves for Security](https://www.rfc-editor.org/rfc/rfc7748), 2016; [RFC 9180, HPKE](https://www.rfc-editor.org/rfc/rfc9180.html), 2022 | X25519 y cifrado híbrido normalizado |
| R142 | IETF [RFC 3394, AES Key Wrap](https://www.rfc-editor.org/rfc/rfc3394), 2002; NIST [SP 800-38F](https://csrc.nist.gov/pubs/sp/800/38/f/final), 2012 | Envoltura autenticada de claves, no AEAD general de datos |
| R143 | NIST [SP 800-63B-4, Digital Identity Guidelines](https://csrc.nist.gov/pubs/sp/800/63/b/4/final), julio 2025 | Gestión de autenticadores y contraseñas |
| R144 | OWASP [Key Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html) y R124 | Ciclo de vida y separación de responsabilidades |
| R145 | OWASP [Cryptographic Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html), consulta 20-12-2026 | Diseño de almacenamiento, DEK/KEK y threat model |
| R146 | NIST [SP 800-185, SHA-3 Derived Functions](https://csrc.nist.gov/pubs/sp/800/185/final), 2016; borrador Rev.1 2026 | KMAC, cSHAKE, TupleHash; no confundir borrador con edición final |
| R147 | IETF [RFC 8785, JSON Canonicalization Scheme](https://www.rfc-editor.org/rfc/rfc8785), 2020 | Canonización inequívoca en perfil JCS |
| R148 | IETF [RFC 4231, HMAC-SHA2 Identifiers and Test Vectors](https://www.rfc-editor.org/rfc/rfc4231), 2005 | Vectores públicos HMAC-SHA256 y variantes |
| R149 | NIST [Cryptographic Algorithm Validation Program — Block Cipher Modes](https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program/cavp-testing-block-cipher-modes); R134 y R117 | Vectores y alcance de validación; ejecutar ejemplos no certifica implementación |
| R150 | OpenSSL [openssl-enc, 3.5](https://docs.openssl.org/3.5/man1/openssl-enc/), [openssl-dgst, 3.5](https://docs.openssl.org/3.5/man1/openssl-dgst/), [openssl-mac, 3.5](https://docs.openssl.org/3.5/man1/openssl-mac/) | Consultas CLI sintéticas; enc no admite AEAD GCM/CCM |

| R151 | IETF [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html) | X.509, CRL, extensiones y validación de rutas |
| R152 | IETF [RFC 9525](https://www.rfc-editor.org/rfc/rfc9525.html) | Identidad de servicio TLS, DNS-ID/IP-ID, SAN |
| R153 | IETF [RFC 7468](https://www.rfc-editor.org/rfc/rfc7468.html) | Codificación textual de estructuras PKIX |
| R154 | ITU-T [X.690](https://www.itu.int/rec/T-REC-X.690/en); IETF [RFC 2986](https://www.rfc-editor.org/rfc/rfc2986.html) | BER/DER y PKCS#10 CSR |
| R155 | IETF [RFC 6960](https://www.rfc-editor.org/rfc/rfc6960.html), [RFC 7633](https://www.rfc-editor.org/rfc/rfc7633.html) | OCSP y TLS Feature |
| R156 | IETF [RFC 8555](https://www.rfc-editor.org/rfc/rfc8555.html), [RFC 8737](https://www.rfc-editor.org/rfc/rfc8737.html), [RFC 9773](https://www.rfc-editor.org/rfc/rfc9773.html), [RFC 7638](https://www.rfc-editor.org/rfc/rfc7638.html) | ACME, TLS-ALPN-01, ARI y JWK thumbprint |
| R157 | IETF [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446.html) | TLS 1.3, handshake, registros, derivación, PSK y 0-RTT |
| R158 | IETF [RFC 8448](https://www.rfc-editor.org/rfc/rfc8448.html), sección 3 | Vector público TLS 1.3 |
| R159 | IETF [RFC 5246](https://www.rfc-editor.org/rfc/rfc5246.html), [RFC 7627](https://www.rfc-editor.org/rfc/rfc7627.html), [RFC 8996](https://www.rfc-editor.org/rfc/rfc8996.html) | TLS 1.2 histórico, EMS, deprecación TLS 1.0/1.1 |
| R160 | IETF [RFC 6066](https://www.rfc-editor.org/rfc/rfc6066.html), [RFC 7301](https://www.rfc-editor.org/rfc/rfc7301.html) | SNI y ALPN |
| R161 | IETF [RFC 8705](https://www.rfc-editor.org/rfc/rfc8705.html) | OAuth con mTLS y tokens ligados a certificado |
| R162 | IETF [RFC 9325](https://www.rfc-editor.org/rfc/rfc9325.html) | Recomendaciones de uso seguro TLS/DTLS |
| R163 | CA/B Forum [TLS Baseline Requirements](https://cabforum.org/working-groups/server/baseline-requirements/requirements/); Let's Encrypt [tipos de desafío](https://letsencrypt.org/docs/challenge-types/) | Política pública y desafíos; verificar vigencia de requisitos |
| R164 | cryptography [X.509](https://cryptography.io/en/latest/x509/), [Verification](https://cryptography.io/en/latest/x509/verification/) | Biblioteca de certificados y validación, distinguir versión instalada |
| R165 | OpenSSL 3.5 [verify](https://docs.openssl.org/3.5/man1/openssl-verify/), [x509](https://docs.openssl.org/3.5/man1/openssl-x509/), [req](https://docs.openssl.org/3.5/man1/openssl-req/), [crl](https://docs.openssl.org/3.5/man1/openssl-crl/), [s_client](https://docs.openssl.org/3.5/man1/openssl-s_client/) | Referencias CLI y validación |
| R166 | Python 3.12 [ssl](https://docs.python.org/3.12/library/ssl.html); curl [manpage](https://curl.se/docs/manpage.html) | MemoryBIO, SSLContext, cliente HTTPS |
| R167 | Nginx [SSL](https://nginx.org/en/docs/http/ngx_http_ssl_module.html), [proxy](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) | Terminación TLS y verificación upstream; no desplegado |
| R168 | IETF [RFC 9162](https://www.rfc-editor.org/rfc/rfc9162.html), [RFC 8659](https://www.rfc-editor.org/rfc/rfc8659.html) | Transparencia de certificados y CAA |


## Módulo 12 — Firma, evidencia y criptografía postcuántica

Referencias primarias consultadas para la edición del 20-12-2026. La normativa chilena se aplica según documento, acto, fecha y procedimiento; revisar texto vigente y asesoría profesional antes de decisiones productivas.

| ID | Fuente | Aplicación |
|---|---|---|
| R169 | NIST [FIPS 186-5](https://csrc.nist.gov/pubs/fips/186-5/final), [SP 800-186](https://csrc.nist.gov/pubs/sp/800/186/final); IETF [RFC 6979](https://www.rfc-editor.org/rfc/rfc6979.html) | DSS, curvas y generación determinista de nonce ECDSA |
| R170 | IETF [RFC 8017](https://www.rfc-editor.org/rfc/rfc8017.html) | RSA y EMSA-PSS |
| R171 | IETF [RFC 8032](https://www.rfc-editor.org/rfc/rfc8032.html) | EdDSA y vectores públicos |
| R172 | IETF [RFC 8785](https://www.rfc-editor.org/rfc/rfc8785.html), [RFC 4648](https://www.rfc-editor.org/rfc/rfc4648.html), [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259.html) | JCS, Base64url, JSON |
| R173 | IETF [RFC 7515](https://www.rfc-editor.org/rfc/rfc7515.html), [RFC 7518](https://www.rfc-editor.org/rfc/rfc7518.html), [RFC 8037](https://www.rfc-editor.org/rfc/rfc8037.html), [RFC 9864](https://www.rfc-editor.org/rfc/rfc9864.html) | JWS, algoritmos JOSE; RFC 9864 (octubre 2025) distingue identificadores plenamente especificados |
| R174 | IETF [RFC 5652](https://www.rfc-editor.org/rfc/rfc5652.html), [RFC 5035](https://www.rfc-editor.org/rfc/rfc5035.html); ETSI [EN 319 122-1 V1.3.1](https://www.etsi.org/deliver/etsi_en/319100_319199/31912201/01.03.01_60/en_31912201v010301p.pdf) (2023) | CMS, ESSCertIDv2 y CAdES |
| R175 | IETF [RFC 3161](https://www.rfc-editor.org/rfc/rfc3161.html), [RFC 5816](https://www.rfc-editor.org/rfc/rfc5816.html), [RFC 5612](https://www.rfc-editor.org/rfc/rfc5612.html) | Protocolo TSP, ESS y OID de ejemplo |
| R176 | PDF Association [Correcciones ISO 32000-2:2020, cláusula 12](https://pdf-issues.pdfa.org/32000-2-2020/clause12.html) | Estructura de firma PDF y revisiones |
| R177 | ETSI [EN 319 142-1 V1.3.1](https://www.etsi.org/deliver/etsi_en/319100_319199/31914201/01.03.01_60/en_31914201v010301p.pdf) (2026-11) | Perfiles baseline PAdES |
| R178 | ETSI [EN 319 102-1 V1.4.1](https://www.etsi.org/deliver/etsi_en/319100_319199/31910201/01.04.01_60/en_31910201v010401p.pdf) (2024-06) | Procedimientos de creación y validación |
| R179 | IETF [RFC 4998](https://www.rfc-editor.org/rfc/rfc4998.html) | Evidence Record Syntax, preservación |
| R180 | BCN [Ley 19.799](https://www.bcn.cl/leychile/navegar?idNorma=196640) (texto vigente consultado) | Documentos electrónicos, firma electrónica y servicios de certificación en Chile |
| R181 | BCN [Decreto 181](https://www.bcn.cl/leychile/navegar?idNorma=201668) | Reglamento Ley 19.799 |
| R182 | [Entidad Acreditadora](https://www.entidadacreditadora.gob.cl/); [TSL](https://www.entidadacreditadora.gob.cl/tls-trust-services-list/) | Prestadores acreditados y lista de confianza |
| R183 | Dirección del Trabajo [ORD. 1036](https://www.dt.gob.cl/legislacion/1624/w3-article-119945.html); [ORD. 738 de 13-11-2024](https://www.dt.gob.cl/legislacion/1624/articles-126929_recurso_1.pdf) | Requisitos de documentación laboral electrónica y consentimiento |
| R184 | BCN [Código del Trabajo](https://www.bcn.cl/leychile/navegar?idNorma=207436); DT [finiquito laboral electrónico](https://www.dt.gob.cl/portal/1628/w3-article-118104.html) | Actos laborales especiales y procedimiento oficial |
| R185 | BCN [Ley 21.719](https://www.bcn.cl/leychile/Navegar/imprimir?idNorma=1209272) | Protección y tratamiento de datos personales; vigencia 01-12-2026 |
| R186 | NIST [IR 8547 final](https://csrc.nist.gov/pubs/ir/8547/final) (octubre 2026) | Transición postcuántica; planificación NIST, no obligación chilena universal |
| R187 | NIST [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) (2024) | ML-KEM |
| R188 | NIST [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) (2024) | ML-DSA |
| R189 | NIST [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final) (2024) | SLH-DSA |
| R190 | NIST [SP 800-227](https://csrc.nist.gov/pubs/sp/800/227/final) | Recomendaciones KEM |
| R191 | OpenSSL 3.5 [cms](https://docs.openssl.org/3.5/man1/openssl-cms/), [ts](https://docs.openssl.org/3.5/man1/openssl-ts/), [pkeyutl](https://docs.openssl.org/3.5/man1/openssl-pkeyutl/); cryptography [asimétrica](https://cryptography.io/en/latest/hazmat/primitives/asymmetric/), [PKCS7](https://cryptography.io/en/latest/hazmat/primitives/asymmetric/serialization/#pkcs7); [pdfsig](https://manpages.debian.org/bookworm/poppler-utils/pdfsig.1.en.html) | Interfaces CLI y biblioteca, capacidades dependientes de versión |


## Módulo 13 — Metodologías de evaluación autorizada

Referencias primarias consultadas para la edición del 20-12-2026. Se utilizan conceptos metodológicos, no reproducimos procedimientos de intrusión. Requisitos o marcos no implican conformidad ni permiso legal. Verificar textos vigentes y aplicabilidad antes de evaluaciones reales.

| ID | Fuente | Aplicación |
|---|---|---|
| R192 | NIST [SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final) (septiembre 2008) | Planificar y realizar evaluaciones técnicas y analizar resultados; guía histórica, no catálogo actualizado de herramientas |
| R193 | NIST [SP 800-53A Rev. 5](https://csrc.nist.gov/pubs/sp/800/53/a/r5/final) (enero 2022; release 5.2.0, 27-08-2025) | Examen, entrevista, prueba, plan y ajuste de procedimientos |
| R194 | OWASP [WSTG v4.2](https://wstg.owasp.org/v4.2/) (estable consultada) | Orientación versionada de evaluación web; se desarrolla v5.0 |
| R195 | OWASP [ASVS 5.0.0](https://asvs.owasp.org/) (30-05-2025) | Requisitos de verificación de aplicaciones; no equivalencia con pruebas parciales |
| R196 | BCN [Ley 21.459](https://www.bcn.cl/leychile/navegar?i=1177743), texto con modificaciones de Ley 21.663 | Delitos informáticos, autorización, alcance y condiciones legales específicas |
| R197 | BCN [Ley 21.663](https://www.bcn.cl/leychile/navegar?i=1202434) | Marco de ciberseguridad y reporte de incidentes según aplicabilidad |
| R198 | BCN [Ley 21.719](https://www.bcn.cl/leychile/navegar?i=1209272&f=2026-12-01) (vigencia general 01-12-2026) | Protección/tratamiento de datos personales |
| R199 | NIST [SP 800-30 Rev. 1](https://csrc.nist.gov/pubs/sp/800/30/r1/final) (septiembre 2012) | Evaluaciones de riesgo, contexto y limitaciones |
| R200 | IETF [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111.html) (junio 2022), especialmente §5.2 | Semántica de caché HTTP; no-store no garantiza privacidad absoluta |
| R201 | FIRST [CVSS v4.0, Specification Document](https://www.first.org/cvss/v4.0/specification-document) | Grupos de métricas y severidad; no calculador implementado |
| R202 | FIRST [EPSS FAQ](https://www.first.org/epss/faq), [Using EPSS](https://www.first.org/epss/using-epss) | Probabilidad de actividad observable para CVE en 30 días; no riesgo local |
| R203 | CISA [KEV Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog), [When to Issue VEX Information](https://www.cisa.gov/sites/default/files/2023-11/When-to-Issue-a-VEX-508c.pdf) (2023); catálogo no abierto en la consulta, concepto corroborado por publicación CISA | Evidencia de explotación conocida, aplicabilidad y actualización de contexto |
| R204 | [CVE Program](https://www.cve.org/), [MITRE CWE About](https://cwe.mitre.org/about/) | Diferencia vulnerabilidad divulgada y tipo de debilidad |
| R205 | Python 3.12 [unittest](https://docs.python.org/3.12/library/unittest.html), [sqlite3](https://docs.python.org/3.12/library/sqlite3.html), [http.server](https://docs.python.org/3.12/library/http.server.html), [http.client](https://docs.python.org/3.12/library/http.client.html), [fractions](https://docs.python.org/3.12/library/fractions.html), [hashlib](https://docs.python.org/3.12/library/hashlib.html), [csv](https://docs.python.org/3.12/library/csv.html) | Interfaces de biblioteca estándar y ejemplos ejecutados con 3.12.16 |


## Módulo 14 — Inventario y exposición de activos autorizados

Referencias primarias de base para la edición 20-12-2026. Consultar documentación aplicable a la versión instalada. Los modelos del aula no implementan los estándares completos ni certifican cumplimiento.

| ID | Fuente | Aplicación |
|---|---|---|
| R206 | NIST [CSF 2.0](https://csrc.nist.gov/pubs/cswp/29/the-nist-cybersecurity-framework-csf-20/final) | ID.AM, identificación y gestión de activos |
| R207 | CIS [Controls Navigator](https://www.cisecurity.org/controls/cis-controls-navigator) | Controles de inventario empresarial/software y gestión de cuentas/accesos |
| R208 | CIS [Controls Assessment Specification](https://cas.docs.cisecurity.org/en/latest/source/Controls2/) | Cobertura, inventario de software y medición |
| R209 | [RFC 5737](https://www.rfc-editor.org/rfc/rfc5737.html), [RFC 3849](https://www.rfc-editor.org/rfc/rfc3849.html), [RFC 2606](https://www.rfc-editor.org/rfc/rfc2606.html) | Direcciones de documentación IPv4/IPv6 y nombres reservados |
| R210 | Linux [proc_pid_net(5)](https://man7.org/linux/man-pages/man5/proc_pid_net.5.html), kernel [proc_net_tcp](https://www.kernel.org/doc/html/latest/networking/proc_net_tcp.html) | Namespace y tablas proc; interfaces de diagnóstico, no inventario estable |
| R211 | Linux [ss(8)](https://man7.org/linux/man-pages/man8/ss.8.html), [ipv6(7)](https://man7.org/linux/man-pages/man7/ipv6.7.html) | Filtros de sockets, IPv6 y comportamiento V6ONLY |
| R212 | [RFC 1918](https://www.rfc-editor.org/rfc/rfc1918.html), [RFC 6598](https://www.rfc-editor.org/rfc/rfc6598.html), [RFC 4193](https://www.rfc-editor.org/rfc/rfc4193.html), [RFC 4291](https://www.rfc-editor.org/rfc/rfc4291.html), Python [ipaddress](https://docs.python.org/3.12/library/ipaddress.html) | Clasificación de direcciones, no alcance efectivo |
| R213 | Python 3.12 [socket](https://docs.python.org/3.12/library/socket.html), [os](https://docs.python.org/3.12/library/os.html) | Creación local, opciones y descriptor |
| R214 | systemd [systemctl](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html), [systemd.socket](https://www.freedesktop.org/software/systemd/man/latest/systemd.socket.html) | Activación, estados y unidades socket |
| R215 | IETF [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034.html), [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html) | DNS y registros de recursos, TTL |
| R216 | IETF [RFC 3596](https://www.rfc-editor.org/rfc/rfc3596.html) | Registros AAAA |
| R217 | Docker [Port publishing](https://docs.docker.com/engine/network/port-publishing/) | Publicaciones, modos de gateway y caveat de localhost en versiones anteriores a 28.0.0 |
| R218 | Docker [Compose services](https://docs.docker.com/reference/compose-file/services/), [Bridge driver](https://docs.docker.com/engine/network/drivers/bridge/) | Modelo declarado y redes bridge |
| R219 | AWS [Security groups](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html) | Reglas permisivas y seguimiento de estado |
| R220 | AWS [Network ACLs](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html) | Orden de evaluación, políticas sin estado y dirección de tráfico |
| R221 | Nginx [How nginx processes a request](https://nginx.org/en/docs/http/request_processing.html) | Selección de servidor y ubicación, límites del contrato simbólico |
| R222 | IETF [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html), [RFC 9525](https://www.rfc-editor.org/rfc/rfc9525.html) | PKI e identidad de servicio, no basta metadata |
| R223 | PostgreSQL [Connection settings](https://www.postgresql.org/docs/19/runtime-config-connection.html), [pg_hba.conf](https://www.postgresql.org/docs/19/auth-pg-hba-conf.html) | Bind, SSL y autenticación como aspectos separados |
| R224 | [CycloneDX specification](https://cyclonedx.org/specification/overview/), [SPDX](https://spdx.dev/specifications/), [OCI descriptor](https://github.com/opencontainers/image-spec/blob/main/descriptor.md) | Inventario de componentes y descripción de contenido por digest |
| R225 | Microsoft [Get-NetTCPConnection](https://learn.microsoft.com/en-us/powershell/module/nettcpip/get-nettcpconnection), [Get-NetUDPEndpoint](https://learn.microsoft.com/en-us/powershell/module/nettcpip/get-netudpendpoint), [lsof(8)](https://man7.org/linux/man-pages/man8/lsof.8.html) | Consultas de referencia por proceso propio, no ejecutadas en Windows/macOS |


## Módulo 15 — Vulnerabilidades, CVE/CWE, CVSS y EPSS

Referencias primarias de base para la edición 20-12-2026. Se utilizan mecanismos y definiciones, sin reproducir pruebas de explotación ni avisos operativos específicos. Los modelos son originales de aula, no implementaciones certificadas ni herramientas de producción.

| ID | Fuente | Aplicación |
|---|---|---|
| R226 | [CVE Program](https://www.cve.org/), [Terminology (archivo histórico)](https://www.cve.org/Resources/Media/Archives/OldWebsite/about/terminology.html) | Identificadores, CNA y estados |
| R227 | CVE Quality Working Group [CVE JSON Record Format](https://github.com/CVEProject/cve-schema) | Esquema de registros/versión y contenedores; no validado por el modelo |
| R228 | NIST [NVD Vulnerability API](https://nvd.nist.gov/developers/vulnerabilities) (página sin líneas legibles al consultar) | Enriquecimiento y condiciones de aplicabilidad; no API en el aula |
| R229 | MITRE [CVE→CWE Root Cause Mapping](https://cwe.mitre.org/documents/cwe_usage/guidance.html), [CWE](https://cwe.mitre.org/) | Mapeo y abstracción de debilidades |
| R230 | Linux kernel [Memory management concepts](https://www.kernel.org/doc/html/latest/admin-guide/mm/concepts.html) | Memoria virtual, MMU y páginas |
| R231 | MITRE [CWE-125](https://cwe.mitre.org/data/definitions/125.html), [CWE-787](https://cwe.mitre.org/data/definitions/787.html), [CWE-190](https://cwe.mitre.org/data/definitions/190.html), [CWE-416](https://cwe.mitre.org/data/definitions/416.html) | Errores de límites, enteros y lifetime |
| R232 | OWASP [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | Invariantes de autorización y pruebas de control |
| R233 | [Semantic Versioning 2.0.0](https://semver.org/) | Precedencia y metadata |
| R234 | Python Packaging [Version specifiers](https://packaging.python.org/en/latest/specifications/version-specifiers/) | Semántica PEP 440, no implementada por comparador de aula |
| R235 | OpenSSF [OSV schema 1.9.3](https://ossf.github.io/osv-schema/) (30-11-2026) | Rangos, eventos, ecosistema y aliases |
| R236 | Debian [Policy 4.7.4.1, control fields §5.6.12](https://www.debian.org/doc/debian-policy/ch-controlfields.html) | Epoch, versión upstream y revisión |
| R237 | Canonical [Ubuntu Security Notices](https://ubuntu.com/security/notices), Debian [Security FAQ](https://www.debian.org/security/faq) | Avisos por release y backports |
| R238 | [CycloneDX](https://cyclonedx.org/specification/overview/), [SPDX](https://spdx.dev/specifications/) | SBOM y metadatos |
| R239 | [Package URL](https://www.packageurl.org/), OCI [Descriptor](https://github.com/opencontainers/image-spec/blob/main/descriptor.md) | Identidad y digest de artefacto |
| R240 | CISA [Minimum requirements for VEX](https://www.cisa.gov/sites/default/files/2023-04/minimum-requirements-for-vex-508c.pdf) | Estados y requisitos de comunicación |
| R241 | OASIS [CSAF 2.0 Errata 01](https://docs.oasis-open.org/csaf/csaf/v2.0/csaf-v2.0.html) (26-01-2024) | Formato de información y perfil VEX |
| R242 | [OpenVEX specification](https://github.com/openvex/spec) | Alternativa de formato VEX |
| R243 | FIRST [CVSS v3.1 Specification](https://www.first.org/cvss/v3.1/specification-document) §7 y apéndice A | Métricas, ecuaciones y redondeo |
| R244 | FIRST [CVSS 3.1 Examples](https://www.first.org/cvss/v3.1/examples), [Calculator](https://www.first.org/cvss/calculator/3.1) | Comparación de puntuaciones publicadas 6.4 y 3.1; calculador UI no ejecutado |
| R245 | FIRST [CVSS v4.0 Specification](https://www.first.org/cvss/v4.0/specification-document), [Calculator](https://www.first.org/cvss/calculator/4.0) | Grupos, MacroVectors e interpolación; extensión 15.21 implementa scoring con datos fijados |
| R246 | FIRST [CVSS v4.0 User Guide](https://www.first.org/cvss/v4.0/user-guide), [Examples](https://www.first.org/cvss/v4.0/examples) | Interpretación, nomenclatura y límites |
| R247 | FIRST [EPSS FAQ](https://www.first.org/epss/faq) | Probabilidad de 30 días y percentil |
| R248 | FIRST [EPSS How it works](https://www.first.org/epss/how-it-works) | Calibración, evaluación, cobertura, precisión, esfuerzo |
| R249 | CISA [KEV Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog), [CPG checklist](https://www.cisa.gov/sites/default/files/publications/CISA_CPG_CHECKLIST_12052022.pdf) | Concepto de evidencia conocida; catálogo no accesible al abrir, no se consultaron entradas |
| R250 | CISA [SSVC guide](https://www.cisa.gov/sites/default/files/publications/cisa-ssvc-guide%20508c.pdf) | Árbol categórico de decisiones; política de aula no SSVC |
| R251 | NIST [SP 800-40 Rev. 4](https://csrc.nist.gov/pubs/sp/800/40/r4/final) (abril 2022) | Gestión empresarial de parches y verificación |
| R252 | PostgreSQL [Upgrading a PostgreSQL Cluster](https://www.postgresql.org/docs/current/upgrading.html) y Python [unittest](https://docs.python.org/3.12/library/unittest.html), [decimal](https://docs.python.org/3.12/library/decimal.html) | Cambio, continuidad, regresión y números decimales |

| R253 | FIRST [CVSS 4.0 Implementation Guide](https://www.first.org/cvss/v4.0/implementation-guide), [FAQ](https://www.first.org/cvss/v4.0/faq) | Implementación, nomenclatura y equivalencia de tres ejemplos con score 8.7 |
| R254 | FIRST [CVSS v4.0 calculator, revisión c5b0d409ae9f57c44264c6ce5f27d89298e1d32a](https://github.com/FIRSTdotorg/cvss-v4-calculator/tree/c5b0d409ae9f57c44264c6ce5f27d89298e1d32a), [licencia](https://github.com/FIRSTdotorg/cvss-v4-calculator/blob/c5b0d409ae9f57c44264c6ce5f27d89298e1d32a/LICENSE) | Tablas externas identificadas por blob; referencia de contraste local; no redistribuidas |

## Módulo 16 — Validación controlada y remediación

| ID | Fuente primaria | Alcance |
|---|---|---|
| R255 | NIST [SP 800-218 SSDF v1.1](https://csrc.nist.gov/pubs/sp/800/218/final), febrero 2022 | Desarrollo seguro, verificar y remediar causas |
| R256 | OWASP [Application Security Verification Standard 5.0.0](https://owasp.org/www-project-application-security-verification-standard/) | Marco de requisitos y pruebas; módulo no equivale a certificación |
| R257 | OWASP [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | Denegar por defecto, permisos por petición |
| R258 | OWASP [Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) | Validación sintáctica/semántica, independencia de otros controles |
| R259 | Python [json](https://docs.python.org/3.12/library/json.html), [unicodedata](https://docs.python.org/3.12/library/unicodedata.html), 3.12 | Parsers, normalización y tipos |
| R260 | Python [unittest](https://docs.python.org/3.12/library/unittest.html), 3.12 | Fixtures, casos, subtests y aserciones |
| R261 | Python [sqlite3](https://docs.python.org/3.12/library/sqlite3.html), 3.12 | Parámetros DB-API, control de transacción y backup |
| R262 | SQLite [Transaction](https://www.sqlite.org/lang_transaction.html) | BEGIN, COMMIT, ROLLBACK, restricciones de la demostración secuencial |
| R263 | SQLite [Foreign Key Support](https://www.sqlite.org/foreignkeys.html) | FK compuesta, activación por conexión |
| R264 | OWASP [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) | Datos de evento, exclusión de secretos, fallas de logging |
| R265 | IETF [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), junio 2022 | Semántica HTTP; analogía de estados, idempotencia, precondiciones |
| R266 | OWASP [Authorization Patterns](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Patterns_Cheat_Sheet.html) | PEP, PDP, aplicación contextual |
| R267 | Python [hashlib](https://docs.python.org/3.12/library/hashlib.html), 3.12 | Digests y límites de evidencia |
| R268 | IETF [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111.html), junio 2022 | Caché HTTP; no implementada en el modelo |
| R269 | SQLite [Online Backup API](https://www.sqlite.org/backup.html) | Copia y restauración de bases; laboratorio en memoria |
| R270 | Git [documentación de diff](https://git-scm.com/docs/git-diff) y [referencia](https://git-scm.com/docs) | Revisión de cambios y artefacto; comandos de referencia E |
| R271 | Microsoft [Get-FileHash](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-filehash) | Hash de archivo de aula (PowerShell no ejecutado) |
| R272 | SQLite [Command Line Shell](https://www.sqlite.org/cli.html) | CLI, memoria y consulta de versión (no ejecutada) |

Consulta de las referencias de documentación: 20-12-2026; versiones fijas indicadas cuando corresponde. Complemento: R192 y R251 de unidades previas. No se distribuyen textos ajenos.

## Módulo 17 — Arquitectura web, amenazas y DevSecOps

| ID | Fuente primaria | Alcance |
|---|---|---|
| R273 | OWASP [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), [Threat Modeling Process](https://owasp.org/www-community/Threat_Modeling_Process) (histórico) | DFD, límites y validación del modelo |
| R274 | Microsoft [Threat Modeling Tool threats](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats) | Categorías STRIDE |
| R275 | OWASP [ASVS](https://owasp.org/www-project-application-security-verification-standard/), [Top 10](https://owasp.org/www-project-top-ten/) | Requisitos y riesgos, propósitos diferentes; no certificación |
| R276 | OWASP [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | Autorización por solicitud, denegación y mínimo privilegio; complemento R257 |
| R277 | OWASP [SAMM](https://owasp.org/projects/samm) y NIST SSDF (R255) | Mejora de prácticas y requisitos |
| R278 | MDN [Same-origin policy](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Same-origin_policy) | Esquema, host, puerto, aislamiento de navegador |
| R279 | MDN [CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS) | Intercambio de respuestas, credenciales y preflight |
| R280 | Next.js [Data Security](https://nextjs.org/docs/app/guides/data-security) | Límites servidor/cliente, DTO y acceso a datos |
| R281 | FastAPI [Behind a Proxy](https://fastapi.tiangolo.com/advanced/behind-a-proxy/) | Cabeceras reenviadas y prefijos |
| R282 | Nginx [HTTP proxy module](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) | Semántica proxy, reescritura y cabeceras |
| R283 | PostgreSQL [Row Security Policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) | Políticas de filas y privilegios; no se ejecuta PostgreSQL |
| R284 | Docker [Building best practices](https://docs.docker.com/build/building/best-practices/) | Imágenes base, construcción y límites |
| R285 | OWASP [HTTP Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html), Python [http.server](https://docs.python.org/3.12/library/http.server.html) | Contrato y laboratorio loopback (servidor no productivo) |
| R286 | Docker [Use secrets in Compose](https://docs.docker.com/compose/how-tos/use-secrets/) | Entrega explícita de secretos; no se usa Compose |
| R287 | Python [ast](https://docs.python.org/3.12/library/ast.html) | Árbol sintáctico, análisis limitado |
| R288 | CycloneDX [Specification overview](https://cyclonedx.org/specification/overview/), OWASP [Dependency-Check](https://owasp.org/www-project-dependency-check/) | Inventario, grafo y avisos; formato de aula no certificado |
| R289 | Python [zipfile](https://docs.python.org/3.12/library/zipfile.html) y hashlib (R267) | ZIP, metadatos fijos, verificación de bytes |
| R290 | SLSA [v1.2](https://slsa.dev/spec/v1.2/), [Build track basics](https://slsa.dev/spec/v1.2/build-track-basics), [Requirements](https://slsa.dev/spec/v1.2/build-requirements), [Provenance](https://slsa.dev/spec/v1.2/build-provenance) | Identidad, autenticidad y procedencia; no se acredita ningún nivel |
| R291 | GitHub [Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use) | Privilegios, acciones fijadas, entradas y aislamiento; plan de aula no operativo |
| R292 | Google SRE [Canarying releases](https://sre.google/workbook/canarying-releases/) | Progresión y métricas; umbrales locales ilustrativos |

Consulta de documentación primaria: 20-12-2026. Complementos: R255–R268 y R270–R271 para requisitos, pruebas, hashes, HTTP y Git. No se distribuyen textos ajenos.

## Módulo 18 — Inyección SQL y seguridad de bases de datos

| ID | Fuente primaria | Alcance |
|---|---|---|
| R293 | OWASP [SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) | Separación datos/estructura, privilegio mínimo |
| R294 | PostgreSQL 17 [Message Flow](https://www.postgresql.org/docs/17/protocol-flow.html) | Parse/Bind/Execute y protocolo |
| R295 | PostgreSQL 17 [PREPARE](https://www.postgresql.org/docs/17/sql-prepare.html), [EXPLAIN](https://www.postgresql.org/docs/17/sql-explain.html) | Plan genérico/personalizado, estimación frente a ejecución |
| R296 | OWASP [Query Parameterization](https://cheatsheetseries.owasp.org/cheatsheets/Query_Parameterization_Cheat_Sheet.html) | Parámetros y APIs |
| R297 | psycopg 3 [Passing parameters](https://www.psycopg.org/psycopg3/docs/basic/params.html), Python 3.12 [sqlite3](https://docs.python.org/3.12/library/sqlite3.html) | Bind, marcadores distintos y DB-API; psycopg no instalado |
| R298 | psycopg 3 [SQL string composition](https://www.psycopg.org/psycopg3/docs/api/sql.html) | Identifier y composición controlada |
| R299 | PostgreSQL 17 [Constraints](https://www.postgresql.org/docs/17/ddl-constraints.html) | PK, UNIQUE, FK, NULL y CHECK |
| R300 | PostgreSQL 17 [Row Security Policies](https://www.postgresql.org/docs/17/ddl-rowsecurity.html) | RLS efectiva, propietario, bypass, integridad |
| R301 | OWASP [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | Identidad, denegación, autorización por recurso |
| R302 | PostgreSQL 17 [Privileges](https://www.postgresql.org/docs/17/ddl-priv.html), [Role Membership](https://www.postgresql.org/docs/17/role-membership.html) | ACL, ownership, membresías |
| R303 | PostgreSQL 17 [Schemas](https://www.postgresql.org/docs/17/ddl-schemas.html), [ALTER DEFAULT PRIVILEGES](https://www.postgresql.org/docs/17/sql-alterdefaultprivileges.html) | Resolución y defaults de ACL |
| R304 | PostgreSQL 17 [CREATE POLICY](https://www.postgresql.org/docs/17/sql-createpolicy.html) | Permisivas/restrictivas, USING, WITH CHECK |
| R305 | PostgreSQL 17 [System Information Functions](https://www.postgresql.org/docs/17/functions-info.html), [CREATE FUNCTION](https://www.postgresql.org/docs/17/sql-createfunction.html) | Contexto de seguridad, permisos y evaluación |
| R306 | PostgreSQL 17 [SET](https://www.postgresql.org/docs/17/sql-set.html), [System Administration Functions](https://www.postgresql.org/docs/17/functions-admin.html) | Variables y alcance transaccional |
| R307 | [PgBouncer Features](https://www.pgbouncer.org/features.html), psycopg 3 [Pool](https://www.psycopg.org/psycopg3/docs/api/pool.html) | Pool por modo, restricciones y API; no ejecutados |
| R308 | PostgreSQL 17 [Transaction Isolation](https://www.postgresql.org/docs/17/transaction-iso.html), psycopg 3 [Transactions](https://www.psycopg.org/psycopg3/docs/basic/transactions.html) | Niveles, transacción, reintentos |
| R309 | PostgreSQL 17 [Explicit Locking](https://www.postgresql.org/docs/17/explicit-locking.html) | Locks, conflictos y deadlocks |
| R310 | PostgreSQL 17 [Write-Ahead Logging](https://www.postgresql.org/docs/17/wal-intro.html) | Persistencia y recuperación |
| R311 | PostgreSQL 17 [CREATE VIEW](https://www.postgresql.org/docs/17/sql-createview.html) | Vista invocadora, barrier y check option |
| R312 | SQLAlchemy 2.0 [Column Elements and Expressions](https://docs.sqlalchemy.org/en/20/core/sqlelement.html), [Transactions](https://docs.sqlalchemy.org/en/20/orm/session_transaction.html) | Bind, Session y unidad de trabajo (no ejecutado) |
| R313 | Odoo 18.0 [Security](https://www.odoo.com/documentation/18.0/developer/reference/backend/security.html), [Restrict access to data](https://www.odoo.com/documentation/18.0/developer/tutorials/restrict_data_access.html), [ORM API](https://www.odoo.com/documentation/18.0/developer/reference/backend/orm.html) | ACL, record rules, multi-company, sudo y SQL directo; resultados de documentación indexada (apertura directa de Security no disponible) |
| R314 | PostgreSQL 17 [pg_hba.conf](https://www.postgresql.org/docs/17/auth-pg-hba-conf.html) | Primera coincidencia, métodos |
| R315 | PostgreSQL 17 [libpq SSL Support](https://www.postgresql.org/docs/17/libpq-ssl.html) | Modos TLS, CA y nombre |
| R316 | PostgreSQL 17 [Password Authentication](https://www.postgresql.org/docs/17/auth-password.html) | SCRAM y secretos |
| R317 | PostgreSQL 17 [Client Connection Defaults](https://www.postgresql.org/docs/17/runtime-config-client.html) | Timeouts y parámetros |
| R318 | PostgreSQL 17 [CREATE FUNCTION](https://www.postgresql.org/docs/17/sql-createfunction.html) | Invoker, definer, búsqueda |
| R319 | PostgreSQL 17 [Error Reporting and Logging](https://www.postgresql.org/docs/17/runtime-config-logging.html), R264 | Logging, parámetros y redacción |
| R320 | PostgreSQL 17 [Cumulative Statistics](https://www.postgresql.org/docs/17/monitoring-stats.html) | Actividad, métricas y visibilidad |
| R321 | PostgreSQL 17 [pg_stat_statements](https://www.postgresql.org/docs/17/pgstatstatements.html) | Estadísticas de consultas, extensión |
| R322 | PostgreSQL 17 [pg_dump](https://www.postgresql.org/docs/17/app-pgdump.html) | Alcance del backup lógico, RLS y restore |
| R323 | PostgreSQL 17 [Continuous Archiving and PITR](https://www.postgresql.org/docs/17/continuous-archiving.html) | Copia física, WAL y recuperación |
| R324 | PostgreSQL 17 [JSON Types](https://www.postgresql.org/docs/17/datatype-json.html), [Partitioning](https://www.postgresql.org/docs/17/ddl-partitioning.html), [INSERT](https://www.postgresql.org/docs/17/sql-insert.html), [Full Text Search](https://www.postgresql.org/docs/17/textsearch.html) | Tipos, particiones, UPSERT y FTS |
| R325 | PostgreSQL 17 [psql](https://www.postgresql.org/docs/17/app-psql.html) | Cliente, meta-comandos y ON_ERROR_STOP |

Consulta de documentación primaria: 21-12-2026. PostgreSQL 17 se fija como versión de referencia de este módulo, no se declara la última versión. La documentación psycopg 3 consultada reportaba 3.4 dev; se usan APIs clásicas de 3.x, no funciones nuevas de desarrollo. Los motores, bibliotecas y herramientas externas no se ejecutaron; Python 3.12.16 y SQLite 3.55.0 sí se verificaron. Complementos de módulos 10 (criptografía), 16 (evidencia) y 17 (arquitectura). No se distribuyen textos ajenos.

## Módulo 19 — Seguridad web y portal documental

| ID | Fuente | Tema |
|---|---|---|
| R326 | [MDN Same-origin policy](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Same-origin_policy) | Origen, sitio y SOP |
| R327 | [MDN CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS) | Enforcement CORS del navegador |
| R328 | [MDN Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie) | Atributos de cookie |
| R329 | [OWASP XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) | Codificación contextual y sinks |
| R330 | [OWASP DOM XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html) | Fuentes, contextos y DOM |
| R331 | [Python 3.12 html](https://docs.python.org/3.12/library/html.html), [Python 3.12 html.parser](https://docs.python.org/3.12/library/html.parser.html) | Escape y parser de aula |
| R332 | [MDN textContent](https://developer.mozilla.org/en-US/docs/Web/API/Node/textContent), [MDN innerHTML](https://developer.mozilla.org/en-US/docs/Web/API/Element/innerHTML), [Node URL](https://nodejs.org/docs/latest-v24.x/api/url.html) | API texto, interpretación de HTML y URL |
| R333 | [OWASP Unvalidated Redirects](https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html) | Navegación de destino autorizado |
| R334 | [OWASP XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html), [React common components](https://react.dev/reference/react-dom/components/common) | Sanitización y APIs de render |
| R335 | [OWASP Content Security Policy](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html) | Directivas y defensa adicional |
| R336 | [MDN CSP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy), [Next.js CSP](https://nextjs.org/docs/app/guides/content-security-policy) | Política efectiva y renderizado |
| R337 | [MDN Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie) | Secure, HttpOnly, SameSite, Domain, Path |
| R338 | [OWASP CSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html), [MDN Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie) | Credenciales ambientales e intención |
| R339 | [OWASP CSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) | Token asociado al contexto y verificaciones |
| R340 | [Python 3.12 secrets](https://docs.python.org/3.12/library/secrets.html), [Python 3.12 hmac](https://docs.python.org/3.12/library/hmac.html) | Aleatoriedad y comparación autenticada |
| R341 | [MDN Sec-Fetch-Site](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Site), [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110) | Metadata y métodos HTTP |
| R342 | [MDN CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS) | Preflight y credenciales |
| R343 | [FastAPI CORS](https://fastapi.tiangolo.com/tutorial/cors/), [Starlette middleware](https://www.starlette.io/middleware/) | Middleware ASGI y política CORS |
| R344 | [OWASP SSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) | Autoridad de egreso y red |
| R345 | [Python 3.12 ipaddress](https://docs.python.org/3.12/library/ipaddress.html), [Python 3.12 urllib.parse](https://docs.python.org/3.12/library/urllib.parse.html) | Direcciones y análisis URL |
| R346 | [RFC 5737](https://www.rfc-editor.org/rfc/rfc5737), [RFC 3849](https://www.rfc-editor.org/rfc/rfc3849) | Rangos reservados de documentación |
| R347 | [HTTPX Transports](https://www.python-httpx.org/advanced/transports/), [HTTPX Environment Variables](https://www.python-httpx.org/environment_variables/), [HTTPX Quickstart](https://www.python-httpx.org/quickstart/) | Transporte, proxies, ambiente y redirects |
| R348 | [OWASP SSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html), [HTTPX Timeouts](https://www.python-httpx.org/advanced/timeouts/) | Presupuestos de conexión y respuesta |
| R349 | [OWASP File Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) | Tipo, almacenamiento y validación |
| R350 | [FastAPI Request Files](https://fastapi.tiangolo.com/tutorial/request-files/), [Starlette requests](https://www.starlette.io/requests/) | Multipart, UploadFile y streaming |
| R351 | [OWASP API 2023 API4 resource consumption](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/) | Límites de recursos y cuotas |
| R352 | [Python 3.12 tempfile](https://docs.python.org/3.12/library/tempfile.html), [Python 3.12 os](https://docs.python.org/3.12/library/os.html) | Temporales y operaciones de sistema de archivos |
| R353 | [OWASP File Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) | Nombre generado, almacenamiento privado |
| R354 | [Python 3.12 zipfile](https://docs.python.org/3.12/library/zipfile.html) | Metadatos ZIP, límites y riesgos de extracción |
| R355 | [OWASP File Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) | AV, CDR y cuarentena |
| R356 | [Python 3.12 hashlib](https://docs.python.org/3.12/library/hashlib.html), referencias R267 del módulo 17 | Identidad de bytes y evidencia |
| R357 | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | Denegar por defecto, verificar permiso |
| R358 | [OWASP API 2023 API1 BOLA](https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/), [OWASP API 2023 API3 BOPLA](https://owasp.org/API-Security/editions/2023/en/0xa3-broken-object-property-level-authorization/) | Autorización por objeto y propiedad |
| R359 | [OWASP IDOR Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html) | Contexto de acceso al recurso |
| R360 | [OWASP Mass Assignment](https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html) | Allowlist y DTO |
| R361 | [OWASP API 2023 API5 BFLA](https://owasp.org/API-Security/editions/2023/en/0xa5-broken-function-level-authorization/) | Autorización por función |
| R362 | [MDN Content-Disposition](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Disposition), [OWASP HTTP Headers](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html) | Descarga y cabeceras |
| R363 | [MDN Cache-Control](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cache-Control) | Caché y no-store |
| R364 | [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111) | Semántica HTTP cache |
| R365 | [Python 3.12 secrets](https://docs.python.org/3.12/library/secrets.html), [Python 3.12 hmac](https://docs.python.org/3.12/library/hmac.html) | Tokens, MAC y comparación |
| R366 | [RFC 2104](https://www.rfc-editor.org/rfc/rfc2104) | HMAC; no implica anti-replay |
| R367 | [MDN postMessage](https://developer.mozilla.org/en-US/docs/Web/API/Window/postMessage) | Origen, fuente y mensajería |
| R368 | [MDN iframe](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/iframe) | Sandbox, origen y marcos |
| R369 | [OWASP Clickjacking Defense](https://cheatsheetseries.owasp.org/cheatsheets/Clickjacking_Defense_Cheat_Sheet.html), [OWASP HTTP Headers](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html) | Frame-ancestors y políticas |
| R370 | [OWASP API 2023 API4 resource consumption](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/) | Cuotas, concurrencia y consumo |
| R371 | [FastAPI Request Files](https://fastapi.tiangolo.com/tutorial/request-files/), [OWASP API 2023 API4 resource consumption](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/) | Cargas acotadas y presupuesto |
| R372 | [OWASP LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) | Datos no confiables y autoridad de herramientas |
| R373 | [OWASP Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) | Eventos, datos sensibles y correlación |
| R374 | [OWASP HTTP Headers](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html), [OWASP Content Security Policy](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html) | Política de respuesta y evidencia |
| R375 | [OWASP XML External Entity Prevention](https://cheatsheetseries.owasp.org/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.html), [Python 3.12 xml](https://docs.python.org/3.12/library/xml.html) | Riesgos parser XML y opciones de seguridad |
| R376 | [Next.js Data Security](https://nextjs.org/docs/app/guides/data-security), [Next.js CSP](https://nextjs.org/docs/app/guides/content-security-policy), [FastAPI](https://fastapi.tiangolo.com/) | Arquitectura de frontend/backend y adopción |

Consulta de documentación primaria: 21-12-2026. Python 3.12 y Node 24 como referencias de aula; los sitios de frameworks y MDN documentan versiones o plataformas cambiantes. No afirmar que los snippets sirven para cualquier versión. OWASP API Security 2023 como taxonomía de referencia. Ejemplos originales y modelos con límites; no se reproduce material de terceros.

## Módulo 20 — APIs, identidad, autorización, sesiones e IA

| ID | Fuente | Alcance |
|---|---|---|
| R377 | NIST [SP 800-63-4 Digital Identity Guidelines](https://pages.nist.gov/800-63-4/) | Terminología y marco de identidad |
| R378 | NIST [SP 800-63C-4 Federation and Assertions](https://pages.nist.gov/800-63-4/sp800-63c.html) | Federación y ciclo de identidad |
| R379 | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | Identidad, decisión, relación |
| R380 | [OWASP ASVS](https://asvs.owasp.org/) | Criterios de verificación, no certificación |
| R381 | [OWASP API Security Top 10 2023](https://owasp.org/www-project-api-security/) | Taxonomía API |
| R382 | [RFC 9110](https://www.rfc-editor.org/info/rfc9110/) | HTTP semántica, métodos y códigos |
| R383 | [OWASP REST Security](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) | Validación de API y datos |
| R384 | [FastAPI Security](https://fastapi.tiangolo.com/tutorial/security/) | Contratos de seguridad de framework |
| R385 | NIST [SP 800-63B-4 Authentication and Authenticator Management](https://pages.nist.gov/800-63-4/sp800-63b.html) | Autenticación, factores, passwords, reauth |
| R386 | [OWASP Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) | KDF, salt, pepper y costo |
| R387 | [Python 3.12 hashlib](https://docs.python.org/3.12/library/hashlib.html) | scrypt, digest |
| R388 | [OWASP Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) | Login y respuestas |
| R389 | [OWASP Denial of Service](https://cheatsheetseries.owasp.org/cheatsheets/Denial_of_Service_Cheat_Sheet.html) | Presupuesto y disponibilidad |
| R390 | [OWASP Multifactor Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html) | Factores, alta y recambio |
| R391 | [RFC 6238](https://www.rfc-editor.org/info/rfc6238/) | TOTP y vector público |
| R392 | [OWASP Forgot Password](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html) | Recuperación y token de un uso |
| R393 | [W3C Web Authentication Level 3](https://www.w3.org/TR/webauthn-3/) | Ceremonias, RP, crypto y validación; revisar estado del documento |
| R394 | [OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) | Sesión, cookies y revocación |
| R395 | [RFC 9470](https://www.rfc-editor.org/info/rfc9470/) | Step-up Authentication Challenge |
| R396 | [OIDC Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html) | auth_time, acr/amr y max_age |
| R397 | [OIDC Core 1.0 incorporating errata set 2](https://openid.net/specs/openid-connect-core-1_0.html) | Identidad federada, ID token |
| R398 | [OIDC Discovery 1.0 incorporating errata set 2](https://openid.net/specs/openid-connect-discovery-1_0.html) | Issuer y metadata de confianza |
| R399 | [RFC 9700](https://www.rfc-editor.org/info/rfc9700/) | BCP OAuth 2.0 Security, enero 2025 |
| R400 | [RFC 6749](https://www.rfc-editor.org/info/rfc6749/) | Framework OAuth 2.0, leer con BCP 9700 |
| R401 | [RFC 6750](https://www.rfc-editor.org/info/rfc6750/) | Bearer token usage |
| R402 | [RFC 7636](https://www.rfc-editor.org/info/rfc7636/) | PKCE S256 y apéndice B |
| R403 | [RFC 9207](https://www.rfc-editor.org/info/rfc9207/), [RFC 9126](https://www.rfc-editor.org/info/rfc9126/) | Identificación de AS en respuesta, PAR |
| R404 | [OIDC Core, ID Token Validation](https://openid.net/specs/openid-connect-core-1_0.html#IDTokenValidation) | Perfil de ID token |
| R405 | [RFC 7517](https://www.rfc-editor.org/info/rfc7517/) | JWK y JWKS |
| R406 | [RFC 8725](https://www.rfc-editor.org/info/rfc8725/) | JWT Best Current Practices |
| R407 | [RFC 7519](https://www.rfc-editor.org/info/rfc7519/) | JWT y claims |
| R408 | [RFC 7515](https://www.rfc-editor.org/info/rfc7515/), [RFC 7516](https://www.rfc-editor.org/info/rfc7516/) | JWS y JWE, distinguir firmas/cifrado |
| R409 | [RFC 9068](https://www.rfc-editor.org/info/rfc9068/) | Perfil JWT de access tokens |
| R410 | [PyJWT API](https://pyjwt.readthedocs.io/en/stable/api.html) | Validación JWT, versión de aula 2.13.0; docs stable pueden diferir |
| R411 | [RFC 7662](https://www.rfc-editor.org/info/rfc7662/) | OAuth introspection |
| R412 | [RFC 7009](https://www.rfc-editor.org/info/rfc7009/) | OAuth token revocation |
| R413 | [OWASP Cross-Site Request Forgery Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) | Cookies ambientales y CSRF |
| R414 | [RFC 9449](https://www.rfc-editor.org/info/rfc9449/) | DPoP, sender-constraining |
| R415 | [RFC 8705](https://www.rfc-editor.org/info/rfc8705/) | mTLS client auth y tokens vinculados |
| R416 | [OWASP REST Security](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html), [RFC 6749](https://www.rfc-editor.org/info/rfc6749/) | API keys y client credentials |
| R417 | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | RBAC, ABAC, acceso de recurso |
| R418 | [PostgreSQL 17 Row Security](https://www.postgresql.org/docs/17/ddl-rowsecurity.html) | RLS y roles |
| R419 | [Next.js Authentication](https://nextjs.org/docs/app/guides/authentication) | BFF/servidor, auth y sesiones |
| R420 | [RFC 8693](https://www.rfc-editor.org/info/rfc8693/) | OAuth Token Exchange |
| R421 | [Python 3.12 hmac](https://docs.python.org/3.12/library/hmac.html) | HMAC y compare_digest |
| R422 | [Python 3.12 sqlite3](https://docs.python.org/3.12/library/sqlite3.html) | Transacciones y motor local; no PostgreSQL |
| R423 | [RFC 7643](https://www.rfc-editor.org/info/rfc7643/), [RFC 7644](https://www.rfc-editor.org/info/rfc7644/) | SCIM core schema/protocol |
| R424 | [OWASP GenAI LLM Top 10](https://genai.owasp.org/llm-top-10/) | Riesgos IA, capacidades y costo |
| R425 | [OWASP RAG Security](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) | Ingestión, retrieval y permisos |
| R426 | [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) | Gobernanza y evaluación IA |
| R427 | [OWASP LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) | Separar instrucciones y datos |
| R428 | [OWASP AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) | Herramientas, memoria, aprobación y límites |
| R429 | [MCP Authorization, edición 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization) | Perfil de autorización HTTP; versión de referencia, no afirmar última |
| R430 | [MCP Specification 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25) | Arquitectura y fronteras de protocolo |
| R431 | [OWASP Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) | Auditoría y redacción |
| R432 | [FastAPI Security](https://fastapi.tiangolo.com/tutorial/security/) | Aplicación ASGI y dependencias; no IdP |
| R433 | [HTTPX ASGITransport](https://www.python-httpx.org/advanced/transports/) | Transporte in-process |
| R434 | [NIST SSDF SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final) | Desarrollo seguro y verificación |
| R435 | [RFC 8628](https://www.rfc-editor.org/info/rfc8628/) | Device Authorization Grant |

Consulta: 21-12-2026. OAuth 2.0 se estudia junto al BCP RFC 9700; las referencias de WebAuthn, frameworks y MCP pueden evolucionar. OIDC Core/Discovery con errata set 2; MCP 2025-11-25 como edición de referencia. PyJWT en aula 2.13.0, la documentación stable consultada anunciaba versión posterior; no se emplean APIs nuevas sin prueba. Se consultaron referencias primarias; se explican mecanismos y ejemplos originales, no se reproducen documentos ni se acredita cumplimiento.

Fuentes de consulta para módulos posteriores (no sustituyen la investigación específica): [OWASP](https://owasp.org/), [MITRE ATT&CK](https://attack.mitre.org/), [IETF RFC Editor](https://www.rfc-editor.org/), [NIST CSRC](https://csrc.nist.gov/), [SEED Labs](https://seedsecuritylabs.org/) y documentación oficial de cada herramienta.

Los tutoriales de comunidades y repositorios en español son referencias secundarias: verificar exactitud, vigencia, licencias y resultados independientemente. No inferir permiso de reutilización de la visibilidad de un repositorio.

## Módulo 21 — Hardening Linux y administración segura

| ID | Referencia primaria | Alcance |
|---|---|---|
| R436 | [NIST CSF 2.0](https://www.nist.gov/cyberframework) | Gobierno y gestión de riesgo |
| R437 | [CIS Ubuntu Linux Benchmarks](https://www.cisecurity.org/benchmark/ubuntu_linux) | Baseline según edición/rol; no reproducción ni evaluación CIS |
| R438 | [NIST SSDF SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final) | Cambios y evidencia |
| R439 | [proc_pid_status(5)](https://man7.org/linux/man-pages/man5/proc_pid_status.5.html) | Proceso, UID, capacidades y estado |
| R440 | [credentials(7)](https://man7.org/linux/man-pages/man7/credentials.7.html) | Identidades del proceso |
| R441 | [capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html) | Conjuntos y capacidades Linux |
| R442 | [ss(8)](https://man7.org/linux/man-pages/man8/ss.8.html) | Sockets de laboratorio |
| R443 | [findmnt(8)](https://man7.org/linux/man-pages/man8/findmnt.8.html) | Topología de montajes |
| R444 | [login.defs(5)](https://man7.org/linux/man-pages/man5/login.defs.5.html) | Valores de cuentas |
| R445 | [pam.conf(5)](https://man7.org/linux/man-pages/man5/pam.conf.5.html) | Servicios y controles |
| R446 | [stat(1)](https://man7.org/linux/man-pages/man1/stat.1.html) | Metadatos del objeto |
| R447 | [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html) | Resolución de rutas |
| R448 | [acl(5)](https://man7.org/linux/man-pages/man5/acl.5.html) | ACL POSIX |
| R449 | [umask(2)](https://man7.org/linux/man-pages/man2/umask.2.html) | Máscara de creación |
| R450 | [openat(2)](https://man7.org/linux/man-pages/man2/openat.2.html) | Descriptores y apertura |
| R451 | [openat2(2)](https://man7.org/linux/man-pages/man2/openat2.2.html) | Restricciones de resolución |
| R452 | [rename(2)](https://man7.org/linux/man-pages/man2/rename.2.html) | Sustitución |
| R453 | [fsync(2)](https://man7.org/linux/man-pages/man2/fsync.2.html) | Persistencia y directorios |
| R454 | [flock(2)](https://man7.org/linux/man-pages/man2/flock.2.html) | Bloqueos advisory |
| R455 | [GNU Bash Reference](https://www.gnu.org/software/bash/manual/html_node/) | Expansión y ejecución |
| R456 | [proc_pid_status(5)](https://man7.org/linux/man-pages/man5/proc_pid_status.5.html) | CapEff y CapBnd |
| R457 | [Kernel — No New Privileges](https://docs.kernel.org/userspace-api/no_new_privs.html) | NNP |
| R458 | [Kernel — seccomp filter](https://docs.kernel.org/userspace-api/seccomp_filter.html) | Filtrado de syscalls |
| R459 | [systemd.exec](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html) | Entorno y sandbox |
| R460 | [namespaces(7)](https://man7.org/linux/man-pages/man7/namespaces.7.html) | Aislamiento |
| R461 | [Kernel — Control Group v2](https://docs.kernel.org/admin-guide/cgroup-v2.html) | Recursos y jerarquía |
| R462 | [systemd.resource-control](https://www.freedesktop.org/software/systemd/man/latest/systemd.resource-control.html) | Presupuestos |
| R463 | [getrlimit(2)](https://man7.org/linux/man-pages/man2/getrlimit.2.html) | Soft y hard limits |
| R464 | [fstab(5)](https://man7.org/linux/man-pages/man5/fstab.5.html) | Configuración de montajes |
| R465 | [findmnt(8)](https://man7.org/linux/man-pages/man8/findmnt.8.html) | Estado efectivo |
| R466 | [systemd.mount](https://www.freedesktop.org/software/systemd/man/latest/systemd.mount.html) | Montajes y dependencias |
| R467 | [Kernel — sysctl fs](https://docs.kernel.org/admin-guide/sysctl/fs.html) | Políticas filesystem |
| R468 | [Kernel — sysctl kernel](https://docs.kernel.org/admin-guide/sysctl/kernel.html) | Parámetros kernel |
| R469 | [Kernel — sysctl net](https://docs.kernel.org/admin-guide/sysctl/net.html) | Red por familia e interfaz |
| R470 | [pam.conf(5)](https://man7.org/linux/man-pages/man5/pam.conf.5.html) | Pila PAM |
| R471 | [sshd_config](https://man.openbsd.org/sshd_config) | Autenticación y Match |
| R472 | [sshd_config](https://man.openbsd.org/sshd_config) | Política efectiva SSH |
| R473 | [ssh-keygen](https://man.openbsd.org/ssh-keygen) | Gestión de claves |
| R474 | [RFC 4251](https://www.rfc-editor.org/info/rfc4251) | Arquitectura SSH |
| R475 | [Ubuntu — OpenSSH server](https://documentation.ubuntu.com/server/how-to/security/openssh-server/) | Configuración y precauciones |
| R476 | [ssh_config](https://man.openbsd.org/ssh_config) | Cliente y precedencia |
| R477 | [sshd](https://man.openbsd.org/sshd) | Validación y ejecución servidor |
| R478 | [systemd.socket](https://www.freedesktop.org/software/systemd/man/latest/systemd.socket.html) | Socket activation |
| R479 | [sudoers(5), Debian trixie](https://manpages.debian.org/trixie/sudo/sudoers.5.en.html) | Política y argumentos |
| R480 | [visudo(8), Debian trixie](https://manpages.debian.org/trixie/sudo/visudo.8.en.html) | Validación |
| R481 | [systemd.unit](https://www.freedesktop.org/software/systemd/man/latest/systemd.unit.html) | Units y dependencias |
| R482 | [systemd.service](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) | Ciclo de vida |
| R483 | [systemd-analyze](https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html) | Verificación estática |
| R484 | [systemd.exec](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html) | Directivas de ejecución |
| R485 | [systemd.service](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html) | Reinicio |
| R486 | [systemd.resource-control](https://www.freedesktop.org/software/systemd/man/latest/systemd.resource-control.html) | Cgroups |
| R487 | [systemd.timer](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html) | Timers |
| R488 | [Ubuntu — Firewalls](https://documentation.ubuntu.com/server/how-to/security/firewalls/) | UFW y reglas |
| R489 | [Netfilter nftables](https://www.nftables.org/) | Framework de filtrado |
| R490 | [ss(8)](https://man7.org/linux/man-pages/man8/ss.8.html) | Listeners |
| R491 | [Ubuntu — AppArmor](https://documentation.ubuntu.com/server/how-to/security/apparmor/) | Perfiles y estado |
| R492 | [Kernel — LSM](https://docs.kernel.org/security/lsm.html) | Controles MAC |
| R493 | [dpkg(1), Debian trixie](https://manpages.debian.org/trixie/dpkg/dpkg.1.en.html) | Versiones |
| R494 | [apt-secure(8), Debian trixie](https://manpages.debian.org/trixie/apt/apt-secure.8.en.html) | Confianza de repositorios |
| R495 | [Ubuntu Security Notices](https://ubuntu.com/security/notices) | Avisos; consultar también Debian Security en distribución Debian |
| R496 | [Ubuntu — Automatic updates](https://documentation.ubuntu.com/server/how-to/software/automatic-updates/) | Actualización y reboots |
| R497 | [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final) | Verificación de cambios |
| R498 | [journald.conf](https://www.freedesktop.org/software/systemd/man/latest/journald.conf.html) | Persistencia y cuotas |
| R499 | [journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html) | Consultas |
| R500 | [auditctl(8)](https://man7.org/linux/man-pages/man8/auditctl.8.html) | Reglas y estado de auditoría |
| R501 | [ausearch(8)](https://man7.org/linux/man-pages/man8/ausearch.8.html) | Agrupar eventos |
| R502 | [systemd-journald.service](https://www.freedesktop.org/software/systemd/man/latest/systemd-journald.service.html) | Transporte y campos |
| R503 | [clock_gettime(2)](https://man7.org/linux/man-pages/man2/clock_gettime.2.html) | Relojes |
| R504 | [logrotate(8), Debian trixie](https://manpages.debian.org/trixie/logrotate/logrotate.8.en.html) | Rotación |
| R505 | [Python hashlib](https://docs.python.org/3/library/hashlib.html) | Digest |
| R506 | [Python tarfile](https://docs.python.org/3/library/tarfile.html) | Archivo tar |
| R507 | [NIST SP 800-61r3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) | Respuesta a incidentes |
| R508 | [NIST SP 800-34r1](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final) | Continuidad y recuperación |
| R509 | [OpenSSH client](https://man.openbsd.org/ssh_config) | Cliente |
| R510 | [Tailscale grants](https://tailscale.com/docs/features/access-control/grants) | Política de red autorizada |
| R511 | [systemd.exec](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html) | Credenciales por unidad |
| R512 | [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final) | Secretos y cambios |
| R513 | [systemd-analyze](https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html) | Validación estática |
| R514 | [Ubuntu Server documentation](https://documentation.ubuntu.com/server/) | Variaciones de edición |
| R515 | [GNU Coreutils — df](https://www.gnu.org/software/coreutils/manual/html_node/df-invocation.html) | Capacidad e inodos |

Consulta de documentación: 21-12-2026. Referencias de estudio y de contraste; las versiones de manuales online pueden diferir de la instalada. Verificar siempre man local, edición y soporte antes de aplicar cambios. Modelos de aula no reemplazan manuales ni certificaciones. [Debian Security](https://www.debian.org/security/) complementa avisos de Ubuntu.

## Módulo 22 — Seguridad de contenedores y supply chain

| ID | Referencia primaria | Alcance |
|---|---|---|
| R516 | [NIST SP 800-190](https://csrc.nist.gov/pubs/sp/800/190/final) | Application Container Security Guide (2017) |
| R517 | [Docker Engine security](https://docs.docker.com/engine/security/) | Superficie del daemon y aislamiento |
| R518 | [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final) | Desarrollo seguro |
| R519 | [Docker architecture](https://docs.docker.com/get-started/docker-overview/) | Cliente, daemon y objetos |
| R520 | [OCI runtime-spec](https://github.com/opencontainers/runtime-spec) | Config y runtime Linux |
| R521 | [Linux KVM](https://docs.kernel.org/virt/kvm/index.html) | Virtualización |
| R522 | [Firecracker](https://github.com/firecracker-microvm/firecracker) | MicroVM y frontera |
| R523 | [OCI Image Specification](https://github.com/opencontainers/image-spec) | Layout config manifest capas e índice |
| R524 | [OCI descriptors](https://github.com/opencontainers/image-spec/blob/main/descriptor.md) | Media type, digest y tamaño |
| R525 | [OCI Distribution Specification](https://github.com/opencontainers/distribution-spec) | Registry, digest y referrers |
| R526 | [OCI image index](https://github.com/opencontainers/image-spec/blob/main/image-index.md) | Plataformas |
| R527 | [Docker storage drivers](https://docs.docker.com/engine/storage/drivers/) | Capas y snapshotters |
| R528 | [Kernel OverlayFS](https://docs.kernel.org/filesystems/overlayfs.html) | Union, copy-up y whiteouts |
| R529 | [Docker multi-platform builds](https://docs.docker.com/build/building/multi-platform/) | Arquitectura y emulación |
| R530 | [Linux namespaces(7)](https://man7.org/linux/man-pages/man7/namespaces.7.html) | Namespaces |
| R531 | [Linux user_namespaces(7)](https://man7.org/linux/man-pages/man7/user_namespaces.7.html) | Mapeos y autoridad |
| R532 | [Dockerfile reference](https://docs.docker.com/reference/dockerfile/) | ENTRYPOINT y HEALTHCHECK |
| R533 | [Docker run reference](https://docs.docker.com/engine/containers/run/) | Ciclo de vida y proceso |
| R534 | [Docker userns-remap](https://docs.docker.com/engine/security/userns-remap/) | Mapeos de usuario |
| R535 | [Docker rootless mode](https://docs.docker.com/engine/security/rootless/) | Daemon no root |
| R536 | [Linux cgroup v2](https://docs.kernel.org/admin-guide/cgroup-v2.html) | Controladores y límites |
| R537 | [Docker resource constraints](https://docs.docker.com/engine/containers/resource_constraints/) | CPU, memoria y flags |
| R538 | [Docker rootless troubleshooting](https://docs.docker.com/engine/security/rootless/troubleshoot/) | Compatibilidad cgroup/red/storage |
| R539 | [Linux capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html) | Conjuntos y semántica |
| R540 | [Linux No New Privileges](https://docs.kernel.org/userspace-api/no_new_privs.html) | NNP |
| R541 | [Docker seccomp security profiles](https://docs.docker.com/engine/security/seccomp/) | Perfiles |
| R542 | [Docker AppArmor](https://docs.docker.com/engine/security/apparmor/) | MAC |
| R543 | [Kernel LSM](https://docs.kernel.org/security/lsm.html) | Seguridad de kernel |
| R544 | [Docker protect daemon socket](https://docs.docker.com/engine/security/protect-access/) | Acceso administrativo |
| R545 | [Docker bridge network driver](https://docs.docker.com/engine/network/drivers/bridge/) | Bridge de usuario y DNS |
| R546 | [Compose services](https://docs.docker.com/reference/compose-file/services/) | Modelo declarativo |
| R547 | [Compose networks](https://docs.docker.com/reference/compose-file/networks/) | Pertenencias e internal |
| R548 | [Docker port publishing](https://docs.docker.com/engine/network/port-publishing/) | Bind v4/v6 y particularidades |
| R549 | [Docker packet filtering and firewalls](https://docs.docker.com/engine/network/packet-filtering-firewalls/) | UFW, NAT y filtrado |
| R550 | [Docker nftables](https://docs.docker.com/engine/network/firewall-nftables/) | Backend y versión |
| R551 | [Docker volumes](https://docs.docker.com/engine/storage/volumes/) | Persistencia |
| R552 | [Docker bind mounts](https://docs.docker.com/engine/storage/bind-mounts/) | Mount del host |
| R553 | [Docker Build contexts](https://docs.docker.com/build/concepts/context/) | Contexto y dockerignore |
| R554 | [Docker building best practices](https://docs.docker.com/build/building/best-practices/) | Buenas prácticas de imagen |
| R555 | [Docker cache optimization](https://docs.docker.com/build/cache/optimize/) | Inputs y caché |
| R556 | [Dockerfile reference](https://docs.docker.com/reference/dockerfile/) | FROM, USER, COPY |
| R557 | [Docker image base](https://docs.docker.com/build/building/base-images/) | scratch y bases |
| R558 | [Docker multi-stage builds](https://docs.docker.com/build/building/multi-stage/) | Stages y artefactos |
| R559 | [Docker BuildKit](https://docs.docker.com/build/buildkit/) | Builder y DAG |
| R560 | [Docker build secrets](https://docs.docker.com/build/building/secrets/) | Credenciales temporales |
| R561 | [Docker cache invalidation](https://docs.docker.com/build/cache/invalidation/) | Actualización e invalidación |
| R562 | [Compose secrets](https://docs.docker.com/compose/how-tos/use-secrets/) | Entrega por servicio |
| R563 | [Compose secrets top-level](https://docs.docker.com/reference/compose-file/secrets/) | Origen y restricciones |
| R564 | [Compose specification](https://docs.docker.com/reference/compose-file/) | Versión del modelo |
| R565 | [Compose interpolation](https://docs.docker.com/reference/compose-file/interpolation/) | Fuentes y composición |
| R566 | [Compose merge](https://docs.docker.com/reference/compose-file/merge/) | Composición de YAML |
| R567 | [Compose startup order](https://docs.docker.com/compose/how-tos/startup-order/) | Depends_on y salud |
| R568 | [Docker logging configuration](https://docs.docker.com/engine/logging/configure/) | Drivers y rotación |
| R569 | [Docker stats](https://docs.docker.com/reference/cli/docker/container/stats/) | Métricas |
| R570 | [NIST SP 800-34r1](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final) | Recuperación y continuidad |
| R571 | [PostgreSQL backup and restore](https://www.postgresql.org/docs/current/backup.html) | Respaldo consistente; consultar edición instalada |
| R572 | [OCI Distribution Specification v1.1](https://github.com/opencontainers/distribution-spec/blob/main/spec.md) | Referrers y transferencia |
| R573 | [SPDX specifications](https://spdx.dev/use/specifications/) | Formatos de SBOM |
| R574 | [CycloneDX SBOM](https://www.cyclonedx.org/capabilities/sbom/) | Inventario |
| R575 | [Package URL spec](https://github.com/package-url/purl-spec) | Identidad de componentes |
| R576 | [Syft](https://github.com/anchore/syft) | Catalogación |
| R577 | [Trivy](https://trivy.dev/latest/docs/target/container_image/) | Scanner y cobertura |
| R578 | [Grype](https://github.com/anchore/grype) | Correlación de vulnerabilidades |
| R579 | [OpenVEX](https://github.com/openvex/spec) | Estados de afectación |
| R580 | [CycloneDX VEX](https://cyclonedx.org/capabilities/vex/) | VEX |
| R581 | [Sigstore security model](https://docs.sigstore.dev/about/security/) | Identidad OIDC y confianza |
| R582 | [Cosign verification](https://docs.sigstore.dev/cosign/verifying/verify/) | Verificación de firma |
| R583 | [Sigstore signing overview](https://docs.sigstore.dev/cosign/signing/overview/) | Firmas y transparencia |
| R584 | [SLSA v1.1 provenance](https://slsa.dev/spec/v1.1/provenance) | Procedencia fijada como referencia |
| R585 | [SLSA v1.1 levels](https://slsa.dev/spec/v1.1/levels) | Tracks/levels de build |
| R586 | [in-toto attestation](https://github.com/in-toto/attestation) | Subject y predicate |
| R587 | [Git objects](https://git-scm.com/book/en/v2/Git-Internals-Git-Objects) | Commits, trees y blobs |
| R588 | [GitHub protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) | Revisión y protección |
| R589 | [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use) | Pin de acciones y trust boundaries |
| R590 | [GITHUB_TOKEN](https://docs.github.com/en/actions/concepts/security/github_token) | Permisos y vida |
| R591 | [GitHub Actions OIDC](https://docs.github.com/en/actions/concepts/security/openid-connect) | Federación |
| R592 | [GitHub Actions deployment environments](https://docs.github.com/en/actions/concepts/workflows-and-actions/deployment-environments) | Aprobación y separación |
| R593 | [Docker build attestations](https://docs.docker.com/build/metadata/attestations/) | Provenance y SBOM |
| R594 | [Compose deploy specification](https://docs.docker.com/reference/compose-file/deploy/) | Soporte según plataforma |
| R595 | [Kubernetes Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/) | Admission y perfiles |
| R596 | [Kubernetes Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/) | Políticas y plugin |
| R597 | [Linux statvfs(3)](https://man7.org/linux/man-pages/man3/statvfs.3.html) | Observación de flags de filesystem |

Consulta: 21-12-2026. Documentación de estudio (varía con edición). OCI Image Layout 1.0.0 como formato del fixture, Distribution 1.1 para referrers y SLSA 1.1 como edición didáctica; no se acredita conformidad de herramientas ni niveles. Documentación online de Docker y GitHub evoluciona: confirmar versión, flags y alcance en cada VM. No se ejecutó Engine, Compose, BuildKit, scanner ni Sigstore.

## Módulo 23 — Cloud/VPS, IAM y responsabilidad compartida

| ID | Fuente primaria | Alcance |
|---|---|---|
| R598 | [NIST SP 800-145](https://csrc.nist.gov/pubs/sp/800/145/final) | Modelos de cloud |
| R599 | [NIST SP 800-144](https://csrc.nist.gov/pubs/sp/800/144/final) | Seguridad y privacidad en nube pública |
| R600 | [AWS Shared Responsibility Model](https://aws.amazon.com/compliance/shared-responsibility-model/) | Responsabilidad compartida |
| R601 | [CISA Cloud Security Technical Reference Architecture v2](https://www.cisa.gov/sites/default/files/2023-05/Cloud%20Security%20Technical%20Reference%20Architecture%20v2.pdf) | Arquitectura y postura |
| R602 | [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final) | Zero Trust |
| R603 | [Azure shared responsibility](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility) | Modelos y deberes |
| R604 | [AWS Organizations concepts](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html) | Cuentas y OUs |
| R605 | [Azure management groups](https://learn.microsoft.com/en-us/azure/governance/management-groups/overview) | Jerarquía |
| R606 | [Google Cloud resource hierarchy](https://cloud.google.com/resource-manager/docs/cloud-platform-resource-hierarchy) | Organización y proyectos |
| R607 | [AWS IAM policy evaluation](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html) | Evaluación, deny y excepciones |
| R608 | [AWS IAM permissions boundaries](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) | Límites |
| R609 | [Azure RBAC overview](https://learn.microsoft.com/en-us/azure/role-based-access-control/overview) | Roles y scopes |
| R610 | [Google Cloud IAM overview](https://cloud.google.com/iam/docs/overview) | Principals, allow/deny |
| R611 | [AWS IAM temporary credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp.html) | STS y sesiones |
| R612 | [Azure managed identities](https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview) | Identidades workload |
| R613 | [GitHub Actions OIDC](https://docs.github.com/en/actions/concepts/security/openid-connect) | Federación CI |
| R614 | [Google Cloud Workload Identity Federation](https://cloud.google.com/iam/docs/workload-identity-federation) | Identidad sin claves estáticas |
| R615 | [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html) | Claims, issuer y audiencia |
| R616 | [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html) | Autenticación y ciclo de vida |
| R617 | [Microsoft Entra PIM](https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-configure) | Privilegios temporales |
| R618 | [Microsoft emergency access accounts](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access) | Acceso de emergencia |
| R619 | [AWS VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html) | Red virtual |
| R620 | [Azure Virtual Network](https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview) | VNet |
| R621 | [Google Cloud VPC](https://cloud.google.com/vpc/docs/vpc) | Redes y subredes |
| R622 | [AWS VPC route tables](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Route_Tables.html) | Rutas |
| R623 | [AWS NAT gateways](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html) | Egreso y NAT |
| R624 | [AWS infrastructure security in VPC](https://docs.aws.amazon.com/vpc/latest/userguide/infrastructure-security.html) | SG y NACL |
| R625 | [Azure network security groups](https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview) | NSG |
| R626 | [OCI network security groups](https://docs.oracle.com/en-us/iaas/Content/Network/Concepts/networksecuritygroups.htm) | VCN, NSG y security lists |
| R627 | [Google Cloud firewall rules](https://cloud.google.com/firewall/docs/firewalls) | Filtrado |
| R628 | [AWS PrivateLink](https://docs.aws.amazon.com/vpc/latest/privatelink/what-is-privatelink.html) | Endpoints privados |
| R629 | [Azure Private Endpoint](https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview) | Private Link |
| R630 | [Google Private Service Connect](https://cloud.google.com/vpc/docs/private-service-connect) | Conectividad privada |
| R631 | [AWS IMDS configuration](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html) | IMDSv2 |
| R632 | [Azure Instance Metadata Service](https://learn.microsoft.com/en-us/azure/virtual-machines/instance-metadata-service) | Metadata |
| R633 | [Google Compute metadata](https://cloud.google.com/compute/docs/metadata/overview) | Metadata |
| R634 | [AWS Elastic Load Balancing](https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/what-is-load-balancing.html) | Balanceo |
| R635 | [AWS WAF](https://docs.aws.amazon.com/waf/latest/developerguide/what-is-aws-waf.html) | WAF |
| R636 | [RFC 8446](https://www.rfc-editor.org/info/rfc8446) | TLS 1.3 |
| R637 | [AWS S3 block public access](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html) | Bloqueo S3 |
| R638 | [Azure Blob access authorization](https://learn.microsoft.com/en-us/azure/storage/common/authorize-data-access) | Data plane |
| R639 | [Google Cloud Storage access control](https://cloud.google.com/storage/docs/access-control) | IAM y ACL |
| R640 | [AWS S3 presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html) | Acceso temporal |
| R641 | [Azure SAS overview](https://learn.microsoft.com/en-us/azure/storage/common/storage-sas-overview) | Delegación de recursos |
| R642 | [Google Cloud signed URLs](https://cloud.google.com/storage/docs/access-control/signed-urls) | Acceso firmado |
| R643 | [AWS KMS concepts](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html) | Envelope y claves |
| R644 | [Google envelope encryption](https://cloud.google.com/kms/docs/envelope-encryption) | DEK/KEK |
| R645 | [NIST SP 800-38D](https://csrc.nist.gov/pubs/sp/800/38/d/final) | GCM |
| R646 | [NIST SP 800-57 Part 1 Rev 5](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) | Gestión de claves |
| R647 | [Azure Key Vault overview](https://learn.microsoft.com/en-us/azure/key-vault/general/overview) | Claves y secretos |
| R648 | [AWS Secrets Manager rotation](https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html) | Rotación |
| R649 | [Azure Key Vault overview](https://learn.microsoft.com/en-us/azure/key-vault/general/overview) | Secretos y claves |
| R650 | [Google Secret Manager overview](https://cloud.google.com/secret-manager/docs/overview) | Versiones e IAM |
| R651 | [AWS S3 Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) | Retención y hold |
| R652 | [Azure immutable storage](https://learn.microsoft.com/en-us/azure/storage/blobs/immutable-storage-overview) | Retención |
| R653 | [GCS Bucket Lock](https://cloud.google.com/storage/docs/bucket-lock) | Retención |
| R654 | [BCN Ley 21.719](https://www.bcn.cl/leychile/navegar?idNorma=1209272) | Consultar texto vigente y versiones diferidas; no dictamen |
| R655 | [BCN Ley 21.663](https://www.bcn.cl/leychile/navegar?i=1202434) | Ley Marco de Ciberseguridad; aplicabilidad en módulo 31 |
| R656 | [NIST SP 800-144](https://csrc.nist.gov/pubs/sp/800/144/final) | Privacidad y localización |
| R657 | [AWS CloudTrail user guide](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html) | Eventos control/datos |
| R658 | [Azure Activity Log](https://learn.microsoft.com/en-us/azure/azure-monitor/essentials/activity-log) | Logs plano control |
| R659 | [Google Cloud Audit Logs](https://cloud.google.com/logging/docs/audit) | Tipos de logs |
| R660 | [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks) | Referencia de postura |
| R661 | [AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html) | Observación configuración |
| R662 | [Terraform plan](https://developer.hashicorp.com/terraform/cli/commands/plan) | Plan y refresh |
| R663 | [Terraform state](https://developer.hashicorp.com/terraform/language/state) | Estado |
| R664 | [Terraform validate](https://developer.hashicorp.com/terraform/cli/commands/validate) | Validación |
| R665 | [Terraform sensitive data](https://developer.hashicorp.com/terraform/language/manage-sensitive-data) | Plan y state sensibles |
| R666 | [Terraform state locking](https://developer.hashicorp.com/terraform/language/state/locking) | Concurrencia |
| R667 | [OpenTofu state encryption](https://opentofu.org/docs/language/state/encryption/) | Diferencias de cifrado |
| R668 | [Terraform JSON output](https://developer.hashicorp.com/terraform/internals/json-format) | Plan JSON |
| R669 | [Google SRE error budgets](https://sre.google/workbook/error-budget-policy/) | SLI/SLO/error budget |
| R670 | [AWS Well-Architected Reliability Pillar](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html) | Fiabilidad |
| R671 | [NIST SP 800-34r1](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final) | Continuidad |
| R672 | [AWS global infrastructure regions/AZ](https://aws.amazon.com/about-aws/global-infrastructure/regions_az/) | Dominios de fallo |
| R673 | [Azure availability zones](https://learn.microsoft.com/en-us/azure/reliability/availability-zones-overview) | Zonas |
| R674 | [Google Cloud regions and zones](https://cloud.google.com/compute/docs/regions-zones) | Ubicaciones |
| R675 | [PostgreSQL high availability](https://www.postgresql.org/docs/current/high-availability.html) | Replicación y failover |
| R676 | [PostgreSQL warm standby](https://www.postgresql.org/docs/current/warm-standby.html) | WAL y replicación |
| R677 | [AWS Reliability DR](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/plan-for-disaster-recovery-dr.html) | Recuperación |
| R678 | [AWS disaster recovery options](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html) | Estrategias |
| R679 | [NIST SP 800-34r1](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final) | BIA, RPO/RTO |
| R680 | [Google Cloud DR planning guide](https://cloud.google.com/architecture/dr-scenarios-planning-guide) | Continuidad |
| R681 | [SQLite online backup API](https://www.sqlite.org/backup.html) | Backup consistente local |
| R682 | [Amazon EBS snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-snapshots.html) | Snapshots |
| R683 | [Azure managed disk snapshots](https://learn.microsoft.com/en-us/azure/virtual-machines/snapshot-copy-managed-disk) | Copias de disco |
| R684 | [Google persistent disk snapshots](https://cloud.google.com/compute/docs/disks/snapshots) | Snapshots |
| R685 | [AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html) | Alertas y presupuesto |
| R686 | [Azure budgets](https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets) | Presupuesto |
| R687 | [Google Cloud budgets](https://cloud.google.com/billing/docs/how-to/budgets) | Alertas |
| R688 | [NIST SP 800-61r3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) | Respuesta incidentes |
| R689 | [AWS IAM Security best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) | Identidad y recuperación |
| R690 | [OCI IAM security policies](https://docs.oracle.com/en-us/iaas/Content/Security/Reference/iam_security_topic-IAM_Security_Policies.htm) | Tenancy/compartments |
| R691 | [Terraform terraform_data](https://developer.hashicorp.com/terraform/language/resources/terraform-data) | Provider integrado local |

Consulta: 21-12-2026. Guías de proveedores cambian según versión, servicio y región. Fuentes legales: consultar texto consolidado y vigencia efectiva (incluidas modificaciones y textos diferidos); no se emite conclusión jurídica. No se consultan cuentas o precios reales ni se certifica cumplimiento. Terraform CLI, AWS/Azure/GCP/OCI CLI y servicios cloud no ejecutados.


## Módulo 24 — fuentes técnicas (22-12-2026)

| ID | Fuente | Alcance/versión |
|---|---|---|
| R692 | [NIST SP 800-92](https://csrc.nist.gov/pubs/sp/800/92/final) | Gestión de logs, 2006 |
| R693 | [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) | Respuesta a incidentes, 2025 |
| R694 | [OpenTelemetry observability primer](https://opentelemetry.io/docs/concepts/observability-primer/) | Señales y observabilidad |
| R695 | [OpenTelemetry signals](https://opentelemetry.io/docs/concepts/signals/) | Métricas, logs y trazas |
| R696 | [OpenTelemetry logs](https://opentelemetry.io/docs/concepts/signals/logs/) | Estructura y modelo |
| R697 | [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html) | Formato fecha y hora, 2002 |
| R698 | [chronyc(1)](https://chrony-project.org/doc/latest/chronyc.html) | Tracking y fuentes |
| R699 | [systemd journal fields](https://www.freedesktop.org/software/systemd/man/249/systemd.journal-fields.html) | Campos journal, referencia v249 |
| R700 | [journald.conf](https://www.freedesktop.org/software/systemd/man/247/journald.conf.html) | Persistencia y límites, referencia v247 |
| R701 | [RFC 5424](https://www.rfc-editor.org/rfc/rfc5424.html) | Syslog, 2009 |
| R702 | [RFC 9662](https://www.rfc-editor.org/rfc/rfc9662.html) | Actualización TLS syslog, 2024 |
| R703 | [Docker logging drivers](https://docs.docker.com/engine/logging/configure/) | Drivers y rotación |
| R704 | [NGINX log module](https://nginx.org/en/docs/http/ngx_http_log_module.html) | log_format y escape |
| R705 | [PostgreSQL error reporting and logging](https://www.postgresql.org/docs/current/runtime-config-logging.html) | Logs, documentación current |
| R706 | [PostgreSQL cumulative statistics](https://www.postgresql.org/docs/current/monitoring-stats.html) | Estadísticas, documentación current |
| R707 | [PostgreSQL pg_stat_statements](https://www.postgresql.org/docs/current/pgstatstatements.html) | Agregados, documentación current |
| R708 | [Microsoft Audit Logon](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/audit-logon) | Eventos 4624 y 4625 |
| R709 | [Microsoft event 4625](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4625) | Campos de fallo Windows |
| R710 | [Sysmon](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon) | Telemetría endpoint |
| R711 | [Prometheus metric types](https://prometheus.io/docs/concepts/metric_types/) | Counter, gauge, histogram, summary |
| R712 | [Prometheus exposition formats](https://prometheus.io/docs/instrumenting/exposition_formats/) | Formato de muestras |
| R713 | [Prometheus querying basics](https://prometheus.io/docs/prometheus/latest/querying/basics/) | Vectores y selectores |
| R714 | [Prometheus functions](https://next.prometheus.io/docs/prometheus/latest/querying/functions/) | rate, absent, histogram_quantile; rama docs next |
| R715 | [Prometheus operators](https://next.prometheus.io/docs/prometheus/latest/querying/operators/) | Agregación y matching; rama docs next |
| R716 | [Prometheus histograms and summaries](https://prometheus.io/docs/practices/histograms/) | Cuantiles y agregación |
| R717 | [Prometheus configuration](https://next.prometheus.io/docs/prometheus/latest/configuration/configuration/) | scrape y relabeling; rama docs next |
| R718 | [Prometheus storage](https://prometheus.io/docs/prometheus/latest/storage/) | TSDB y almacenamiento |
| R719 | [Prometheus security model](https://prometheus.io/docs/operating/security/) | Fronteras y riesgos |
| R720 | [Node exporter guide](https://github.com/prometheus/docs/blob/main/docs/guides/node-exporter.md) | Exportador Linux |
| R721 | [Blackbox exporter](https://github.com/prometheus/blackbox_exporter) | Sondas autorizadas |
| R722 | [cAdvisor](https://github.com/google/cadvisor) | Métricas de contenedores |
| R723 | [Prometheus recording rules](https://prometheus.io/docs/practices/rules/) | Convenciones |
| R724 | [Prometheus alerting rules](https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/) | for y evaluación |
| R725 | [Prometheus unit testing rules](https://prometheus.io/docs/prometheus/latest/configuration/unit_testing_rules/) | promtool test rules |
| R726 | [Prometheus alerting practices](https://prometheus.io/docs/practices/alerting/) | Alertas accionables |
| R727 | [Alertmanager](https://prometheus.io/docs/alerting/latest/alertmanager/) | Agrupación, inhibición y silencios |
| R728 | [Google SRE workbook: alerting on SLOs](https://sre.google/workbook/alerting-on-slos/?hl=ca) | Burn-rate y ventanas |
| R729 | [Grafana provisioning](https://grafana.com/docs/grafana/latest/administration/provisioning/) | Datasources y dashboards |
| R730 | [Grafana alerting no data/error](https://grafana.com/docs/grafana/latest/alerting/fundamentals/alert-rule-evaluation/nodata-and-error-states/) | No Data y Error |
| R731 | [Loki overview](https://grafana.com/docs/loki/latest/get-started/overview/) | Streams e índice |
| R732 | [Loki cardinality](https://grafana.com/docs/loki/latest/get-started/labels/cardinality/) | Cardinalidad de streams |
| R733 | [Loki structured metadata](https://grafana.com/docs/loki/latest/get-started/labels/structured-metadata/) | Schema y metadata |
| R734 | [Loki LogQL](https://grafana.com/docs/loki/latest/query/) | Selectores y pipeline |
| R735 | [Loki metric queries](https://grafana.com/docs/loki/latest/query/metric_queries/) | Conteo y tasas |
| R736 | [Loki authentication](https://grafana.com/docs/loki/latest/operations/authentication/) | Proxy y autenticación |
| R737 | [Loki storage](https://grafana.com/docs/loki/latest/operations/storage/) | Almacenamiento |
| R738 | [Alloy send data to Loki](https://grafana.com/docs/loki/latest/send-data/alloy/) | Recolector |
| R739 | [Alloy loki.source.file](https://grafana.com/docs/alloy/latest/reference/components/loki/loki.source.file/) | Lectura de archivo |
| R740 | [Alloy loki.process](https://grafana.com/docs/grafana-cloud/send-data/alloy/reference/components/loki/loki.process/) | Parsing |
| R741 | [Alloy loki.write](https://grafana.com/docs/alloy/latest/reference/components/loki/loki.write/) | Entrega |
| R742 | [OpenTelemetry context propagation](https://opentelemetry.io/docs/concepts/context-propagation/) | Contexto distribuido |
| R743 | [OpenTelemetry traces](https://opentelemetry.io/docs/concepts/signals/traces/) | Spans |
| R744 | [OpenTelemetry Collector configuration](https://opentelemetry.io/docs/collector/configuration/) | Receivers, processors, exporters |
| R745 | [OpenTelemetry sampling](https://opentelemetry.io/docs/concepts/sampling/) | Head/tail sampling |
| R746 | [Grafana Tempo](https://grafana.com/docs/tempo/latest/) | Backend de trazas |
| R747 | [Wazuh architecture](https://documentation.wazuh.com/current/getting-started/architecture.html) | Agente, servidor, indexer y dashboard |
| R748 | [Wazuh log data collection](https://documentation.wazuh.com/current/user-manual/capabilities/log-data-collection/) | Recolección |
| R749 | [Wazuh log data analysis](https://documentation.wazuh.com/current/user-manual/capabilities/log-data-collection/log-data-analysis.html) | Análisis |
| R750 | [Wazuh file integrity monitoring](https://documentation.wazuh.com/current/user-manual/capabilities/file-integrity/index.html) | FIM |
| R751 | [Sigma rules](https://sigmahq.io/docs/basics/rules) | Especificación de consultas |
| R752 | [MITRE ATT&CK detection strategies](https://attack.mitre.org/detectionstrategies/) | Estrategias y telemetría |
| R753 | [Suricata EVE](https://docs.suricata.io/en/latest/output/eve/) | Registros JSON, docs rama en desarrollo |
| R754 | [Zeek conn](https://docs.zeek.org/en/current/scripts/base/protocols/conn/main.zeek.html) | Conexiones |
| R755 | [OpenTelemetry semantic conventions](https://opentelemetry.io/docs/concepts/semantic-conventions/) | Convenciones de señales |

Consulta: 22-12-2026. Documentación dinámica latest/current/next refleja rama consultada; verificar edición y versión exactas antes de usar. Las fuentes históricas RFC y NIST se citan por concepto; no se afirma vigencia universal ni conformidad. CLI, motores y plataformas no ejecutados.

## Módulo 25 — Operaciones SOC, EDR/XDR e inteligencia de amenazas

| ID | Fuente | Aplicación |
|---|---|---|
| R756 | [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) | Integración respuesta y CSF, 2025 |
| R757 | [NIST CSF 2.0](https://csrc.nist.gov/pubs/cswp/29/the-nist-cybersecurity-framework-csf-20/final) | Gobierno y funciones, 2024 |
| R758 | [CISA Federal Government incident and vulnerability response playbooks](https://www.cisa.gov/sites/default/files/2024-08/Federal_Government_Cybersecurity_Incident_and_Vulnerability_Response_Playbooks_508C.pdf) | Playbooks federales; adaptar, no obligación local |
| R759 | [MITRE 11 Strategies of a World-Class SOC](https://www.mitre.org/sites/default/files/2022-04/11-strategies-of-a-world-class-cybersecurity-operations-center.pdf) | Diseño SOC, 2022 |
| R760 | [MITRE ATT&CK Detection Strategies](https://attack.mitre.org/detectionstrategies/) | Estrategias de detección |
| R761 | [MITRE ATT&CK Data Components](https://attack.mitre.org/datacomponents/) | Componentes de datos |
| R762 | [MITRE ATT&CK Data & Tools](https://attack.mitre.org/resources/working-with-attack/) | Navigator y herramientas |
| R763 | [Microsoft Defender XDR advanced hunting](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview) | Hunting autorizado |
| R764 | [Microsoft DeviceProcessEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table) | Esquema plataforma |
| R765 | [Microsoft DeviceNetworkEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table) | Esquema eventos red |
| R766 | [Microsoft AlertInfo](https://learn.microsoft.com/defender-xdr/advanced-hunting-alertinfo-table) | Metadatos alerta |
| R767 | [Microsoft AlertEvidence](https://learn.microsoft.com/en-gb/defender-xdr/advanced-hunting-alertevidence-table) | Evidencia relacionada |
| R768 | [Microsoft Defender for Endpoint response actions](https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts) | Respuesta y restricciones según plataforma |
| R769 | [Microsoft Sysmon](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon) | Sensor Windows, configuración |
| R770 | [Microsoft Sysmon eventos](https://learn.microsoft.com/es-es/windows/security/operating-system-security/sysmon/sysmon-events) | Eventos, documentación ES |
| R771 | [osquery configuration](https://osquery.readthedocs.io/en/latest/deployment/configuration/) | Consultas programadas y configuración |
| R772 | [Wazuh system inventory](https://documentation.wazuh.com/current/user-manual/capabilities/system-inventory/index.html) | Inventario |
| R773 | [Wazuh Active Response](https://documentation.wazuh.com/current/user-manual/capabilities/active-response/) | Capacidad, NO activar en aula |
| R774 | [OASIS STIX 2.1](https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html) | Estándar 10 junio 2021 |
| R775 | [OASIS TAXII 2.1](https://docs.oasis-open.org/cti/taxii/v2.1/os/taxii-v2.1-os.pdf) | Estándar 10 junio 2021 |
| R776 | [FIRST TLP 2.0 en español](https://www.first.org/tlp/docs/v2/TLP-ESv4.pdf) | Semáforo de compartición 2.0 |
| R777 | [FIRST EPSS FAQ](https://www.first.org/epss/faq) | Probabilidad estimada explotación 30 días |
| R778 | [FIRST CVSS v4.0 spec](https://www.first.org/cvss/specification-document) | Severidad técnica v4.0 |
| R779 | [CISA Known Exploited Vulnerabilities catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) | Catálogo dinámico; no se descarga |
| R780 | [MISP documentation](https://misp-project.org/documentation/) | Enriquecimiento y compartición |
| R781 | [OpenCTI enrichment](https://docs.opencti.io/latest/usage/enrichment/) | Conectores, versión latest |
| R782 | [Microsoft Sentinel playbooks](https://learn.microsoft.com/en-us/azure/sentinel/automation/run-playbooks) | Automatización |
| R783 | [Sigma rules](https://sigmahq.io/docs/basics/rules.html) | Detección portable |
| R784 | [NIST SP 800-218 SSDF 1.1](https://csrc.nist.gov/Pubs/sp/800/218/Final) | Desarrollo seguro, 2022 |
| R785 | [NCSC Logging and protective monitoring](https://www.ncsc.gov.uk/collection/device-security-guidance/managing-deployed-devices/logging-and-protective-monitoring) | Telemetría endpoint |
| R786 | [CIS Control 8 Audit Log Management](https://cas.docs.cisecurity.org/en/latest/source/Controls8/) | CIS Controls v8.1 |
| R787 | [SLSA provenance](https://slsa.dev/spec/v1.2/provenance) | Provenance v1.2 |
| R788 | [CISA StopRansomware guide](https://www.cisa.gov/sites/default/files/publications/CISA_MS-ISAC_Ransomware%20Guide_S508C_.pdf) | Preparación y respuesta defensiva |
| R789 | [YARA writing rules](https://yara.readthedocs.io/en/stable/writingrules.html) | Reglas sobre contenido, docs 4.4 |
| R790 | [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html) | Autenticación y resistencia phishing |
| R791 | [Elastic Endpoint response actions](https://www.elastic.co/docs/solutions/security/endpoint-response-actions) | Acciones de respuesta |
| R792 | [Velociraptor artifacts](https://docs.velociraptor.app/docs/artifacts/) | Colección forense autorizada |
| R793 | [MITRE D3FEND resources](https://next.d3fend.mitre.org/resources/D3FEND.pdf) | Técnicas defensivas |
| R794 | [NIST SP 800-92](https://csrc.nist.gov/pubs/sp/800/92/final) | Gestión logs 2006, fundamentos |
| R795 | [Wazuh architecture](https://documentation.wazuh.com/current/getting-started/architecture.html) | Agente, manager, indexer, dashboard |
| R796 | [OpenTelemetry context propagation](https://opentelemetry.io/docs/concepts/context-propagation/) | Correlación contexto de operación |

Consulta: 25-12-2026. Fuentes normativas y documentación de referencia; verificar versión/edición antes de aplicar. Los servicios y motores de plataforma no se ejecutaron.

## Módulo 26 — SIEM, IDS/IPS, Wazuh y Suricata

| ID | Fuente | Aplicación |
|---|---|---|
| R797 | [Wazuh 4.14 Architecture](https://documentation.wazuh.com/4.14/getting-started/architecture.html) | Arquitectura clásica y puertos |
| R798 | [Wazuh 4.14 server](https://documentation.wazuh.com/4.14/getting-started/components/wazuh-server.html) | Componentes del manager |
| R799 | [Wazuh 4.14 Quickstart](https://documentation.wazuh.com/4.14/quickstart.html) | Estimaciones por agentes y guía |
| R800 | [Wazuh current architecture](https://documentation.wazuh.com/current/getting-started/architecture.html) | Rama current 5.x consultada; diferencias con 4.x |
| R801 | [Wazuh 4.14 Rules Syntax](https://documentation.wazuh.com/4.14/user-manual/ruleset/ruleset-xml-syntax/rules.html) | Campos, IDs, frecuencia y relaciones |
| R802 | [Wazuh 4.14 localfile](https://documentation.wazuh.com/4.14/user-manual/reference/ossec-conf/localfile.html) | Configuración de recolección |
| R803 | [Wazuh 4.14 JSON decoder](https://documentation.wazuh.com/4.14/user-manual/ruleset/decoders/json-decoder.html) | Decodificación JSON |
| R804 | [Wazuh 4.14 Testing decoders and rules](https://documentation.wazuh.com/4.14/user-manual/ruleset/testing.html) | Logtest y sesiones |
| R805 | [Wazuh 4.14 log collection](https://documentation.wazuh.com/4.14/user-manual/capabilities/log-data-collection/index.html) | Recolección |
| R806 | [Wazuh 4.14 agent grouping](https://documentation.wazuh.com/4.14/user-manual/agent/agent-management/grouping-agents.html) | Configuración por grupos |
| R807 | [Wazuh 4.14 FIM](https://documentation.wazuh.com/4.14/user-manual/capabilities/file-integrity/index.html) | Integridad |
| R808 | [Wazuh 4.14 SCA](https://documentation.wazuh.com/4.14/user-manual/capabilities/sec-config-assessment/index.html) | Configuración |
| R809 | [Wazuh 4.14 vulnerability detection](https://documentation.wazuh.com/4.14/user-manual/capabilities/vulnerability-detection/index.html) | Inventario y vulnerabilidad |
| R810 | [Suricata 8.0.7 rules format](https://docs.suricata.io/en/suricata-8.0.7/rules/intro.html) | Sintaxis firma |
| R811 | [Suricata 8.0.7 CLI](https://docs.suricata.io/en/suricata-8.0.7/command-line-options.html) | Configuración, offline y -S |
| R812 | [Suricata 8.0.7 thresholds](https://docs.suricata.io/en/suricata-8.0.7/rules/thresholding.html) | Rate limit de alertas y acción IPS |
| R813 | [Suricata 8.0.7 EVE format](https://docs.suricata.io/en/suricata-8.0.7/output/eve/eve-json-format.html) | Tipos, flow_id |
| R814 | [Suricata 8.0.7 EVE output](https://docs.suricata.io/en/suricata-8.0.7/output/eve/eve-json-output.html) | Configuración y community ID |
| R815 | [Suricata 8.0.7 EVE index](https://docs.suricata.io/en/suricata-8.0.7/appendix/eve-index.html) | Campos de EVE |
| R816 | [Suricata 8.0.7 packet capture](https://docs.suricata.io/en/suricata-8.0.7/performance/packet-capture.html) | Distribución de flujos |
| R817 | [Suricata 8.0.7 performance analysis](https://docs.suricata.io/en/suricata-8.0.7/performance/analysis.html) | Salud, CPU y counters |
| R818 | [Suricata 8.0.7 rule management](https://docs.suricata.io/en/suricata-8.0.7/rule-management/index.html) | Ciclo de reglas |
| R819 | [OpenSearch mappings](https://docs.opensearch.org/latest/mappings/) | Tipos y mapping |
| R820 | [OpenSearch ISM](https://docs.opensearch.org/latest/im-plugin/ism/index/) | Lifecycle |
| R821 | [OpenSearch snapshot and restore](https://docs.opensearch.org/latest/tuning-your-cluster/availability-and-recovery/snapshots/snapshot-restore/) | Snapshots y recuperación |
| R822 | [OpenSearch document-level security](https://docs.opensearch.org/latest/security/access-control/document-level-security/) | Permisos de documentos |
| R823 | [OpenSearch Query DSL](https://docs.opensearch.org/latest/query-dsl/) | Búsqueda y filtros |
| R824 | [OpenSearch Bulk API](https://docs.opensearch.org/latest/api-reference/document-apis/bulk/) | Estados por elemento |
| R825 | [OpenSearch create index](https://docs.opensearch.org/latest/api-reference/index-apis/create-index/) | Settings y mappings |
| R826 | [Wazuh 4.14 agent enrollment](https://documentation.wazuh.com/4.14/user-manual/agent/agent-enrollment/index.html) | Inscripción versionada |
| R827 | [Suricata 8.0.7 IPS concept](https://docs.suricata.io/en/suricata-8.0.7/ips/ips-concept.html) | Modo IPS y arquitectura conceptual |
| R828 | [Community ID specification](https://github.com/corelight/community-id-spec) | ID interoperable de flujos, no implementado |
| R829 | [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final) | Respuesta integrada con gestión de riesgos |
| R830 | [OpenSearch index templates](https://docs.opensearch.org/latest/api-reference/index-apis/index-templates/) | Plantillas |
| R831 | [OpenSearch CAT indices](https://docs.opensearch.org/latest/api-reference/cat/cat-indices/) | Salud y uso índices |
| R832 | [OpenSearch cluster health](https://docs.opensearch.org/latest/api-reference/cluster-api/cluster-health/) | Estado cluster |
| R833 | [RFC 5737 (2010)](https://www.rfc-editor.org/info/rfc5737/) | Prefijos IPv4 para documentación |
| R834 | [Wazuh current network IDS integration](https://documentation.wazuh.com/current/proof-of-concept-guide/network-ids-integration.html) | Rama current; no copiar a 4.14 sin adaptar |

Consulta: 26-12-2026. Ejemplos de Wazuh 4.14 y Suricata 8.0.7 por versión; no asumir compatibilidad con current/latest. OpenSearch latest se cita como referencia conceptual/API y debe contrastarse con distribución Wazuh elegida. No se ejecutaron motores ni consultas a servicios.

## Módulo 27: respuesta a incidentes, evidencia y restauración

| Ref | Fuente | Uso |
|---|---|---|
| R835 | [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final) | Respuesta integrada a CSF 2.0; sustituye r2 |
| R836 | [NIST SP 800-86 (2006)](https://csrc.nist.gov/pubs/sp/800/86/final) | Forense y respuesta; guía histórica conceptual, no recetas actuales |
| R837 | [NIST SP 800-184 (2016)](https://csrc.nist.gov/pubs/sp/800/184/final) | Planificación recuperación |
| R838 | [NIST Incident Response project](https://csrc.nist.gov/projects/incident-response) | Ciclo de vida y actualización de referencia |
| R839 | [RFC 3227 (2002)](https://www.rfc-editor.org/info/rfc3227/) | Colección y archivo de evidencia; histórico conceptual |
| R840 | [RFC 3339 (2002)](https://www.rfc-editor.org/info/rfc3339/) | Representación temporal |
| R841 | [SWGDE digital evidence collection](https://www.swgde.org/documents/published-complete-listing/18-f-002-2-0/) | Alcance, documentación y adquisición |
| R842 | [SWGDE forensic acquisitions](https://www.swgde.org/documents/published-complete-listing/17-f-002-best-practices-for-computer-forensic-acquisitions/) | Diseño de adquisición; no ejecutada nativamente |
| R843 | [SWGDE cloud acquisition](https://www.swgde.org/documents/published-complete-listing/23-f-004-best-practices-for-digital-evidence-acquisition-preservation-and-analysis-from-cloud-service-providers/) | Procedencia y límites cloud |
| R844 | [NIST SP 800-92 (2006)](https://csrc.nist.gov/pubs/sp/800/92/final) | Gestión de logs, conceptos |
| R845 | [Python 3.12 hashlib](https://docs.python.org/3.12/library/hashlib.html) | Hashes SHA-256 |
| R846 | [Python 3.12 tarfile](https://docs.python.org/3.12/library/tarfile.html) | Perfil TAR y riesgos extracción |
| R847 | [SQLite Online Backup API](https://sqlite.org/backup.html) | Copia consistente |
| R848 | [SQLite WAL](https://sqlite.org/wal.html) | Write-ahead log y checkpoint |
| R849 | [SQLite integrity_check](https://sqlite.org/pragma.html#pragma_integrity_check) | Comprobación interna y límites |
| R850 | [PostgreSQL 17 Backup and Restore](https://www.postgresql.org/docs/17/backup.html) | Métodos backup |
| R851 | [PostgreSQL 17 pg_dump](https://www.postgresql.org/docs/17/app-pgdump.html) | Dump lógico |
| R852 | [PostgreSQL 17 pg_restore](https://www.postgresql.org/docs/17/app-pgrestore.html) | Restauración lógica |
| R853 | [PostgreSQL 17 PITR](https://www.postgresql.org/docs/17/continuous-archiving.html) | Base backup y archivos WAL |
| R854 | [PostgreSQL 17 pg_verifybackup](https://www.postgresql.org/docs/17/app-pgverifybackup.html) | Verificación base backup y manifiesto |
| R855 | [SQL Server backup and restore](https://learn.microsoft.com/sql/relational-databases/backup-restore/back-up-and-restore-of-sql-server-databases) | Estrategia y prueba, adaptar a versión instalada |
| R856 | [SQL Server RESTORE VERIFYONLY](https://learn.microsoft.com/es-es/sql/t-sql/statements/restore-statements-verifyonly-transact-sql?view=sql-server-ver17) | Verificación no equivale a restore |
| R857 | [SQL Server backup checksums](https://learn.microsoft.com/sql/relational-databases/backup-restore/possible-media-errors-during-backup-and-restore-sql-server) | Checksums y errores de medios |
| R858 | [Docker volumes](https://docs.docker.com/engine/storage/volumes/) | Volúmenes y persistencia, docs dinámica |
| R859 | [systemd journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html) | Consultas de exportación autorizada; verificar versión |
| R860 | [Microsoft Get-WinEvent](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.diagnostics/get-winevent) | Lectura de canales/archivos de aula; docs dinámica |
| R861 | [Microsoft wevtutil](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/wevtutil) | Gestión de canales, sólo ejemplos de lectura de fixture |
| R862 | [Chile Ley 21.663 art. 9](https://www.bcn.cl/leychile/Navegar?idNorma=1202434&idParte=10496172) | Deberes sujetos a aplicabilidad |
| R863 | [Chile Decreto 295 de 2025](https://www.bcn.cl/leychile/Navegar?idNorma=1211466&idParte=10539243&idVersion=) | Reglamento reporte de incidentes |
| R864 | [ANCI importancia de reportar](https://anci.gob.cl/noticias/la-importancia-de-reportar/) | Orientación oficial y canal |
| R865 | [ANCI preguntas frecuentes Portal](https://anci.gob.cl/preguntas-frecuentes-portal-anci/) | Instituciones alcanzadas, consultar aplicabilidad |
| R866 | [ANCI qué hacer frente a incidente](https://anci.gob.cl/noticias/que-hacer-frente-a-un-incidente-de-ciberseguridad/) | Canal oficial de apoyo |
| R867 | [ANCI presentación servicios esenciales y OIV](https://anci.gob.cl/documents/4692/PPT_Presentacion_SE_y_OIV_VF.pdf) | Esquema de plazos sujeto a art. 9 y reglamento |

Consulta: 26-12-2026. Referencias conceptuales históricas distinguidas de manuales de versión. Verificar documentación por versión de plataforma y aplicabilidad normativa jurídica; no se ejecutan motores nativos ni notificaciones.

## Módulo 28: malware, ransomware y defensa

| Ref | Fuente | Uso |
|---|---|---|
| R868 | [NIST IR 8374r1 (2026)](https://csrc.nist.gov/pubs/ir/8374/r1/final) | Ransomware CSF 2.0, resultados de gestión y recuperación |
| R869 | [CISA StopRansomware Guide español](https://www.cisa.gov/sites/default/files/2024-05/StopRansomware-Guide-508C-v3_1_ES.pdf) | Prevención y respuesta defensiva, versión español |
| R870 | [NIST SP 800-83r1 (2013)](https://csrc.nist.gov/pubs/sp/800/83/r1/final) | Marco histórico conceptual de malware, no guía actual de productos |
| R871 | [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final) | Respuesta integrada con gestión de riesgo, CSF 2.0 |
| R872 | [MITRE ATT&CK T1486](https://attack.mitre.org/techniques/T1486/) | Impacto por cifrado, sólo contexto defensor |
| R873 | [MITRE DET0215 v1.0](https://attack.mitre.org/detectionstrategies/DET0215/) | Estrategia defensiva de detección; última modificación 12-05-2026 según ficha |
| R874 | [NIST FIPS 180-4 (2015)](https://csrc.nist.gov/pubs/fips/180-4/upd1/final) | SHA-256 |
| R875 | [ELF ABI](https://refspecs.linuxfoundation.org/elf/elfspec.pdf) | Estructura conceptual de cabeceras; perfil ELF64 del aula limitado |
| R876 | [Microsoft PE Format](https://learn.microsoft.com/en-us/windows/win32/debug/pe-format/) | Cabecera MZ/PE y COFF |
| R877 | [Microsoft Understanding PE signatures](https://learn.microsoft.com/en-us/windows/win32/secbp/understanding-pe-signatures) | Firmas ejecutables y contexto de confianza |
| R878 | [YARA 4.4 Writing rules](https://yara.readthedocs.io/en/stable/writingrules.html) | Patrones, condición y filesize |
| R879 | [ClamAV Scanning](https://docs.clamav.net/manual/Usage/Scanning.html) | CLI, base explícita, opciones según versión |
| R880 | [ClamAV Extended signatures](https://docs.clamav.net/manual/Signatures/ExtendedSignatures.html) | NDB marcador de aula |
| R881 | [ClamAV Signatures](https://docs.clamav.net/manual/Signatures.html) | Formatos, CVD y mantenimiento |
| R882 | [Ubuntu Noble man clamscan](https://manpages.ubuntu.com/manpages/noble/man1/clamscan.1.html) | Return codes 0/1/2, verificar versión local |
| R883 | [Sysmon Microsoft Sysinternals](https://learn.microsoft.com/es-es/sysinternals/downloads/sysmon) | Eventos Windows y alcance |
| R884 | [Microsoft Sysmon events](https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/sysmon-events) | Eventos create process/file, semántica |
| R885 | [Microsoft CFA overview](https://learn.microsoft.com/en-us/microsoft-365/security/defender-endpoint/controlled-folders) | Modo audit/block, requisitos |
| R886 | [Microsoft CFA monitor](https://learn.microsoft.com/en-us/defender-endpoint/controlled-folder-access-monitor) | Monitorizar piloto y falsos positivos |
| R887 | [Wazuh FIM how it works](https://documentation.wazuh.com/current/user-manual/capabilities/file-integrity/how-it-works.html) | Baseline, arranque, versión current a verificar |
| R888 | [Suricata 8.0.7 YAML](https://docs.suricata.io/en/suricata-8.0.7/configuration/suricata-yaml.html) | EVE, compatibilidad; M26 |
| R889 | [Suricata EVE 8.0.0](https://docs.suricata.io/en/suricata-8.0.0/output/eve/eve-json-output.html) | Formato EVE 8.x, no motor ejecutado |
| R890 | [AWS S3 Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) | Versiones, governance y compliance |
| R891 | [AWS Object Lock considerations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock-managing.html) | Restricciones y consulta de versión |
| R892 | [AWS GetObjectRetention](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectRetention.html) | Lectura de retención, no configurar |
| R893 | [Restic 0.20 stable working with repos](https://restic.readthedocs.io/en/stable/045_working_with_repos.html) | Integridad y consulta de copia |
| R894 | [SQLite Backup API](https://www.sqlite.org/backup.html) | Backup en motor |
| R895 | [NIST SP 800-184 (2016)](https://csrc.nist.gov/pubs/sp/800/184/final) | Plan y prueba de recuperación |

Consulta: 26-12-2026. Algunas referencias históricas y de versión; no ejecutar malware ni reproducir técnicas. Consultas y productos nativos de defensa/recovery no ejecutados; revisar versión y alcance.

## Módulo 29: auditoría técnica y evaluación

| Ref | Fuente | Uso |
|---|---|---|
| R896 | [NIST SP 800-53A Rev5 (2022, actualización 5.2.0)](https://csrc.nist.gov/pubs/sp/800/53/a/r5/final) | Métodos y procedimientos de evaluación |
| R897 | [NIST SP 800-53 Rev5 (2020, actualización 5.2.0)](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) | Catálogo de controles |
| R898 | [NIST SP 800-115 (2008)](https://csrc.nist.gov/pubs/sp/800/115/final) | Evaluación técnica histórica, límites |
| R899 | [NIST SP 1301 CSF 2.0 Organizational Profiles (2024)](https://csrc.nist.gov/pubs/sp/1301/final) | Perfiles actual/objetivo, priorización |
| R900 | [CIS Controls v8.1](https://www.cisecurity.org/controls/v8-1) | Salvaguardas priorizadas, fuente no reproducida |
| R901 | [CIS Implementation Groups v8.1](https://www.cisecurity.org/controls/implementation-groups) | IG y contexto riesgo/recursos |
| R902 | [OWASP ASVS 5.0.0 (30-05-2025)](https://asvs.owasp.org/) | Requisitos de aplicación verificables |
| R903 | [OWASP WSTG 4.2](https://wstg.owasp.org/downloads/) | Metodología de referencia, no ejecutar intrusiones |
| R904 | [ISO 19011:2026 (ed.4, mayo 2026)](https://www.iso.org/standard/19011) | Ficha pública de directrices de auditoría, no se reproduce norma |
| R905 | [FIRST CVSS v4.0](https://www.first.org/cvss/specification-document) | Severidad de vulnerabilidades, no score de auditoría |
| R906 | [PostgreSQL 17 row security](https://www.postgresql.org/docs/17/ddl-rowsecurity.html) | Interpretar RLS y rol efectivo |
| R907 | [SQLite Backup API](https://www.sqlite.org/backup.html) | Snapshot del motor de aula |
| R908 | [NIST SP 800-184 (2016)](https://csrc.nist.gov/pubs/sp/800/184/final) | Plan y verificación de recuperación |

Consulta: 26-12-2026. ISO ficha pública; criterios locales no son mapeo formal ni certificación. Versionar marcos y comprobar aplicabilidad.

## Módulo 30 · Gestión de riesgos, SGSI y continuidad

[Fuentes y alcance de consulta](../modulos/30-riesgos-sgsi-continuidad/referencia/fuentes.md). IDs R909–R925, fichas oficiales ISO 31000, 27001, 27002, 27005, 22301 y enmiendas 2024; NIST CSF 2.0, SP 800-30, IR 8286 serie revisada/actualizada, SP 800-34, 800-184, 800-161. Consulta 26-12-2026; no reproducción normativa. Los cálculos, controles locales y plantillas son ejemplos originales no equivalentes a certificación o evaluación de activos reales.

## Módulo 31 · Legislación chilena y privacidad

[Fuentes oficiales R926–R945](../modulos/31-legislacion-privacidad/referencia/fuentes.md), consulta 26-12-2026: Constitución, Leyes 19.628, 21.719, 21.855, 21.663 y Decreto 295, resoluciones ANCI, Ley 21.459, 20.393, 19.799, Código del Trabajo y DT (Dictamen 789/15, ORD 521 05-11-2026, ORD 603 03-12-2026), Ley 19.496 y GDPR comparativo. Vigencia general reforma 15-10-2027 por Ley 21.855, revisar texto y fecha del hecho; no es dictamen jurídico.

## Módulo 32 · Proyecto integrador

[Fuentes R1001–R1011](../modulos/32-proyecto-integrador/referencia/fuentes.md), consulta 27-12-2026: PostgreSQL 17, SQLite backup/WAL, FastAPI/Uvicorn/Nginx/TLS, Docker Compose y seguridad Engine, cryptography/Python, OWASP ASVS y cheat sheets, Prometheus, GitHub Actions, NIST CSF 2.0/SP 800-61 rev.3/SP 800-34, y fuentes legales del módulo 31. Versiones observadas y límites en registro de pruebas; no certificación.
