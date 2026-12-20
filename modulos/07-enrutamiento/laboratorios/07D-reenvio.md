# 07-D — Reenvío IP, TTL y MTU por salto

[Índice](../README.md) · [Teoría](../01-reenvio-y-planos.md) · [Código](../codigo/reenvio.py)

**Tiempo:** 60–90 min. Routers simbólicos sin configurar host.
```bash
python3 -B codigo/reenvio.py
```
1. R1 interfaz a MTU1500, R2 b MTU1400, destino lógico. TTL64 y largo1200→entregado_modelo TTL62. Dibuja Ethernet MAC de next hop vs IP final.
2. TTL1→tiempo_excedido en R1; TTL2→R2. Predice long1450 DF True: pasa R1, R2 descarta fragmentation needed. DF False: programa indica requeriría fragmentación, no fragmenta.
3. Repite tamaño1400 exacto; prueba:
```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from reenvio import simular,ROUTERS,ENLACES
r=simular("192.0.2.10","203.0.113.20",64,1400,True,ROUTERS,"R1",ENLACES)
assert r["estado"]=="entregado_modelo" and r["ttl"]==62
PY
```
4. Cambia enlace de copia R2→R1 (bucle documentado). Usa max_saltos=4, TTL64; espera límite de simulación. TTL bajo agotaría primero. No crear bucles reales.
5. Simula IPv6 con prefijo ::/0 y MTU1400, largo1450, espera packet_too_big; IPv6 router no fragmenta. 
**Evidencia:** matrices de pasos con TTL entrada/salida, MTU, decisión; límites: no vecinos reales, no ICMP real, no ruta de regreso, no colas.
