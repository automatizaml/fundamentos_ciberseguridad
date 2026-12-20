# 07-A — Seleccionar una ruta por longest prefix match

[Índice](../README.md) · [Teoría](../02-tablas-rutas.md) · [Código](../codigo/rutas.py)

**Tiempo:** 60–90 min. Offline, sin sockets ni consultas kernel.

```bash
python3 -B codigo/rutas.py
```
1. Antes de ejecutar, calcula pertenencia de .70, .71, .10 y 203.0.113.8 a cada tabla. Para /26, máscara .192 y .71 AND .192=.64. 
2. Predice .70 blackhole /32; .71 /26 métrica99, .10 /24 métrica5, otro /0; IPv6 2001:db8:7::5 /64 conectado. Explica por qué /26 gana sobre /24 aunque métrica mayor.
3. Prueba:
```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from rutas import Ruta,lookup,TABLA
assert lookup("198.51.100.70",TABLA)["estado"]=="blackhole"
assert lookup("198.51.100.71",TABLA)["prefijo"]=="198.51.100.64/26"
r=[Ruta("192.0.2.0/24","a"),Ruta("192.0.2.0/24","b")]
assert lookup("192.0.2.5",r)["estado"]=="empate"
PY
```
4. Agrega a una lista de copia /27 que cubre .71; ¿qué prefijo gana? /27. Agrega dos /27 con métricas 10,20. Espera la menor para mismo prefijo (modelo). No cambiar rutas reales. 
5. Calcula agregación de dos /25 adyacentes y explica por qué /32 excepción prevalece; compara /128 IPv6. 
**Evidencia:** tabla prefijos, resultados, prueba, una discrepancia entre modelo y kernel real (RPDB, resolución recursiva, ECMP).
