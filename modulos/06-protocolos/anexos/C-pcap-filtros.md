# Anexo C — Análisis offline DNS, TCP y HTTP

Usar solamente el PCAP artificial `resultados/protocolos.pcap`, generado en 06-I. Estas predicciones surgen de bytes y pruebas Python, no se ejecutaron Wireshark/TShark/tcpdump (no instalados). No habilitar resolución de nombres. Filtros Wireshark visibles con -Y en TShark; BPF en tcpdump son otra sintaxis. R54 y R76. Tabla de tramas en [lección 6.11](../11-pcap-interpreta.md).


## Filtros Wireshark de enlace, IP y UDP

| Comando / expresión | Interpretación y límite |
|---|---|
| `frame.number == 1` | DNS pregunta |
| `frame.number == 2` | DNS respuesta |
| `frame.number >= 3` | 3–13 |
| `frame.number == 6 \|\| frame.number == 8` | Datos HTTP |
| `frame.len == 60` | 3,4,5,7,9,10,11,12,13 |
| `frame.len == 123` | 6 |
| `frame.len == 139` | 8 |
| `eth.src == 02:00:00:00:00:10` | 1,3,5,6,9,11,12 |
| `eth.dst == 02:00:00:00:00:20` | Mismos registros |
| `eth.type == 0x0800` | Todos; IPv4 |
| `ip` | Todos |
| `ipv6` | Ninguno |
| `ip.src == 192.0.2.10` | Cliente |
| `ip.dst == 192.0.2.20` | Cliente a servidor |
| `ip.addr == 192.0.2.20` | Ambos sentidos, 13 registros |
| `ip.proto == 17` | 1,2 |
| `ip.proto == 6` | 3–13 |
| `ip.ttl == 64` | Todos |
| `ip.len == 109` | 6 |
| `ip.len == 125` | 8 |
| `ip.len == 40` | ACK/SYN/FIN sin payload de ejemplo |
| `udp` | 1,2 |
| `udp.port == 53` | 1,2 |
| `udp.srcport == 53000` | 1 |
| `udp.dstport == 53000` | 2 |
| `udp.length == 44` | 1 (8+36) |
| `udp.length == 60` | 2 (8+52) |
| `udp.checksum` | Presencia de campo, no prueba validez |

## Filtros de DNS

| Comando / expresión | Interpretación y límite |
|---|---|
| `dns` | 1,2 |
| `dns.flags.response == 0` | 1 |
| `dns.flags.response == 1` | 2 |
| `dns.id == 0x1234` | 1,2 |
| `dns.flags.recdesired == 1` | 1,2 |
| `dns.flags.recavail == 1` | 2 |
| `dns.flags.truncated == 1` | Ninguno |
| `dns.flags.rcode == 0 && dns.flags.response == 1` | 2 |
| `dns.qry.name == "portal.sad.example"` | 1,2 (presentación disector) |
| `dns.qry.type == 1` | 1,2 |
| `dns.qry.class == 1` | 1,2 |
| `dns.count.queries == 1` | 1,2 |
| `dns.count.answers == 1` | 2 |
| `dns.a == 192.0.2.20` | 2 |
| `dns.resp.ttl == 300` | 2 |
| `dns && udp` | 1,2 |
| `dns && tcp` | Ninguno; fixture DNS por UDP |

## Filtros TCP y HTTP

| Comando / expresión | Interpretación y límite |
|---|---|
| `tcp` | 3–13 |
| `tcp.port == 80` | 3–13 |
| `tcp.srcport == 49152` | Cliente 3,5,6,9,11,12 |
| `tcp.dstport == 49152` | Servidor 4,7,8,10,13 |
| `tcp.flags.syn == 1` | 3,4 |
| `tcp.flags.syn == 1 && tcp.flags.ack == 0` | 3 |
| `tcp.flags.syn == 1 && tcp.flags.ack == 1` | 4 |
| `tcp.flags.fin == 1` | 10,12 |
| `tcp.flags.reset == 1` | Ninguno |
| `tcp.flags.push == 1` | 6,8 |
| `tcp.flags.ack == 1` | 4–13 |
| `tcp.len == 0` | 3,4,5,7,9,10,11,12,13 |
| `tcp.len > 0` | 6,8 |
| `tcp.len == 69` | 6 |
| `tcp.len == 85` | 8 |
| `tcp.hdr_len == 20` | Todos TCP |
| `tcp.seq_raw == 1000` | 3 |
| `tcp.seq_raw == 5000` | 4 |
| `tcp.ack_raw == 1070` | 7,8,10 |
| `tcp.ack_raw == 5086` | 9 |
| `tcp.ack_raw == 5087` | 11,12 |
| `tcp.ack_raw == 1071` | 13 |
| `tcp.window_size_value == 8192` | TCP, campo anunciado sin escala |
| `tcp.stream == 0` | Flujo TCP único, ID esperado de disector |
| `tcp.analysis.retransmission` | Ninguno esperado; heurística |
| `tcp.analysis.duplicate_ack` | Ninguno esperado; heurística |
| `http` | 6,8 esperado si decodificado |
| `http.request` | 6 |
| `http.request.method == "GET"` | 6 |
| `http.host == "portal.sad.example"` | 6 |
| `http.request.uri == "/health"` | 6 |
| `http.response` | 8 |
| `http.response.code == 200` | 8 |
| `http.content_length == 2` | 8 |
| `http && tcp.len > 0` | 6,8 |
| `tls` | Ninguno; no TLS |
| `quic` | Ninguno; no QUIC |
| `dns \|\| http` | 1,2,6,8 según disector |
| `tcp && !http` | 3,4,5,7,9,10,11,12,13 según disector |

