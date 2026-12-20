# Anexo D — Tablas de red y catálogo Python

Los cálculos son offline, con biblioteca estándar de Python 3.10+ y direcciones de documentación. Inicia `python3` e importa `import ipaddress as ip` y `import struct`. No son instrucciones para asignar direcciones ni comunicar con terceros. La nomenclatura y los cambios de clasificación de direcciones se verifican en R47–R50 y R55.

## 1. IPv4: máscara y tamaño

Para una subred convencional hasta /30, hosts teóricos = total − 2. /31 se admite en enlaces punto a punto según RFC 3021 (dos extremos); /32 designa una única dirección. Ningún resultado implica que una dirección esté disponible o autorizada.

| Prefijo | Máscara | Total de direcciones | Hosts convencionales |
|---|---|---:|---:|
| /16 | 255.255.0.0 | 65.536 | 65.534 |
| /20 | 255.255.240.0 | 4.096 | 4.094 |
| /21 | 255.255.248.0 | 2.048 | 2.046 |
| /22 | 255.255.252.0 | 1.024 | 1.022 |
| /23 | 255.255.254.0 | 512 | 510 |
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |
| /29 | 255.255.255.248 | 8 | 6 |
| /30 | 255.255.255.252 | 4 | 2 |
| /31 | 255.255.255.254 | 2 | No aplica fórmula |
| /32 | 255.255.255.255 | 1 | Dirección individual |

## 2. Direcciones de uso especial

| Bloque | Uso |
|---|---|
| 10.0.0.0/8 | Privadas RFC 1918 |
| 172.16.0.0/12 | Privadas, no todo 172/8 |
| 192.168.0.0/16 | Privadas |
| 127.0.0.0/8 | Loopback IPv4 |
| 169.254.0.0/16 | Link-local IPv4 |
| 192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24 | Documentación RFC 5737 |
| 224.0.0.0/4 | Multicast IPv4 |
| ::/128 | IPv6 no especificada |
| ::1/128 | Loopback IPv6 |
| fe80::/10 | Link-local IPv6 |
| fc00::/7 | Unique local; fd00::/8 asignación local definida |
| 2001:db8::/32 | Documentación IPv6 |
| ff00::/8 | Multicast IPv6 |

## 3. Identificadores de protocolo

EtherType: 0x0800 IPv4; 0x0806 ARP; 0x8100 etiqueta 802.1Q; 0x86DD IPv6; 0x88A8 S-Tag (no soportado por lector). Protocol/Next Header IP: 1 ICMPv4; 6 TCP; 17 UDP; 58 ICMPv6. Son espacios de identificación distintos, también distintos de puertos TCP/UDP. Las cabeceras Ethernet II sin tag ocupan 14 bytes, con una etiqueta 18; IPv4 mínimo 20, IPv6 base 40, UDP 8. Las opciones, cabeceras de extensión y padding cambian otros offsets.

## 4. Expresiones en Python

