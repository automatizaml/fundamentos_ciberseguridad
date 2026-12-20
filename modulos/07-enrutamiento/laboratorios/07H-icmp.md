# 07-H — ICMP en bytes: echo y checksum

[Índice](../README.md) · [Teoría](../08-icmp.md) · [Código](../codigo/icmp_binario.py)

**Tiempo:** 60–90 min. Bytes no transmitidos.
```bash
python3 -B codigo/icmp_binario.py
```
Echo v4 tipo8 código0 checksum cef4 id7 seq1 y payload SAD-DEMO. Echo v6 tipo128 code0 checksum fb26 con contexto 2001:db8:7::1→::2. 
1. Separa 8 bytes cabecera y 8 carga. Compara checksum v4 y v6 pseudoheader. 
2. Cambia último byte en objeto de memoria; validez falsa. Modifica IPv6 src/dst en verificación y observa invalidez (pseudoheader).
```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from icmp_binario import mensaje,leer
q=mensaje(8,0,bytes.fromhex("00070001"),b"SAD-DEMO")
assert leer(q)["valido"]
assert not leer(q[:-1]+b"X")["valido"]
PY
```
3. Explica error tipo11/0 y tipo3/4 v4; v6 tipo3/0 y2/0. ICMP no posee puertos.
4. Opcional una sola solicitud loopback propia si herramienta disponible: Linux/macOS ping -c 1 127.0.0.1; Windows ping -n 1 127.0.0.1. Sin instalar ni elevar privilegios; no red externa. En verificación herramienta ausente. No interpretar falta de respuesta como servicio caído.
**Evidencia:** tabla campos, checksum y negativo, diferencia informativo/error. 
