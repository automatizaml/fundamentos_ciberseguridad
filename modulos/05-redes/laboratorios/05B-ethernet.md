# 05-B — Decodificar Ethernet II en memoria

[Índice](../README.md) · [Teoría](../03-ethernet.md) · [Código](../codigo/ethernet.py)

**Tiempo:** 60–75 min. **Alcance:** bytes de cabeceras inventadas, no sockets crudos ni construcción de tramas para transmitir. Python 3.10+. Desde raíz del curso:

```bash
cd modulos/05-redes
python3 codigo/ethernet.py
```

Salida observada:
```text
{'destino': '02:00:00:00:00:02', 'origen': '02:00:00:00:00:01', 'ethertype': '0x0800', 'protocolo': 'IPv4', 'vid': 20, 'pcp': 0, 'dei': 0, 'offset_carga': 18}
```

Desglosa hex antes de ejecutar:
```text
02 00 00 00 00 02 | 02 00 00 00 00 01 | 81 00 | 00 14 | 08 00
destino           | origen           | TPID  | TCI   | EtherType
```

struct.unpack_from("!6s6sH", trama) lee destino, origen y campo inicial de 16 bits. La etiqueta 0x8100 agrega otros cuatro bytes a interpretar. TCI & 0x0fff recupera 12 bits del VID; desplazamientos recuperan PCP y DEI. Un ejemplo de solo cabecera es válido para el parser de cabecera, no significa trama completa válida en medio.

## Ejercicio

```python
import sys,struct
sys.path.insert(0,"codigo")
from ethernet import cabecera
from tramas_pcap import ipv4,arp
b = bytearray(ipv4())
r = cabecera(bytes(b))
assert r["vid"] == 10
struct.pack_into("!H", b, 14, (3<<13)|(1<<12)|20)
r = cabecera(bytes(b))
assert (r["pcp"],r["dei"],r["vid"]) == (3,1,20)
print(cabecera(arp(1)))
```

El cambio es únicamente en memoria; no se transmite ni modifica NIC. Identifica cuánto cambia el tamaño de cabecera entre tag y sin tag. No confundas PCP con prioridad absoluta de servicio: depende de políticas.

## Prueba negativa

```python
try:
    cabecera(ipv4()[:16])
except ValueError as e:
    print("Rechazada:",e)
else:
    raise AssertionError("Tag incompleto aceptado")
```

Desafío: añade prueba de VID 4095 reservado y de EtherType no conocido, distinguiendo tipo válido desconocido de etiqueta encadenada no soportada. Ejecuta suite. **Evidencia:** bytes señalados, offset y dos rechazos. Si falla, revisa endianidad, tamaño y tipo; no abras sockets raw.
