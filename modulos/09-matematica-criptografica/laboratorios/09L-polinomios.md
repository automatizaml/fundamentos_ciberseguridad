# 09-L — Polinomios, ruido y preparación para ML-KEM

[Índice](../README.md) · [Teoría](../12-postcuantica.md) · [Código](../codigo/polinomios.py)

**Tiempo:** 90–120 min. Aritmética offline, no criptografía postcuántica implementada.
```bash
python3 -B codigo/polinomios.py
```
X^4→(16,0,0,0); producto→(3,7,2,0); ruido→limpio (16,0,7,10), observado (0,0,6,10), diferencia (1,0,16,0). Calcula multiplicación con convolución y wrap de signo. Para X³·X³=X⁶≡−X², coeficientes (0,0,16,0). 
```python
from polinomios import mul, suma, ruido_demo
assert mul((0,0,0,1),(0,0,0,1))==(0,0,16,0)
assert mul((13,0,1,0),(4,0,1,0))==(0,0,0,0)
limpio,observado,dif=ruido_demo()
assert suma(limpio,(1,0,-1,0))==observado
assert dif==(1,0,16,0)
```
Los factores no cero del segundo assert prueban que este cociente no es campo. Compara Z_17[X]/(X⁴+1) y GF(256) en característica y grado. Explica problema LWE mediante producto escalar a=(4,7),s=(2,3),e=−1 públicos, b=11. No resolver incógnita ni estimar seguridad a partir del juguete. Escribe matriz conceptual para SAD: activo, algoritmo/biblioteca a inventariar, propósito, vida útil, migración futura a estándares, prueba de compatibilidad pendiente. No inspeccionar ni migrar servidor real. Entrega cálculos y diferencias con FIPS203; no implementar KEM.
