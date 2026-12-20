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

Fuentes de consulta para módulos posteriores (no sustituyen la investigación específica): [OWASP](https://owasp.org/), [MITRE ATT&CK](https://attack.mitre.org/), [IETF RFC Editor](https://www.rfc-editor.org/), [NIST CSRC](https://csrc.nist.gov/), [SEED Labs](https://seedsecuritylabs.org/) y documentación oficial de cada herramienta.

Los tutoriales de comunidades y repositorios en español son referencias secundarias: verificar exactitud, vigencia, licencias y resultados independientemente. No inferir permiso de reutilización de la visibilidad de un repositorio.
