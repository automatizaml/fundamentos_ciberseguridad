# 09-C — Bézout, inversos y CRT

[Índice](../README.md) · [Teoría](../03-euclides-crt.md) · [Código](../codigo/modular.py)

**Tiempo:** 90 min. Aritmética pequeña, offline.
```bash
python3 -B codigo/modular.py
```
Bézout (2,-9,47), inverso(17,3120)=2753, CRT(2,3,3,5)=(8,15). Calcula 240,46 a mano y sustituye hacia atrás. Para 99,78 obtén (3,-11,14), verifica igualdad. inverso(7,19)=11. Resuelve x≡3 mod7, x≡6 mod11: x=17 (mod77), verifica ambos.
```python
from modular import egcd, inverso, crt
d,u,v=egcd(99,78)
assert d==3 and 99*u+78*v==d
assert (7*inverso(7,19))%19==1
x,n=crt(3,7,6,11)
assert (x%7,x%11,n)==(3,6,77)
```
Prueba inverso(6,15) y crt(1,6,3,9): ValueError. Da ejemplo de módulos no coprimos con solución, como x≡1 mod4 y x≡3 mod6: x=9 mod12, nuestro CRT lo rechaza por contrato, no por imposibilidad general. En copia, verifica cinco combinaciones a,b de signos. Entrega tablas de q,r,coeficientes y dos casos negativos. No usar para claves reales.
