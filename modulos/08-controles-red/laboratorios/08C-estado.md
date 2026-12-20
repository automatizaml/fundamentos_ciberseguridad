# 08-C — Estado, retorno y expiración

[Índice](../README.md) · [Teoría](../03-firewall-estado.md) · [Código](../codigo/estado.py)

**Tiempo:** 90 min. Solo reloj inyectado, sin sockets.
```bash
python3 -B codigo/estado.py
```
Predicción: SYN nuevo, SYNACK/ACK/DATOS permitido_estado, a t=30 denegado_sin_estado. En una sesión Python añade:
```python
from estado import Estado, Flujo
t=[0]
s=Estado(lambda:t[0],ttl=30,capacidad=1)
f=Flujo("app","tcp","10.8.2.10",51000,"10.8.3.20",5432)
assert s.procesar(f,"ACK",True)=="denegado_sin_estado"
assert s.procesar(f,"SYN",True)=="nuevo"
assert s.procesar(f.reverso(),"SYNACK")=="permitido_estado"
assert s.procesar(f,"ACK")=="permitido_estado"
t[0]=29
assert s.procesar(f.reverso(),"DATOS")=="permitido_estado"
t[0]=30
assert s.procesar(f,"DATOS")=="permitido_estado"
```
Iniciar intérprete desde módulo con PYTHONPATH=codigo o cargar desde código mediante IDE. Dibuja tabla estado/vencimiento y explica por qué renovación al segundo 29 impide expiración en 30. Crea otro flujo con sport distinto y capacidad llena: no admitido. Cambia zona en retorno: sin estado. UDP DATAGRAMA puede tener estado pese a no conectar TCP. Documenta al menos tres comportamientos ausentes del modelo (p. ej. NAT, secuencias, timers por estado). Recuperación: instancias nuevas y reloj nuevo, no tocar conntrack real.
