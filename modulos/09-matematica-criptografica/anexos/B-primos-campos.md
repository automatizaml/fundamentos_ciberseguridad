# B — Primos, grupos y campos finitos

[Índice](../README.md) · [Referencias](../../../docs/referencias.md)

Ejemplos didácticos con números pequeños/validación acotada. No usar para generación de claves o cifrado ni para analizar claves reales. R112, R114–R117.

Todos los resultados fueron calculados al generar este catálogo con Python 3.12.16. No se utilizan datos personales, claves reales ni servicios externos.

## División y pruebas de primalidad

Preparación del intérprete (desde la carpeta del módulo con codigo en PYTHONPATH):

```python
import primos as p
import math
```

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `math.isqrt(97)` | `9` | Cota exacta de divisiones. |
| `math.isqrt(49)` | `7` | Cota incluye cuadrado perfecto. |
| `math.isqrt(2**32-1)` | `65535` | Raíz exacta del límite. |
| `p.por_division(0)` | `False` | No primo. |
| `p.por_division(1)` | `False` | No primo. |
| `p.por_division(2)` | `True` | Primo par. |
| `p.por_division(3)` | `True` | Primo impar. |
| `p.por_division(49)` | `False` | Compuesto cuadrado. |
| `p.por_division(97)` | `True` | Primo. |
| `p.por_division(121)` | `False` | Compuesto. |
| `p.por_division(341)` | `False` | 11·31, compuesto. |
| `p.por_division(561)` | `False` | Carmichael compuesto. |
| `pow(2,340,341)` | `1` | Pasa Fermat base2. |
| `pow(2,560,561)` | `1` | Pasa Fermat base2. |
| `math.gcd(2,561)` | `1` | Coprimo. |
| `divmod(96,32)` | `(3, 0)` | 97−1=32·3. |
| `pow(2,5,21)` | `11` | x inicial de prueba. |
| `pow(11,2,21)` | `16` | Cuadrado no es −1. |
| `p.pasa_base(21,2)` | `False` | Testigo de compuesto. |
| `p.pasa_base(17,3)` | `True` | Pasa base. |
| `p.pasa_base(2047,2)` | `True` | Pseudoprimo fuerte base2. |
| `p.pasa_base(2047,3)` | `False` | Otra base detecta compuesto. |
| `p.es_primo(2047)` | `False` | Conjunto determinista acotado. |
| `p.es_primo(65537)` | `True` | Primo. |
| `p.es_primo(65536)` | `False` | Par compuesto. |
| `p.es_primo(4294967291)` | `True` | Dentro de intervalo. |
| `p.es_primo(2**32-1)` | `False` | Dentro, compuesto. |
| `p.es_primo(2**32)` | `ValueError: n fuera de rango` | Fuera del rango. |
| `p.pasa_base(17,1)` | `ValueError: n impar >=5, base válida` | Base inválida. |
| `p.pasa_base(17,16)` | `ValueError: n impar >=5, base válida` | Base inválida. |
| `p.pasa_base(18,2)` | `ValueError: n impar >=5, base válida` | Candidato par rechazado. |
| `all(p.es_primo(n)==p.por_division(n) for n in range(1000))` | `True` | Consistencia en intervalo. |
| `sum(p.es_primo(n) for n in range(100))` | `25` | Número de primos menores a 100. |

## Unidades y orden

Preparación del intérprete (desde la carpeta del módulo con codigo en PYTHONPATH):

