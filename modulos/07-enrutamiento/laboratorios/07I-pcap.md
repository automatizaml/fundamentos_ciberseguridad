# 07-I — Captura artificial con tres intercambios ICMP

[Índice](../README.md) · [Teoría](../11-pcap-rutas.md) · [Código](../codigo/pcap_ruta.py) · [Filtros](../anexos/C-pcap-filtros.md)

**Tiempo:** 90–120 min. Offline; no captura viva ni replay.
```bash
python3 -B codigo/pcap_ruta.py
python3 -B -m unittest discover -s tests -v
```
Genera resultados/rutas.pcap tamaño1882 bytes, seis registros; no sobrescribe (xb). Si ya existe, copia nueva o elimina únicamente archivo generado propio mediante administrador de archivos. 
1. Completa tabla seis tramas: MAC, IP, TTL, tipo, código, tamaños (60,60,60,70,1442,70).
2. Identifica Echo reply ID7 seq1; solicitud a otra red TTL1, error4 cita 28 bytes; UDP DF1 IP1428, error6 MTU1400.
3. Opción Wireshark/TShark: abre solo fixture, deshabilita resolución nombres, filtra icmp.type == 11 y frame.number == 6. Campo ip.ttl/udp puede incluir citas en filtros de visualización; BPF externo udp normalmente 5. No declarar ejecución de herramientas ausentes.
4. Revisión en memoria:
```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from pcap_ruta import tramas,muestra
from icmp_binario import leer
f=tramas()
assert len(muestra())==1882
assert f[3][42:70]==f[2][14:42]
assert leer(f[5][34:70])["mtu"]==1400
PY
```
5. Sumas IP/ICMP validadas por tests; UDP checksum omitido en fixture IPv4. Timestamps ficticios, no RTT. 
**Evidencia:** tabla bytes, correlación de cita, predicción filtros, salida test. PCAP no se versiona.
