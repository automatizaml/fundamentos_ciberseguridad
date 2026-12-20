# Anexo C — Análisis de paquetes y filtros

Trabaja únicamente con el archivo generado en [05-F](../laboratorios/05F-pcap.md). Estos ejemplos son lectura offline, no captura ni reproducción de paquetes. La columna de resultados se deriva de los bytes comprobados por Python, no de una ejecución de Wireshark/TShark/tcpdump (no instalados aquí). El archivo tiene cuatro registros: ARP solicitud (1), ARP respuesta (2), VLAN10/IPv4/UDP (3), IPv6/UDP (4). No habilites resolución de nombres. Verifica las versiones y [R54](../../../docs/referencias.md).

## 1. Filtros de visualización Wireshark / TShark

Pégalos en la barra de filtro de visualización o usa `tshark -n -r resultados/muestra-red.pcap -Y 'EXPRESION'`. Son filtros sobre protocolos ya disecados, diferentes a BPF. Un resultado vacío puede deberse a una cabecera ausente, no a que el tráfico sea seguro.

| Filtro | Registros esperados / propósito |
|---|---|
| `frame.number == 1` | 1; número de registro |
| `frame.number >= 3` | 3, 4 |
| `frame.len == 60` | 1, 2 |
| `frame.len == 64` | 3 |
| `frame.len == 70` | 4 |
| `frame.cap_len == 60` | 1, 2 |
| `eth` | 1–4; Ethernet |
| `eth.src == 02:00:00:00:00:01` | 1, 3, 4 |
| `eth.src == 02:00:00:00:00:02` | 2 |
| `eth.dst == ff:ff:ff:ff:ff:ff` | 1; difusión |
| `eth.dst == 02:00:00:00:00:02` | 3, 4 |
| `eth.addr == 02:00:00:00:00:01` | 1–4; origen o destino |
| `eth.type == 0x0806` | 1, 2 |
| `eth.type == 0x8100` | 3; tipo exterior |
| `eth.type == 0x86dd` | 4 |
| `vlan` | 3 |
| `vlan.id == 10` | 3 |
| `vlan.id == 20` | ninguno |
| `vlan.etype == 0x0800` | 3; tipo interior |
| `arp` | 1, 2 |
| `arp.opcode == 1` | 1 |
| `arp.opcode == 2` | 2 |
| `arp.src.proto_ipv4 == 192.0.2.10` | 1 |
| `arp.dst.proto_ipv4 == 192.0.2.10` | 2 |
| `arp.src.hw_mac == 02:00:00:00:00:02` | 2 |
| `arp.dst.proto_ipv4 == 192.0.2.11` | 1 |
| `ip` | 3 |
| `ip.src == 192.0.2.10` | 3 |
| `ip.dst == 192.0.2.11` | 3 |
| `ip.addr == 192.0.2.10` | 3 |
| `ip.addr == 192.0.2.0/24` | 3 |
| `ip.ttl == 64` | 3 |
| `ip.hdr_len == 20` | 3 |
| `ip.len == 36` | 3; excluye Ethernet/padding |
| `ip.proto == 17` | 3 |
| `ipv6` | 4 |
| `ipv6.src == 2001:db8:5::10` | 4 |
| `ipv6.dst == 2001:db8:5::11` | 4 |
| `ipv6.addr == 2001:db8:5::10` | 4 |
| `ipv6.hlim == 64` | 4 |
| `ipv6.plen == 16` | 4 |
| `ipv6.nxt == 17` | 4 |
| `udp` | 3, 4 |
| `udp.srcport == 49152` | 3, 4 |
| `udp.dstport == 49153` | 3, 4 |
| `udp.port == 49153` | 3, 4 |
| `udp.length == 16` | 3, 4 |
| `udp.checksum` | 3, 4; campo presente, no implica validez |
| `vlan.id == 10 && udp` | 3 |
| `ipv6 && udp` | 4 |
| `arp && eth.dst == ff:ff:ff:ff:ff:ff` | 1 |
| `ip \|\| ipv6` | 3, 4 |
| `arp \|\| vlan` | 1–3 |
| `!arp` | 3, 4 |
| `udp && frame.len > 60` | 3, 4 |
| `ip && !vlan` | ninguno |
| `tcp` | ninguno; control negativo |

