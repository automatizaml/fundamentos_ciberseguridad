# 09-F — Combinatoria, binomial y Bayes

[Índice](../README.md) · [Teoría](../06-combinatoria-probabilidad.md) · [Código](../codigo/probabilidad.py)

**Tiempo:** 75–90 min. Casos ficticios sin credenciales, sin consultas reales.
```bash
python3 -B codigo/probabilidad.py
```
Predicción: 1.000.000, 3/8, 271/1000 y 1/6. Para 8 símbolos, 3 posiciones con repetición, sin repetición ordenada y sin orden, calcula 512,336,56. Modela n=6 y p=1/4; prob cero = (3/4)^6=729/4096, al menos1=3367/4096.
```python
from fractions import Fraction as F
from probabilidad import binomial, al_menos_uno, bayes
assert sum(binomial(6,k,F(1,4)) for k in range(7))==1
assert al_menos_uno(6,F(1,4))==F(3367,4096)
print(bayes(F(1,10),F(99,100),F(5,100)))
```
Posterior con prevalencia 10% = 11/16=68,75%. Dibuja matriz de 1000 casos ficticios: 100 incidentes, 99 verdaderos, 45 falsos, 144 alertas. Compara prevalencia1%. Condicionamiento imposible s=0,f=0 → ValueError. Explica por qué no se deduce la probabilidad de incidente real sin estimación válida. Entrega cálculos exactos y supuesto de independencia; no usar para dimensionar ataques.
