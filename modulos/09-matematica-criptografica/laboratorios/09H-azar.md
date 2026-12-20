# 09-H — Sesgo modular y aleatoriedad de API

[Índice](../README.md) · [Teoría](../08-aleatoriedad.md) · [Código](../codigo/azar.py)

**Tiempo:** 60–75 min. Enumeración determinista de universo pequeño y consulta a API del SO solo para longitud/rango de muestra efímera. No crear ni imprimir secretos/tokens, guardar semillas reales o modificar fuentes.
```bash
python3 -B codigo/azar.py
```
U=8,N=6: modulo {0:2,1:2,2:1,3:1,4:1,5:1}, rechazo cada valor 1, descarta2. Para U=16,N=10: los seis residuos iniciales tienen 2 preimágenes, 4 restantes una; L=10, rechazo6, aceptación 5/8 y esperanza 8/5 intentos independientes. Verifica:
```python
from azar import conteos, simulacion, api_sistema
s,r,d=conteos(4,10)
assert d==6 and sum(r.values())==10 and len(set(r.values()))==1
assert simulacion(7)==simulacion(7)
assert api_sistema()==(16,True)
```
La igualdad de semillas permite reproducir test, no secrecía. Caso U=256,N=16: rechazo 0. Compara requisitos nonce y salt, explícita que unicidad no se deduce de impredecibilidad. No imprimir bytes del SO ni comparar dos muestras como prueba de seguridad. Si acceso a fuente local falla, registrar y no sustituir por random. Entrega tabla y explicación de contratos. No queda archivo.