## 2. Herramientas offline

Desde la carpeta del módulo, una vez generado el PCAP. `-n` de TShark y `-nn` de tcpdump evitan resoluciones laterales. La comilla simple protege expresiones del shell; en CMD utiliza doble comilla.

| Comando | Uso |
|---|---|
| `tshark --version` | Consultar versión |
| `tshark -n -r resultados/muestra-red.pcap` | Resumen de cuatro registros |
| `tshark -n -r resultados/muestra-red.pcap -c 2` | Lee hasta dos registros |
| `tshark -n -r resultados/muestra-red.pcap -Y arp` | Filtra solicitudes y respuestas |
| `tshark -n -r resultados/muestra-red.pcap -Y vlan` | Trama etiquetada |
| `tshark -n -r resultados/muestra-red.pcap -Y ipv6` | Trama IPv6 |
| `tshark -n -r resultados/muestra-red.pcap -V` | Desglose de campos |
| `tshark -n -r resultados/muestra-red.pcap -x` | Hexadecimal y ASCII |
| `tshark -n -r resultados/muestra-red.pcap -T fields -e frame.number -e frame.len` | Número y longitud |
| `tshark -n -r resultados/muestra-red.pcap -Y arp -T fields -e arp.opcode -e arp.src.proto_ipv4 -e arp.dst.proto_ipv4` | Campos ARP |
| `tshark -n -r resultados/muestra-red.pcap -Y vlan -T fields -e vlan.id -e vlan.etype` | Campos 802.1Q |
| `tshark -n -r resultados/muestra-red.pcap -Y udp -T fields -e ip.src -e ipv6.src -e udp.dstport` | Columnas según familia |
| `tshark -n -r resultados/muestra-red.pcap -Y ip -T fields -e ip.ttl -e ip.len` | Cabecera IPv4 |
| `tshark -n -r resultados/muestra-red.pcap -Y ipv6 -T fields -e ipv6.hlim -e ipv6.plen` | Cabecera IPv6 |
| `tshark -n -r resultados/muestra-red.pcap -T json` | Salida estructurada (solo fixture) |
| `tcpdump --version` | Versión y libpcap vinculada |
| `tcpdump -nn -r resultados/muestra-red.pcap` | Resumen offline |
| `tcpdump -nn -e -r resultados/muestra-red.pcap` | Incluye cabecera de enlace |
| `tcpdump -nn -vv -r resultados/muestra-red.pcap` | Detalles de protocolo |
| `tcpdump -nn -XX -r resultados/muestra-red.pcap` | Bytes de enlace y contenido |
| `tcpdump -nn -c 1 -r resultados/muestra-red.pcap` | Primer registro |
| `tcpdump -nn -r resultados/muestra-red.pcap 'arp'` | 1, 2 |
| `tcpdump -nn -r resultados/muestra-red.pcap 'ip6'` | 4 |
| `tcpdump -nn -r resultados/muestra-red.pcap 'vlan'` | 3 |
| `tcpdump -nn -r resultados/muestra-red.pcap 'vlan 10'` | 3 |
| `tcpdump -nn -r resultados/muestra-red.pcap 'vlan and ip and udp'` | 3; BPF ajusta offset tras vlan |
| `tcpdump -nn -r resultados/muestra-red.pcap 'ether dst ff:ff:ff:ff:ff:ff'` | 1 |
| `tcpdump -nn -r resultados/muestra-red.pcap 'ether src 02:00:00:00:00:02'` | 2 |
| `tcpdump -nn -r resultados/muestra-red.pcap 'ip6 and udp'` | 4 |
| `python3 codigo/lectura_pcap.py` | Lector propio del subconjunto de la muestra |

BPF se aplica a paquetes crudos: no equivale a los filtros de visualización. Una VLAN cambia offsets; no supongas que `ip` incluye IPv4 etiquetado en todos los tipos de enlace. Un PCAP en loopback o una interfaz virtual puede tener otro enlace. Wireshark puede no validar checksums según preferencias; el lector propio comprobó los creados. Las interfaces reales pueden mostrar efectos de offload, no necesariamente corrupción.

**Total: 87 ejemplos de filtros y lectura.**
