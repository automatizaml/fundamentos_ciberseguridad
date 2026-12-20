# D — Identidades clásicas, curvas y polinomios

[Índice](../README.md) · [Referencias](../../../docs/referencias.md)

Modelos con constantes públicas e inseguras; no generar claves, cifrar o firmar datos ni usar parámetros de aula en servicios. Las expresiones se limitan a igualdades y operaciones matemáticas. R112, R115, R116, R125–R129.

Todos los resultados fueron calculados al generar este catálogo con Python 3.12.16. No se utilizan datos personales, claves reales ni servicios externos.

## Identidad modular de juguete

Preparación del intérprete (desde la carpeta del módulo con codigo en PYTHONPATH):

```python
import puente_clasico as j
from math import gcd,lcm
from modular import inverso
```

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `5*11` | `55` | Módulo ficticio RSA. |
| `(5-1)*(11-1)` | `40` | φ. |
| `lcm(5-1,11-1)` | `20` | λ. |
| `gcd(3,40)` | `1` | Coprimalidad. |
| `inverso(3,40)` | `27` | d de juguete conocido. |
| `(3*27)%40` | `1` | Inverso. |
| `(3*27)%20` | `1` | También módulo λ. |
| `pow(7,3,55)` | `13` | Potencia directa. |
| `pow(13,27,55)` | `7` | Identidad inversa. |
| `j.rsa_identidad(7)` | `(13, 7)` | Par de residuos (13,7). |
| `j.rsa_identidad(0)` | `(0, 0)` | Cero. |
| `j.rsa_identidad(1)` | `(1, 1)` | Identidad. |
| `j.rsa_identidad(5)` | `(15, 5)` | No coprimo con módulo, CRT. |
| `j.rsa_identidad(11)` | `(11, 11)` | No coprimo, otro primo. |
| `j.rsa_identidad(54)` | `(54, 54)` | −1 mod55. |
| `j.rsa_identidad(55)` | `ValueError: residuo 0..54` | Fuera del dominio. |
| `all(j.rsa_identidad(m)[1]==m for m in range(55))` | `True` | Constantes de juguete, no seguridad. |
| `pow(5,6,23)` | `8` | DH X. |
| `pow(5,15,23)` | `19` | DH Y. |
| `pow(19,6,23)` | `2` | Igualdad lado A. |
| `pow(8,15,23)` | `2` | Igualdad lado B. |
| `pow(5,6*15,23)` | `2` | Directa, mismos exponentes públicos. |
| `j.dh_identidad()` | `(8, 19, 2, 2)` | Valores comprobados. |

## Curva de juguete

Preparación del intérprete (desde la carpeta del módulo con codigo en PYTHONPATH):

```python
import curva as e
```

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `e.P` | `17` | Característica de campo, p17. |
| `e.A,e.B` | `(2, 2)` | Coeficientes. |
| `(4*e.A**3+27*e.B**2)%e.P` | `4` | No singular. |
| `e.G` | `(5, 1)` | Punto base. |
| `e.valido(e.G)` | `True` | Pertenece. |
| `e.valido((1,1))` | `False` | No pertenece. |
| `e.valido((17,1))` | `False` | Rango no canónico. |
| `e.valido(None)` | `True` | Identidad. |
| `e.opuesto(e.G)` | `(5, 16)` | Inverso aditivo. |
| `e.opuesto(None)` | `None` | Identidad. |
| `e.suma(e.G,None)` | `(5, 1)` | Neutro. |
| `e.suma(None,e.G)` | `(5, 1)` | Neutro otro orden. |
| `e.suma(e.G,e.opuesto(e.G))` | `None` | Infinito. |
| `e.suma(e.G,e.G)` | `(6, 3)` | 2G. |
| `e.suma(e.G,(6,3))` | `(10, 6)` | 3G. |
| `(3*5**2+2)*pow(2,-1,17)%17` | `13` | Pendiente m=13. |
| `(13**2-5-5)%17` | `6` | x de duplicación. |
| `(13*(5-6)-1)%17` | `3` | y de duplicación. |
| `e.escalar(0,e.G)` | `None` | O. |
| `e.escalar(1,e.G)` | `(5, 1)` | G. |
| `e.escalar(2,e.G)` | `(6, 3)` | 2G. |
| `e.escalar(3,e.G)` | `(10, 6)` | 3G. |
| `e.escalar(4,e.G)` | `(3, 1)` | 4G. |
| `e.escalar(5,e.G)` | `(9, 16)` | 5G. |
| `e.escalar(6,e.G)` | `(16, 13)` | 6G. |
| `e.escalar(18,e.G)` | `(5, 16)` | −G. |
| `e.escalar(19,e.G)` | `None` | O. |
| `e.escalar(20,e.G)` | `(5, 1)` | G. |
| `sum(e.valido((x,y)) for x in range(17) for y in range(17))+1` | `19` | 19 puntos contando O. |
| `len({e.escalar(k,e.G) for k in range(19)})` | `19` | cardinalidad órbita. |
| `all(e.valido(e.escalar(k,e.G)) for k in range(19))` | `True` | Cierre. |
| `e.suma((1,1),e.G)` | `ValueError: punto inválido` | Punto inválido. |
| `e.escalar(-1,e.G)` | `ValueError: escalar/punto` | Modelo rechaza k negativo. |
| `e.escalar(10001,e.G)` | `ValueError: escalar/punto` | Límite didáctico. |
| `e.suma(e.escalar(2,e.G),e.escalar(3,e.G))==e.escalar(5,e.G)` | `True` | Homomorfismo escalar. |
| `e.suma(e.G,(6,3))==e.suma((6,3),e.G)` | `True` | Conmutatividad. |

