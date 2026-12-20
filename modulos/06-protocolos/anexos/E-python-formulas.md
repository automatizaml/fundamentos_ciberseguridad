# Anexo E — Python, fórmulas y tablas técnicas

Expresiones offline y cálculos de los programas originales. Desde carpeta del módulo en Bash/POSIX, `PYTHONPATH=codigo python3 -B`; en Windows, establecer ruta de importación para sesión propia o iniciar desde codigo y usar los módulos por nombre. Importa struct, ipaddress, tcp_secuencias (ts), dns_binario (db), dhcp_concesion (dh), quic_modelo (qu), pcap_protocolos (pc), udp_datagramas (ud), latencia (la) con alias. No utilizar con mensajes de terceros. No construir paquetes en red ni capturar producción.

## 1. Cabeceras y aritmética

| Expresión | Resultado / interpretación |
|---|---|
| `struct.calcsize("!HHIIBBHHH")` | 20 TCP base |
| `struct.calcsize("!HHHH")` | 8 UDP |
| `struct.calcsize("!6H")` | 12 DNS |
| `struct.calcsize("<IHHIIII")` | 24 PCAP global |
| `struct.calcsize("<IIII")` | 16 PCAP por registro |
| `struct.pack("!H",443).hex()` | 01bb |
| `struct.pack("!I",1001).hex()` | 000003e9 |
| `struct.pack("!I",300).hex()` | 0000012c |
| `struct.unpack("!H",bytes.fromhex("0035"))[0]` | 53 |
| `int.from_bytes(bytes.fromhex("c000020a"),"big")` | Entero representación IPv4 |
| `str(ipaddress.IPv4Address(bytes.fromhex("c000020a")))` | 192.0.2.10 |
| `(0x50 >> 4)*4` | 20 bytes TCP header |
| `(0x80 >> 4)*4` | 32 bytes TCP header |
| `bool(0x12 & 0x02)` | SYN presente |
| `bool(0x12 & 0x10)` | ACK presente |
| `bool(0x12 & 0x01)` | FIN ausente |
| `ts.siguiente(1000,0,True)` | 1001 SYN |
| `ts.siguiente(1001,120)` | 1121 |
| `ts.siguiente(1121,0,False,True)` | 1122 FIN |
| `ts.siguiente(2**32-1,1)` | 0 wrap |
| `1500-20-20` | 1460 carga TCP IPv4 elemental |
| `1500-40-20` | 1440 carga TCP IPv6 elemental |
| `1500-20-8` | 1472 UDP IPv4 elemental |
| `1500-40-8` | 1452 UDP IPv6 elemental |
| `100_000_000*0.04/8` | 500000 B BDP |
| `65536/0.04*8/1_000_000` | 13.1072 Mbit/s techo ideal |
| `min(32768,65536)-24576` | 8192 B margen modelo de ventanas |

## 2. DNS, DHCP, varint

| Expresión | Resultado / interpretación |
|---|---|
| `db.nombre_wire("portal.sad.example").hex()` | Etiquetas de 6,3,7 y final 00 |
| `len(db.nombre_wire("portal.sad.example"))` | 20 bytes QNAME |
| `len(db.muestra())` | 52 bytes respuesta |
| `db.leer(db.muestra())["id"]` | 4660 |
| `db.leer(db.muestra())["pregunta"]` | portal.sad.example. |
| `db.leer(db.muestra())["respuestas"][0]["ttl"]` | 300 |
| `db.leer(db.muestra())["qr"]` | True |
| `int.from_bytes(bytes.fromhex("c00c"),"big") & 0x3fff` | Offset comprimido 12 |
| `bool(0x8180 & 0x8000)` | QR |
| `bool(0x8180 & 0x0100)` | RD |
| `bool(0x8180 & 0x0080)` | RA |
| `0x8180 & 15` | RCODE 0 |
| `dh.opciones(dh.muestra_opciones())[53]` | 5 DHCPACK |
| `dh.opciones(dh.muestra_opciones())[1]` | 255.255.255.192 |
| `dh.opciones(dh.muestra_opciones())[51]` | 3600 s |
| `dh.estado(1799,3600)` | BOUND |
| `dh.estado(1800,3600)` | RENEWING |
| `dh.estado(3150,3600)` | REBINDING |
| `dh.estado(3600,3600)` | EXPIRADA |
| `3600*7//8` | 3150 T2 modelo |
| `qu.codificar(63).hex()` | 3f |
| `qu.codificar(64).hex()` | 4040 |
| `qu.codificar(16384).hex()` | 80004000 |
| `qu.codificar(2**30).hex()` | c000000040000000 |
| `qu.decodificar(bytes.fromhex("4040"))` | (64,2) |
| `qu.decodificar(bytes.fromhex("80004000"))` | (16384,4) |
| `1 << (bytes.fromhex("40")[0] >> 6)` | Largo varint 2 |
| `2**62-1` | Máximo varint |

## 3. Diagnóstico offline y PCAP

| Expresión | Resultado / interpretación |
|---|---|
| `ud.observar_ids([1,2,3],[2,1,2])` | Falta 3, dup 2, desorden True |
| `la.descomponer([0,18,48,78,158,178])` | Incrementos 18/30/30/80/20 |
| `la.descomponer([0,0,0,0,80,100],True)` | Sin establecimiento nuevo |
| `len(pc.tramas())` | 13 |
| `len(pc.muestra())` | 1206 |
| `sum(map(len,pc.tramas()))` | 974 |
| `len(pc.REQ)` | 69 |
| `len(pc.RESP)` | 85 |
| `1001+len(pc.REQ)` | 1070 ACK |
| `5001+len(pc.RESP)` | 5086 ACK |
| `pc.checksum(pc.tramas()[5][14:34])` | 0 (cabecera IPv4 válida) |
| `24+13*16+974` | 1206 PCAP |
| `[len(f) for f in pc.tramas()]` | [78,94,60,60,60,123,60,139,60,60,60,60,60] |

**Total: 68 expresiones.** El valor aritmético no equivale a prueba empírica; respeta el alcance de cada modelo.

## 4. Tabla de referencia rápida

| Protocolo | Identificador/puerto de referencia | Unidad |
|---|---|---|
| TCP | IP protocol 6 | Segmento; API flujo bytes |
| UDP | IP protocol 17 | Datagrama |
| DNS clásico | UDP/TCP 53 | Mensaje; TCP añade prefijo largo |
| DHCPv4 | UDP 67 servidor, 68 cliente | Mensaje BOOTP+opciones |
| DHCPv6 | UDP 546 cliente, 547 servidor/relay | Mensajes DHCPv6 distintos |
| HTTP | TCP 80 convencional | Mensaje semántico |
| HTTPS HTTP/1.1 o h2 | TCP 443 convencional | HTTP sobre TLS |
| HTTP/3 | UDP 443 convencional | HTTP sobre QUIC |
| DoT | TCP 853 convencional | DNS sobre TLS |
| DoQ | UDP 853 convencional | DNS sobre QUIC |
| DoH | HTTPS, común 443 | DNS en mensajes HTTP |
| PostgreSQL | TCP 5432 convencional | Protocolo DB; no publicar por defecto |
| SSH | TCP 22 convencional | Canal de administración según política |

Puerto registrado no prueba protocolo ni autorización; no probar estos puertos contra redes externas. IANA R71.
