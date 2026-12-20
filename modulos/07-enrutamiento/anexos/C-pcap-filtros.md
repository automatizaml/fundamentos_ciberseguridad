# Anexo C — Filtros y comandos offline para ruta/ICMP

Solo archivo generado en 07-I resultados/rutas.pcap, seis registros artificiales. No captura, replay, consultas de nombres ni sondeo. Wireshark/TShark/tcpdump no instalados, resultados predichos desde bytes y documentación. En errores, disector puede exponer campos exteriores e interiores (citas), por lo que un filtro de campo puede incluir varias instancias; use frame.number para distinguir. R54, R76, R94.


## Wireshark: enlace y cabeceras IPv4

| Comando / expresión | Interpretación y límite |
|---|---|
| `frame.number == 1` | Echo de ida local |
| `frame.number == 2` | Echo de vuelta local |
| `frame.number == 3` | TTL1 a router |
| `frame.number == 4` | Time Exceeded |
| `frame.number == 5` | UDP DF1 demasiado grande |
| `frame.number == 6` | Frag Needed |
| `frame.number >= 3` | Escenarios hacia R |
| `frame.len == 60` | 1,2,3 |
| `frame.len == 70` | 4,6 |
| `frame.len == 1442` | 5 |
| `frame.cap_len == 1442` | 5 |
| `eth.src == 02:00:00:00:00:10` | 1,3,5 |
| `eth.src == 02:00:00:00:00:01` | 4,6 |
| `eth.dst == 02:00:00:00:00:01` | 3,5 (gateway) |
| `eth.dst == 02:00:00:00:00:20` | 1 |
| `eth.dst == 02:00:00:00:00:10` | 2,4,6 |
| `eth.type == 0x0800` | Todos |
| `ip` | Todos, incluyendo cita disecada |
| `ipv6` | Ninguno |
| `ip.src == 192.0.2.10` | 1,3,5 y posibles citas 4/6 |
| `ip.dst == 203.0.113.20` | 3,5 y posibles citas 4/6 |
| `ip.addr == 192.0.2.1` | 4,6 (IP R) |
| `ip.addr == 192.0.2.20` | 1,2 |
| `ip.ttl == 1` | 3 y posible cita 4 |
| `ip.ttl == 64` | Todos menos 3 (exteriores) |
| `ip.len == 36` | 1,2,3 y posible cita 4 |
| `ip.len == 56` | 4,6 exteriores |
| `ip.len == 1428` | 5 y posible cita 6 |
| `ip.hdr_len == 20` | Cabecera base, todos |
| `ip.flags.df == 1` | 5 y posible cita 6 |
| `ip.flags.mf == 1` | Ninguno; no fragmentos |
| `ip.frag_offset > 0` | Ninguno |
| `ip.proto == 1` | 1–4,6 exterior |
| `ip.proto == 17` | 5 y posible cita 6 |
| `ip.checksum` | Campo presente, no prueba validez |
| `frame.number == 3 && ip.ttl == 1` | 3 |
| `frame.number == 5 && ip.flags.df == 1` | 5 |
| `frame.number == 6 && ip.len == 1428` | 6 si diseca cita (no largo externo) |

## Wireshark: ICMP, UDP y combinación

| Comando / expresión | Interpretación y límite |
|---|---|
| `icmp` | 1,2,3,4,6 |
| `icmp.type == 8` | 1,3, posible cita 4 |
| `icmp.type == 0` | 2 |
| `icmp.type == 11` | 4 |
| `icmp.type == 3` | 6 |
| `icmp.type == 3 && icmp.code == 4` | 6 |
| `icmp.type == 11 && icmp.code == 0` | 4 |
| `icmp.type == 8 && icmp.code == 0` | Request, posible cita |
| `icmp.ident == 7` | Echo y posible cita |
| `icmp.seq == 1` | 1,2 |
| `icmp.seq == 2` | 3 y posible cita 4 |
| `icmp.mtu == 1400` | 6 |
| `icmp.checksum` | Campo presente |
| `icmp.checksum.status` | Campo si disector lo ofrece |
| `udp` | 5, posible cita 6 |
| `udp.port == 53000` | 5 y posible cita 6 |
| `udp.dstport == 53001` | 5 y posible cita 6 |
| `udp.length == 1408` | 5 y posible cita 6 |
| `udp.checksum == 0` | UDP omitido permitido v4 fixture |
| `tcp` | Ninguno |
| `icmpv6` | Ninguno, captura v4 |
| `dns` | Ninguno |
| `http` | Ninguno |
| `frame.number == 4 && icmp.type == 11` | 4 |
| `frame.number == 6 && icmp.mtu == 1400` | 6 |
| `frame.number == 5 && udp` | 5 |
| `icmp.type == 11 \|\| icmp.type == 3` | 4,6 |
| `eth.dst == 02:00:00:00:00:01 && ip.dst == 203.0.113.20` | 3,5 |
| `frame.number <= 2 && icmp` | 1,2 |

## TShark offline

