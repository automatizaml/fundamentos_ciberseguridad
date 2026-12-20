# 09-B — Congruencias y cuadrados repetidos

[Índice](../README.md) · [Teoría](../02-aritmetica-modular.md) · [Código](../codigo/modular.py)

**Tiempo:** 60–90 min. Sin datos reales.
```bash
python3 -B codigo/modular.py
```
Resultado 7^13 mod19=7. Completa tabla r,a,e por iteración como lección. Para 5^11 mod17 calcula con cuadrados repetidos, compara con pow. En sesión Python con codigo en ruta:
```python
from modular import potencia
for a in (-13,2,5,7):
    for e in (0,1,2,11,13):
        assert potencia(a,e,17)==pow(a,e,17)
print(potencia(5,11,17))
```
Resultado 11. Comprueba -7%5 y -7//5; explica división euclídea. Muestra 3·1 y 3·5 congruentes mod12 pese a residuos distintos. Predice excepción para m=1 y e negativo. Escribe una variante instrumentada de copia que devuelva lista de estados para exponente fijo pequeño, no medir tiempo de claves. Explica invariante y número de pasos. El algoritmo tiene ramas por bit, no es constante en tiempo. Entrega tablas, código adicional y justificación. Recuperación: descartar copia.
