# 09-K — Aritmética de curva elíptica de juguete

[Índice](../README.md) · [Teoría](../11-curvas-elipticas.md) · [Código](../codigo/curva.py)

**Tiempo:** 90–120 min. F_17, parámetros fijos, no claves ni ECC real.
```bash
python3 -B codigo/curva.py
```
G=(5,1), 2G=(6,3), 3G=(10,6), 19G=None. Comprueba no singularidad, ecuación y opuesto. Calcula las pendientes 13 y 2 en los dos pasos, interpreta división modular. Enumera solo 17² pares de coeficientes para contar puntos matemáticos del juguete (no logaritmos discretos de claves):
```python
from curva import valido, suma, opuesto, escalar, G
puntos=[(x,y) for x in range(17) for y in range(17) if valido((x,y))]
assert len(puntos)+1==19
assert suma(G,opuesto(G)) is None
assert escalar(19,G) is None
assert {escalar(k,G) for k in range(19)}==set(puntos)|{None}
```
Prueba punto (1,1) rechazado; duplicación e identidad. Dibuja tabla de puntos o cuadrícula de 17×17 (no unir puntos como curva real). Explica diferencia p, orden, cofactor. En prueba exhaustiva del grupo pequeño, verificar asociatividad; no prueba seguridad general. Evidencia fórmula manual, representación de conjunto y limitaciones. No seleccionar curvas propias ni generar pares.