| Comando / expresión | Interpretación y límite |
|---|---|
| `tshark --version` | Versión |
| `tshark -n -r resultados/rutas.pcap` | Resumen |
| `tshark -n -r resultados/rutas.pcap -c 2` | 1,2 |
| `tshark -n -r resultados/rutas.pcap -V` | Detalle campos y citas |
| `tshark -n -r resultados/rutas.pcap -x` | Hex offline |
| `tshark -n -r resultados/rutas.pcap -Y icmp` | ICMP |
| `tshark -n -r resultados/rutas.pcap -Y udp` | UDP, posible cita |
| `tshark -n -r resultados/rutas.pcap -Y 'icmp.type == 11'` | Error TTL |
| `tshark -n -r resultados/rutas.pcap -Y 'icmp.type == 3 && icmp.code == 4'` | MTU |
| `tshark -n -r resultados/rutas.pcap -Y 'frame.number == 4' -V` | Cita Echo |
| `tshark -n -r resultados/rutas.pcap -Y 'frame.number == 6' -x` | Bytes del error MTU |
| `tshark -n -r resultados/rutas.pcap -Y 'frame.number == 5' -V` | UDP DF |
| `tshark -n -r resultados/rutas.pcap -T fields -e frame.number -e frame.len` | Número y tamaño |
| `tshark -n -r resultados/rutas.pcap -T fields -e eth.src -e eth.dst -e ip.src -e ip.dst` | MAC/IP; puede haber múltiples |
| `tshark -n -r resultados/rutas.pcap -T fields -e frame.number -e ip.ttl -e ip.flags.df` | TTL/DF y posibles citas |
| `tshark -n -r resultados/rutas.pcap -Y icmp -T fields -e icmp.type -e icmp.code -e icmp.mtu` | Campos ICMP |
| `tshark -n -r resultados/rutas.pcap -Y 'frame.number <= 2' -T fields -e icmp.ident -e icmp.seq` | IDs Echo |
| `tshark -n -r resultados/rutas.pcap -Y 'frame.number == 5' -T fields -e udp.length -e udp.checksum` | Largo y checksum omitido |
| `tshark -n -r resultados/rutas.pcap -T json` | Estructurado, fixture solamente |
| `tshark -n -r resultados/rutas.pcap -q -z conv,ip` | Conversaciones IPv4, según disector |
| `tshark -G fields` | Ayuda campos y versiones, salida extensa |
| `tshark -h` | Ayuda |

## tcpdump BPF, solo lectura de archivo

| Comando / expresión | Interpretación y límite |
|---|---|
| `tcpdump --version` | Versión |
| `tcpdump -nn -r resultados/rutas.pcap` | Resumen |
| `tcpdump -nn -e -r resultados/rutas.pcap` | Ethernet |
| `tcpdump -nn -vv -r resultados/rutas.pcap` | Detalle |
| `tcpdump -nn -XX -r resultados/rutas.pcap` | Bytes |
| `tcpdump -nn -c 2 -r resultados/rutas.pcap` | 1,2 |
| `tcpdump -nn -r resultados/rutas.pcap 'icmp'` | 1,2,3,4,6 |
| `tcpdump -nn -r resultados/rutas.pcap 'udp'` | 5; protocolos externos |
| `tcpdump -nn -r resultados/rutas.pcap 'icmp[0] = 8'` | 1,3 |
| `tcpdump -nn -r resultados/rutas.pcap 'icmp[0] = 0'` | 2 |
| `tcpdump -nn -r resultados/rutas.pcap 'icmp[0] = 11'` | 4 |
| `tcpdump -nn -r resultados/rutas.pcap 'icmp[0] = 3 and icmp[1] = 4'` | 6 |
| `tcpdump -nn -r resultados/rutas.pcap 'ip[8] = 1'` | 3 TTL exterior |
| `tcpdump -nn -r resultados/rutas.pcap 'ip[6:2] & 0x4000 != 0'` | 5 DF exterior |
| `tcpdump -nn -r resultados/rutas.pcap 'dst host 203.0.113.20'` | 3,5 |
| `tcpdump -nn -r resultados/rutas.pcap 'src host 192.0.2.1'` | 4,6 |
| `tcpdump -nn -r resultados/rutas.pcap 'ether dst 02:00:00:00:00:01'` | 3,5 |
| `tcpdump -nn -r resultados/rutas.pcap 'udp dst port 53001'` | 5 |
| `tcpdump -nn -r resultados/rutas.pcap 'ip[2:2] = 1428'` | 5 largo IP exterior |
| `tcpdump -nn -r resultados/rutas.pcap 'icmp and dst host 192.0.2.10'` | 2,4,6 |
| `man tcpdump` | D; documentación |
| `man pcap-filter` | D; sintaxis BPF |

**Total: 111 ejemplos.**

No generalizar offsets a otros tipos de enlace/versiones/fragmentos. No inferir RTT, pérdida real, seguridad ni conectividad de muestras inventadas. No publicar PCAP productivos.