| Expresión | Resultado o propósito |
|---|---|
| `ip.ip_address('192.0.2.77')` | Objeto IPv4Address |
| `ip.ip_address('2001:db8::1')` | Objeto IPv6Address |
| `ip.ip_interface('192.0.2.77/26').ip` | 192.0.2.77 |
| `ip.ip_interface('192.0.2.77/26').network` | 192.0.2.64/26 |
| `ip.ip_interface('192.0.2.77/26').netmask` | 255.255.255.192 |
| `ip.ip_network('192.0.2.77/26', strict=False)` | Normaliza a 192.0.2.64/26 |
| `ip.ip_network('192.0.2.77/26')` | ValueError: bits de host |
| `ip.ip_network('192.0.2.64/26').network_address` | 192.0.2.64 |
| `ip.ip_network('192.0.2.64/26').broadcast_address` | 192.0.2.127 |
| `ip.ip_network('192.0.2.64/26').prefixlen` | 26 |
| `ip.ip_network('192.0.2.64/26').num_addresses` | 64 |
| `ip.ip_network('192.0.2.64/26').hostmask` | 0.0.0.63 |
| `ip.ip_network('192.0.2.64/26')[1]` | 192.0.2.65 |
| `ip.ip_network('192.0.2.64/26')[-2]` | 192.0.2.126 |
| `list(ip.ip_network('192.0.2.0/30').hosts())` | Dos hosts convencionales |
| `list(ip.ip_network('192.0.2.0/31').hosts())` | Dos extremos |
| `len(list(ip.ip_network('192.0.2.0/32').hosts()))` | 1 |
| `ip.ip_address('192.0.2.100') in ip.ip_network('192.0.2.64/26')` | True |
| `ip.ip_address('192.0.2.128') in ip.ip_network('192.0.2.64/26')` | False |
| `ip.ip_network('192.0.2.0/25').overlaps(ip.ip_network('192.0.2.64/26'))` | True |
| `ip.ip_network('192.0.2.64/26').subnet_of(ip.ip_network('192.0.2.0/24'))` | True |
| `ip.ip_network('192.0.2.0/24').supernet_of(ip.ip_network('192.0.2.64/26'))` | True |
| `list(ip.ip_network('192.0.2.0/24').subnets(new_prefix=26))` | Cuatro /26 |
| `ip.ip_network('192.0.2.64/26').supernet(new_prefix=25)` | 192.0.2.0/25 |
| `list(ip.collapse_addresses([ip.ip_network('192.0.2.0/25'), ip.ip_network('192.0.2.128/25')]))` | Un /24 |
| `list(ip.summarize_address_range(ip.ip_address('192.0.2.0'), ip.ip_address('192.0.2.63')))` | Un /26 |
| `ip.ip_address('192.0.2.10').packed.hex()` | c000020a |
| `ip.ip_address(bytes.fromhex('c000020a'))` | 192.0.2.10 |
| `ip.ip_address('127.0.0.1').is_loopback` | True |
| `ip.ip_address('169.254.10.2').is_link_local` | True |
| `ip.ip_address('224.0.0.1').is_multicast` | True |
| `ip.ip_address('::1').is_loopback` | True |
| `ip.ip_address('::').is_unspecified` | True |
| `ip.ip_address('fe80::12').is_link_local` | True |
| `ip.ip_address('ff02::1').is_multicast` | True |
| `ip.ip_address('2001:0db8:0005:0000:0000:0000:0000:0001').compressed` | 2001:db8:5::1 |
| `ip.ip_address('2001:db8::1').exploded` | Ocho grupos completos |
| `ip.ip_network('2001:db8:5::/64').num_addresses` | 18.446.744.073.709.551.616 |
| `ip.ip_network('2001:db8:5::/64').prefixlen` | 64 |
| `ip.ip_network('2001:db8:5::/64')[-1]` | Última dirección, no broadcast |
| `ip.ip_network('2001:db8:5::/56').version` | 6 |
| `ip.ip_address('192.0.2.10').version` | 4 |
| `len(ip.ip_address('2001:db8::1').packed)` | 16 bytes |
| `struct.pack('!H', 0x0800).hex()` | 0800, endian de red |
| `struct.unpack('!H', bytes.fromhex('86dd'))[0]` | 34525 |
| `struct.calcsize('!HHHH')` | 8 bytes UDP |
| `struct.calcsize('!IHBB16s16s')` | 40 bytes IPv6 base |
| `(0xA00A >> 13) & 7` | PCP 5 |
| `0xA00A & 0x0FFF` | VID 10 |
| `(0xA00A >> 12) & 1` | DEI 0 |
| `int.from_bytes(bytes.fromhex('8100'), 'big')` | 33024 |
| `bytes.fromhex('020000000001').hex(':')` | 02:00:00:00:00:01 |
| `2**(32-26)` | 64 |
| `2**(128-64)` | 18.446.744.073.709.551.616 |

**54 expresiones Python.** Nunca enumeres una /64 con list(): su espacio es enorme. is_private/is_global tienen semántica de biblioteca y de registros IANA, no equivalen a RFC1918 ni a permiso. Ejercita pertenencia explícita de bloques con ip_network y verifica versión.
