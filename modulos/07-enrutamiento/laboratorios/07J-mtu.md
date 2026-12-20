# 07-J — Presupuesto MTU, fragmentación IPv4 y DF

[Índice](../README.md) · [Teoría](../09-mtu-fragmentacion.md) · [Código](../codigo/mtu.py)

**Tiempo:** 60–75 min. Solo aritmética offline. 
```bash
python3 -B codigo/mtu.py
```
1. MTU1400, IPv4/TCP base→1360; IPv6/UDP base→1352. MTU1500 y overhead hipotético50 + IPv4/TCP→1410. No asumir túnel real consume50.
2. Payload3000, MTU1400: fragmentos1376,1376,248; offsets0,172,344; totales1396,1396,268. MF true,true,false. DF True→None (requeriría error, no envío).
3. Prueba payload2000 con MTU1500: primer bloque1480, segundo520; offset0 y185; totales1500/540.
```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from mtu import fragmentos,presupuesto
f=fragmentos(2000,1500)
assert [r["datos"] for r in f]==[1480,520]
assert [r["offset8"] for r in f]==[0,185]
assert presupuesto(1500,40,8)==1452
PY
```
4. Explica por qué IPv6 router no fragmenta, PTB relevante y DPLPMTUD. Caso PDF pequeño/grande: hipótesis MTU vs app 413, proxy timeout o I/O. Diseña evidencia no producción, no cambiar MTU.
**Evidencia:** cálculos, límites del modelo y tabla hipótesis.
