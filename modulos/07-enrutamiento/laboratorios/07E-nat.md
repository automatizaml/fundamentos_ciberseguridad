# 07-E — SNAT/NAPT: traducciones y expiración

[Índice](../README.md) · [Teoría](../05-nat-fundamentos.md) · [Código](../codigo/nat_estado.py)

**Tiempo:** 75–90 min. Tabla memoria, no creación de reglas ni sockets. 
```bash
python3 -B codigo/nat_estado.py
```
Dos flujos TCP privados 10.7.1.10 y .11 sport53000 a 203.0.113.20:443. Mapeos 192.0.2.5:40000 y :40001. Retorno restituye IP y sport de cliente. 
1. Haz tabla original/externa/inversa. Indica campos que cambiarían IPv4/TCP checksum. No cambiar payload ni secuencias en NAPT simple.
2. Reloj t0, ttl30 del modelo; repetir misma salida reutiliza puerto y refresca duración. Prueba:
```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from nat_estado import NAT,Flujo
t=[0];n=NAT("192.0.2.5",lambda:t[0],(40000,))
a=Flujo("TCP","10.7.1.10",53000,"203.0.113.20",443)
b=n.salida(a)
assert b.sport==40000
t[0]=30
assert n.retorno(Flujo("TCP",b.destino,b.dport,b.origen,b.sport)) is None
PY
```
3. Con pool de dos, tercer flujo TCP produce RuntimeError; UDP mismo número puerto espacio distinto en modelo. No extrapolar capacidad ni TTL al NAT real. Agrega test peer diferente/no asociación. 
4. Explica mapping vs filtering, conntrack vs socket, failover sin estado; no modificar firewall ni generar carga.
**Evidencia:** tabla y prueba de expiración, caso agotamiento simbólico; diferencia de NAT y firewall.