## TShark lectura offline

| Comando / expresión | Interpretación y límite |
|---|---|
| `tshark --version` | Versión |
| `tshark -n -r resultados/protocolos.pcap` | Resumen |
| `tshark -n -r resultados/protocolos.pcap -c 2` | Primeros dos |
| `tshark -n -r resultados/protocolos.pcap -Y dns` | DNS |
| `tshark -n -r resultados/protocolos.pcap -Y tcp` | TCP |
| `tshark -n -r resultados/protocolos.pcap -Y http` | HTTP |
| `tshark -n -r resultados/protocolos.pcap -Y 'tcp.flags.syn == 1'` | SYN |
| `tshark -n -r resultados/protocolos.pcap -Y 'tcp.flags.fin == 1'` | FIN |
| `tshark -n -r resultados/protocolos.pcap -Y 'tcp.len > 0'` | Carga TCP |
| `tshark -n -r resultados/protocolos.pcap -Y 'frame.number == 6' -V` | Detalle GET |
| `tshark -n -r resultados/protocolos.pcap -Y 'frame.number == 8' -x` | Bytes respuesta |
| `tshark -n -r resultados/protocolos.pcap -T fields -e frame.number -e frame.len` | Tamaños |
| `tshark -n -r resultados/protocolos.pcap -Y dns -T fields -e dns.id -e dns.qry.name -e dns.a` | Extracción DNS |
| `tshark -n -r resultados/protocolos.pcap -Y tcp -T fields -e frame.number -e tcp.seq_raw -e tcp.ack_raw -e tcp.len` | SEQ/ACK absolutos |
| `tshark -n -r resultados/protocolos.pcap -Y tcp -T fields -e tcp.srcport -e tcp.dstport -e tcp.flags` | Puertos y flags |
| `tshark -n -r resultados/protocolos.pcap -Y http -T fields -e http.request.method -e http.response.code` | Solicitud/respuesta |
| `tshark -n -r resultados/protocolos.pcap -Y http -T fields -e http.host -e http.content_length` | Autoridad/largo |
| `tshark -n -r resultados/protocolos.pcap -q -z conv,tcp` | Conversación TCP |
| `tshark -n -r resultados/protocolos.pcap -q -z conv,udp` | Conversación UDP |
| `tshark -n -r resultados/protocolos.pcap -q -z follow,tcp,ascii,0` | Solo flujo artificial |
| `tshark -n -r resultados/protocolos.pcap -T json` | Estructurado, no usar con PCAP sensible |
| `tshark -G fields` | Documentación de campos instalados; gran salida |
| `tshark -h` | Ayuda local |

## tcpdump: BPF solo offline

| Comando / expresión | Interpretación y límite |
|---|---|
| `tcpdump --version` | Versión |
| `tcpdump -nn -r resultados/protocolos.pcap` | Resumen |
| `tcpdump -nn -e -r resultados/protocolos.pcap` | Dirección Ethernet |
| `tcpdump -nn -vv -r resultados/protocolos.pcap` | Detalle |
| `tcpdump -nn -S -r resultados/protocolos.pcap tcp` | SEQ absolutas |
| `tcpdump -nn -c 2 -r resultados/protocolos.pcap` | 1,2 |
| `tcpdump -nn -r resultados/protocolos.pcap 'udp'` | 1,2 |
| `tcpdump -nn -r resultados/protocolos.pcap 'udp port 53'` | 1,2 |
| `tcpdump -nn -r resultados/protocolos.pcap 'udp dst port 53'` | 1 |
| `tcpdump -nn -r resultados/protocolos.pcap 'tcp port 80'` | 3–13 |
| `tcpdump -nn -r resultados/protocolos.pcap 'tcp src port 49152'` | Cliente TCP |
| `tcpdump -nn -r resultados/protocolos.pcap 'tcp dst port 49152'` | Servidor TCP |
| `tcpdump -nn -r resultados/protocolos.pcap 'host 192.0.2.20'` | Todos |
| `tcpdump -nn -r resultados/protocolos.pcap 'src host 192.0.2.10'` | Cliente |
| `tcpdump -nn -r resultados/protocolos.pcap 'tcp[tcpflags] & tcp-syn != 0'` | 3,4 |
| `tcpdump -nn -r resultados/protocolos.pcap 'tcp[tcpflags] & tcp-fin != 0'` | 10,12 |
| `tcpdump -nn -r resultados/protocolos.pcap 'tcp[tcpflags] & tcp-rst != 0'` | Ninguno |
| `tcpdump -nn -XX -r resultados/protocolos.pcap 'tcp port 80'` | Bytes fixture |
| `tcpdump -nn -A -r resultados/protocolos.pcap 'tcp port 80'` | ASCII fixture; no payload real |
| `man pcap-filter` | Documentación BPF |
| `man tcpdump` | Documentación |

**Total: 128 ejemplos.**

Campos y disectores dependen de versión/preferencias. BPF selecciona bytes/headers sin parser de aplicación completo; los filtros de visualización usan campos disecados. En fixture HTTP sin TLS se lee contenido deliberadamente ficticio; no exportar datos o claves de producción. Filtros tcp[tcpflags] presuponen enlace/IP aplicable, no generalizables a todos los tipos ni IPv6 con extensiones sin comprobar.