```python
import grupos as g
from math import gcd
```

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `g.unidades(8)` | `(1, 3, 5, 7)` | Grupo de unidades compuesto. |
| `g.unidades(15)` | `(1, 2, 4, 7, 8, 11, 13, 14)` | Ocho unidades. |
| `g.unidades(17)` | `(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16)` | Dieciséis unidades. |
| `len(g.unidades(15))` | `8` | φ(15). |
| `len(g.unidades(17))` | `16` | φ(17). |
| `len(g.unidades(55))` | `40` | φ(55). |
| `g.orbita(4,17)` | `(1, 4, 16, 13)` | Subgrupo de orden4. |
| `g.orbita(3,8)` | `(1, 3)` | Orden2. |
| `g.orbita(2,15)` | `(1, 2, 4, 8)` | Orden4. |
| `g.orden(1,17)` | `1` | Identidad. |
| `g.orden(3,17)` | `16` | Generador. |
| `g.orden(4,17)` | `4` | No generador. |
| `g.orden(16,17)` | `2` | −1, orden2. |
| `g.orden(3,15)` | `ValueError: no es unidad` | No unidad. |
| `g.orden(0,17)` | `ValueError: no es unidad` | Cero no unidad. |
| `g.generadores(8)` | `()` | No cíclico. |
| `g.generadores(15)` | `()` | No cíclico. |
| `g.generadores(17)` | `(3, 5, 6, 7, 10, 11, 12, 14)` | Generadores de grupo primo. |
| `g.generadores(7)` | `(3, 5)` | Grupo de orden6. |
| `g.generadores(2)` | `(1,)` | Grupo trivial multiplicativo. |
| `g.unidades(252)` | `ValueError: módulo pequeño` | Supera límite didáctico. |
| `[(a,g.orden(a,15)) for a in g.unidades(15)]` | `[(1, 1), (2, 4), (4, 2), (7, 4), (8, 4), (11, 2), (13, 4), (14, 2)]` | Tabla de órdenes. |
| `all(len(g.unidades(15))%g.orden(a,15)==0 for a in g.unidades(15))` | `True` | Lagrange. |
| `pow(2,len(g.unidades(15)),15)` | `1` | Euler. |
| `pow(3,16,17)` | `1` | Fermat. |
| `pow(3,8,17)` | `16` | Elemento de orden2 como potencia. |
| `gcd(3,15)` | `3` | Excluye de grupo. |
| `(5-1)*(11-1)` | `40` | φ(pq) con primos distintos. |

## Operaciones de campo finito

Preparación del intérprete (desde la carpeta del módulo con codigo en PYTHONPATH):

```python
import gf256 as gf
```

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `hex(gf.suma(0x57,0x83))` | `'0xd4'` | Suma polinómica. |
| `hex(gf.suma(0xff,0xff))` | `'0x0'` | Característica 2. |
| `hex(gf.mul(0x57,0x83))` | `'0xc1'` | Vector conocido. |
| `hex(gf.mul(0x80,2))` | `'0x1b'` | Reducción por 0x11b. |
| `hex((0x80*2)%256)` | `'0x0'` | Enteros mod256: resultado distinto. |
| `hex(gf.mul(0x57,2))` | `'0xae'` | Multiplicar por X. |
| `hex(gf.mul(0xae,2))` | `'0x47'` | Reducción de X^8. |
| `hex(gf.mul(0x47,2))` | `'0x8e'` | Tercer paso. |
| `hex(gf.mul(0x8e,2))` | `'0x7'` | Cuarto paso. |
| `hex(gf.mul(0x07,2))` | `'0xe'` | Quinto. |
| `hex(gf.mul(0x0e,2))` | `'0x1c'` | Sexto. |
| `hex(gf.mul(0x1c,2))` | `'0x38'` | Séptimo. |
| `hex(0x57 ^ 0xae ^ 0x38)` | `'0xc1'` | Recomponer producto. |
| `hex(gf.mul(0x53,0xca))` | `'0x1'` | Identidad de inverso. |
| `hex(gf.inverso(0x53))` | `'0xca'` | Inverso. |
| `hex(gf.inverso(1))` | `'0x1'` | Identidad. |
| `hex(gf.inverso(2))` | `'0x8d'` | Inverso de X. |
| `gf.mul(0xff,0)` | `0` | Cero. |
| `gf.mul(0xff,1)` | `255` | Neutro. |
| `gf.potencia(0,0)` | `1` | Producto vacío. |
| `gf.potencia(0x53,255)` | `1` | Orden de grupo divide 255. |
| `gf.potencia(0x53,254)==gf.inverso(0x53)` | `True` | Fermat en campo finito. |
| `gf.mul(1,256)` | `ValueError: octeto` | Entrada fuera del campo. |
| `gf.inverso(0)` | `ValueError: cero sin inverso` | No inverso. |
| `gf.potencia(2,-1)` | `ValueError: exponente` | Exponente excluido. |
| `all(gf.mul(x,gf.inverso(x))==1 for x in range(1,256))` | `True` | Todos los inversos en campo. |
| `gf.mul(3,gf.suma(7,9))==gf.suma(gf.mul(3,7),gf.mul(3,9))` | `True` | Distributividad. |
| `gf.mul(0x57,0x83)==gf.mul(0x83,0x57)` | `True` | Conmutatividad. |

**Total: 89 expresiones evaluadas.** Los errores ValueError indicados son casos negativos esperados, no fallos del catálogo.
