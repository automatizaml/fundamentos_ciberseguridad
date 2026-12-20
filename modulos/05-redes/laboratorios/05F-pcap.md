# 05-F — Crear y analizar un PCAP artificial offline

[Índice](../README.md) · [Teoría](../08-encapsulacion-pcap.md) · [Generador](../codigo/tramas_pcap.py) · [Lector](../codigo/lectura_pcap.py)

**Tiempo:** 90–120 min. **Alcance:** archivo generado con cuatro tramas inventadas, sin transmisión, captura ni replay. El lector solo acepta el formato/nombre fijo del laboratorio. Python 3.10+, opcional Wireshark/TShark ya instalados en equipo propio. El archivo generado no se versiona (resultados/ ignorado).

## Crear y leer

```bash
python3 codigo/tramas_pcap.py
python3 codigo/lectura_pcap.py
```

Salida inicial observada: PCAP sintético, 342 bytes. Si ya existe resultados/muestra-red.pcap, el generador falla por diseño para no sobrescribir. Si ese archivo es el generado por ti y quieres repetir, elimínalo de forma explícita mediante tu administrador de archivos o usa una copia de laboratorio nueva. No elimines archivos de producción.

Contenido observado:
| N.º | Tipo | Tamaño capturado | Particularidad |
|---:|---|---:|---|
| 1 | ARP solicitud | 60 | broadcast MAC, objetivo IPv4 .11 |
| 2 | ARP respuesta | 60 | unicast MAC, objetivo .10 |
| 3 | IPv4 + UDP | 64 | VLAN 10, TTL 64, checksums válidos |
| 4 | IPv6 + UDP | 70 | Hop Limit 64, checksum UDP válido |

PCAP tiene 24 bytes de cabecera global y 4×16 bytes de cabeceras de registro; 60+60+64+70 bytes de tramas; total 342. Fíjate en que las tramas son ejemplos separados, no una comunicación completa realmente observada. Ethernet sin FCS. La muestra IPv4 contiene padding; UDP usa longitud 16 y datos 8.

## Verificar checksums

```python
import sys
sys.path.insert(0,"codigo")
from tramas_pcap import ipv4, muestra
from lectura_pcap import analizar_trama, leer
r = leer(muestra())
assert len(r)==4
b=bytearray(ipv4())
b[18+20+8] ^= 1  # diferencia de un byte de datos, únicamente en memoria
r=analizar_trama(bytes(b))
assert r["checksum_ipv4"]=="valido"
assert r["checksum_udp"]=="invalido"
```

La prueba no simula ataque real ni modifica red. IPv4 checksum cubre cabecera; UDP cubre pseudoheader, cabecera y datos. Checksum no es autenticidad. Luego ensaya `leer(muestra()[:-1])`: rechaza registro truncado.

## Abrir con analizador (opcional, no probado aquí)

En Wireshark, File → Open y selecciona **el archivo local propio**. No pulses iniciar capturas. En barra de filtro de visualización escribe `arp`, `vlan.id == 10` o `ipv6 && udp`; compara tabla. Filtra sobre archivo, no tráfico ajeno. El archivo es PCAP clásico de datos sintéticos y se analizó con código propio; Wireshark/TShark no se instalaron/ejecutaron en entorno técnico. Si TShark ya existe: `tshark -r resultados/muestra-red.pcap -Y "ipv6 && udp"`. 

**Desafío:** verifica el campo de longitud IP y offsets; calcula checksum conocido de RFC 1071 con función checksum. Agrega prueba de link type incorrecto y diferencia de longitud. No intentes procesar capturas externas con lector limitado.

**Evidencia:** tabla, cálculo 342, checksums, rechazo de truncado. Si ejecutaste visualización opcional, anota versión y salida, no afirmes prueba si no la realizaste. Limpieza: elimina exclusivamente el PCAP propio si lo deseas.
