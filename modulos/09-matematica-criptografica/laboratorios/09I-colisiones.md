# 09-I — Probabilidad de colisiones y estabilidad numérica

[Índice](../README.md) · [Teoría](../09-colisiones.md) · [Código](../codigo/colisiones.py)

**Tiempo:** 75–90 min. Solo cálculo probabilístico, no búsqueda de colisiones de hashes.
```bash
python3 -B codigo/colisiones.py
```
365 días,23 muestras ≈0,507297; b32,k10000 ≈0,0115729; b64,k1e6 ≈2,7105e-8. Calcula N=16,k=3, 1−15/16·14/16=23/128. 
```python
from colisiones import exacta, aproximada
from fractions import Fraction as F
assert exacta(16,3)==F(23,128)
assert exacta(4,5)==1
assert aproximada(256,2)>0
for k in (2,10,100,1000):
    a=float(exacta(65536,k)); b=aproximada(16,k)
    print(k,a,b,abs(a-b))
```
Explica dominio de aproximación, qué pasa para k>N. Usa -expm1 para no perder valores diminutos. Ejercicio: 2^128, 1 millón de muestras; interpreta probabilidad como hipótesis independiente uniforme. No convertir directamente en «probabilidad de vulnerabilidad» de una app. Distingue preimagen/segunda preimagen/colisión; no ejecutar enumeración de hash ni intentos sobre tokens. Entrega tabla y explicación.