## Anillo y vectores

Preparación del intérprete (desde la carpeta del módulo con codigo en PYTHONPATH):

```python
import polinomios as p
```

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `p.Q,p.N` | `(17, 4)` | Parámetros de juguete. |
| `p.validar((-1,0,17,19))` | `(16, 0, 0, 2)` | Coeficientes canónicos. |
| `p.suma((1,2,3,4),(4,3,2,1))` | `(5, 5, 5, 5)` | Suma por coeficiente. |
| `p.suma((16,1,0,0),(1,-2,0,0))` | `(0, 16, 0, 0)` | Reducción de suma. |
| `p.mul((1,2,0,0),(3,1,0,0))` | `(3, 7, 2, 0)` | Convolución normal. |
| `p.mul((0,0,0,1),(0,1,0,0))` | `(16, 0, 0, 0)` | X^4=−1. |
| `p.mul((0,0,0,1),(0,0,1,0))` | `(0, 16, 0, 0)` | X^5=−X. |
| `p.mul((0,0,0,1),(0,0,0,1))` | `(0, 0, 16, 0)` | X^6=−X². |
| `p.mul((0,1,0,0),(0,0,0,1))` | `(16, 0, 0, 0)` | Conmutativa. |
| `p.mul((1,2,3,4),(1,0,0,0))` | `(1, 2, 3, 4)` | Identidad. |
| `p.mul((1,2,3,4),(0,0,0,0))` | `(0, 0, 0, 0)` | Cero. |
| `p.mul((13,0,1,0),(4,0,1,0))` | `(0, 0, 0, 0)` | Divisores de cero, no campo. |
| `p.mul((1,2,3,4),(7,8,9,10))` | `(13, 7, 6, 12)` | Reducción múltiple. |
| `p.mul((1,2,3,4),(7,8,9,10))==p.mul((7,8,9,10),(1,2,3,4))` | `True` | Conmutativa. |
| `p.mul((1,2,3,4),p.suma((1,1,1,1),(2,3,4,5)))==p.suma(p.mul((1,2,3,4),(1,1,1,1)),p.mul((1,2,3,4),(2,3,4,5)))` | `True` | Distributiva. |
| `p.mul((1,2),(1,0,0,0))` | `ValueError: 4 coeficientes enteros pequeños` | Longitud no válida. |
| `p.validar((1,2,3,10**6+1))` | `ValueError: 4 coeficientes enteros pequeños` | Coeficiente fuera de límite. |
| `p.ruido_demo()[0]` | `(16, 0, 7, 10)` | Ecuación limpia. |
| `p.ruido_demo()[1]` | `(0, 0, 6, 10)` | Ecuación ruidosa. |
| `p.ruido_demo()[2]` | `(1, 0, 16, 0)` | Diferencia modular. |
| `sum(x*y for x,y in zip((4,7),(2,3)))%17` | `12` | Producto escalar claro. |
| `(sum(x*y for x,y in zip((4,7),(2,3)))-1)%17` | `11` | Añadir error conocido −1. |
| `16%17` | `16` | Residuo canónico. |
| `((16+8)%17)-8` | `-1` | Representante centrado −1. |
| `(2*2+1,2*1+3)` | `(5, 5)` | Punto reticular 2b1+b2 en ejemplo. |

**Total: 84 expresiones evaluadas.** Los errores ValueError indicados son casos negativos esperados, no fallos del catálogo.
