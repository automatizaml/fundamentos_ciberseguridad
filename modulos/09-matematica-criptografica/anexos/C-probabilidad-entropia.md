# C — Combinatoria, probabilidad, entropía, azar y colisiones

[Índice](../README.md) · [Referencias](../../../docs/referencias.md)

Resultados de modelos matemáticos especificados, no estimaciones de seguridad de sistemas concretos. No analizar credenciales, claves o muestras de fuentes reales. Las expresiones no ejecutan ataques ni tráfico. R118–R125.

Todos los resultados fueron calculados al generar este catálogo con Python 3.12.16. No se utilizan datos personales, claves reales ni servicios externos.

## Conteo y probabilidad exacta

Preparación del intérprete (desde la carpeta del módulo con codigo en PYTHONPATH):

```python
import math
from fractions import Fraction as F
import probabilidad as p
```

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `p.espacio(2,8)` | `256` | Universo de 8 bits. |
| `p.espacio(10,6)` | `1000000` | Código ideal uniforme con ceros iniciales. |
| `p.espacio(16,4)` | `65536` | Cuatro dígitos hex. |
| `p.espacio(8,3)` | `512` | Con repetición. |
| `math.perm(8,3)` | `336` | Sin repetición y con orden. |
| `math.comb(8,3)` | `56` | Sin orden. |
| `math.factorial(5)` | `120` | Permutaciones de 5 elementos. |
| `math.comb(4,2)` | `6` | Coeficiente binomial. |
| `math.comb(6,0)` | `1` | Evento de cero éxitos, una combinación. |
| `F(1,p.espacio(10,6))` | `Fraction(1, 1000000)` | Probabilidad base de un resultado ideal. |
| `F(1,8)+F(1,4)-F(1,8)` | `Fraction(1, 4)` | Unión ejemplo con intersección. |
| `p.binomial(4,0,F(1,2))` | `Fraction(1, 16)` | Cero éxitos. |
| `p.binomial(4,1,F(1,2))` | `Fraction(1, 4)` | Un éxito. |
| `p.binomial(4,2,F(1,2))` | `Fraction(3, 8)` | Dos. |
| `p.binomial(4,3,F(1,2))` | `Fraction(1, 4)` | Tres. |
| `p.binomial(4,4,F(1,2))` | `Fraction(1, 16)` | Cuatro. |
| `sum(p.binomial(4,k,F(1,2)) for k in range(5))` | `Fraction(1, 1)` | Masa total. |
| `p.binomial(6,0,F(1,4))` | `Fraction(729, 4096)` | Complemento. |
| `p.al_menos_uno(6,F(1,4))` | `Fraction(3367, 4096)` | Al menos uno. |
| `p.al_menos_uno(3,F(1,10))` | `Fraction(271, 1000)` | 271/1000. |
| `p.al_menos_uno(0,F(1,10))` | `Fraction(0, 1)` | Cero ensayos. |
| `p.al_menos_uno(3,0)` | `Fraction(0, 1)` | Evento imposible. |
| `p.al_menos_uno(3,1)` | `Fraction(1, 1)` | Evento seguro. |
| `p.binomial(4,0,0)` | `Fraction(1, 1)` | Frontera p=0. |
| `p.binomial(4,4,1)` | `Fraction(1, 1)` | Frontera p=1. |
| `p.binomial(4,5,F(1,2))` | `ValueError: límite didáctico` | k>n inválido. |
| `p.binomial(4,1,F(6,5))` | `ValueError: probabilidad racional` | p inválida. |
| `p.al_menos_uno(3,0.1)` | `ValueError: probabilidad racional` | Modelo exige racional exacto. |
| `p.bayes(F(1,100),F(99,100),F(5,100))` | `Fraction(1, 6)` | Prevalencia 1%. |
| `p.bayes(F(1,10),F(99,100),F(5,100))` | `Fraction(11, 16)` | Prevalencia 10%. |
| `p.bayes(F(1,100),1,0)` | `Fraction(1, 1)` | Detector ideal positivo. |
| `p.bayes(F(1,2),0,0)` | `ValueError: evento condicionante imposible` | Condicionante imposible. |
| `F(99,99+495)` | `Fraction(1, 6)` | Precisión de ejemplo de 10000. |
| `F(99,99+45)` | `Fraction(11, 16)` | Precisión de ejemplo de 1000. |
| `F(99,100)` | `Fraction(99, 100)` | Sensibilidad, no precisión. |
| `F(95,100)` | `Fraction(19, 20)` | Especificidad, no precisión. |

## Entropía y conteos

Preparación del intérprete (desde la carpeta del módulo con codigo en PYTHONPATH):

```python
import entropia as e
import math
from fractions import Fraction as F
```

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `e.validar([7,1,1,1])` | `(Fraction(7, 10), Fraction(1, 10), Fraction(1, 10), Fraction(1, 10))` | Distribución exacta. |
| `e.medidas([1,1])["shannon"]` | `1` | Moneda uniforme. |
| `e.medidas([1,1,1,1])["shannon"]` | `2` | Cuatro equiprobables. |
| `e.medidas([1,1,1,1])["min"]` | `2` | Min-entropía uniforme. |
| `e.medidas([7,1,1,1])["shannon"]` | `1.35677964945` | Shannon con sesgo. |
| `e.medidas([7,1,1,1])["min"]` | `0.51457317283` | Min-entropía con sesgo. |
| `e.medidas([7,1,1,1])["pmax"]` | `Fraction(7, 10)` | Mayor probabilidad. |
| `e.medidas([1,1,2])["shannon"]` | `1.5` | Distribución 1/4,1/4,1/2. |
| `e.medidas([1,1,2])["min"]` | `1` | Máximo 1/2. |
| `e.medidas([1,0,0])["shannon"]` | `0` | Determinista. |
| `e.medidas([1,0,0])["min"]` | `-0` | Sin incertidumbre. |
| `e.medidas([1]*16)["shannon"]` | `4` | Uniforme de 16. |
| `e.medidas([1]*256)["min"]` | `8` | Uniforme de 256. |
| `e.medidas([9,1])["min"]` | `0.152003093445` | Fuente binaria sesgada. |
| `e.medidas([70,10,10,10])==e.medidas([7,1,1,1])` | `True` | Normalización por pesos. |
| `e.empirica(b"ABABABAB")["shannon"]` | `1` | Marginal, no predictibilidad. |
| `e.empirica(b"AAAABBBB")["shannon"]` | `1` | Mismo histograma. |
| `e.empirica(b"AAAAAAAA")["min"]` | `-0` | Muestra de un símbolo. |
| `e.empirica(bytes(range(16)))["min"]` | `4` | Histograma pequeño uniforme. |
| `e.empirica(b"")` | `ValueError: muestra` | Rechaza muestra vacía. |
| `e.medidas([1,-1])` | `ValueError: pesos enteros no negativos` | Peso inválido. |
| `e.medidas([0,0])` | `ValueError: pesos enteros no negativos` | Masa cero. |
| `-math.log2(.7)` | `0.51457317283` | Información del resultado más probable. |
| `math.log2(4)` | `2` | Máximo para universo 4. |
| `math.log2(10**6)` | `19.9315685693` | Solo espacio uniforme ideal, no contraseña real. |
| `e.medidas([1,1,0,0])["shannon"]` | `1` | Distribución conjunta Y=X. |
| `e.medidas([1,1,1,1])["shannon"]` | `2` | X,Y independientes uniformes. |

## Sesgo modular y API de azar

Preparación del intérprete (desde la carpeta del módulo con codigo en PYTHONPATH):

```python
import azar as a
from fractions import Fraction as F
```

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `a.conteos(3,6)[0]` | `{0: 2, 1: 2, 2: 1, 3: 1, 4: 1, 5: 1}` | Conteos reducción sesgada. |
| `a.conteos(3,6)[1]` | `{0: 1, 1: 1, 2: 1, 3: 1, 4: 1, 5: 1}` | Conteos de aceptados. |
| `a.conteos(3,6)[2]` | `2` | Casos descartados. |
| `a.conteos(4,10)[0]` | `{0: 2, 1: 2, 2: 2, 3: 2, 4: 2, 5: 2, 6: 1, 7: 1, 8: 1, 9: 1}` | U16,N10 sesgo. |
| `a.conteos(4,10)[1]` | `{0: 1, 1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1, 8: 1, 9: 1}` | U16,N10 aceptados. |
| `a.conteos(4,10)[2]` | `6` | U16,N10 descartados. |
| `a.conteos(8,10)[2]` | `6` | Seis descartados. |
| `min(a.conteos(8,10)[1].values())` | `25` | 25 por residuo aceptado. |
| `max(a.conteos(8,10)[0].values())` | `26` | 26 al usar módulo directo. |
| `min(a.conteos(8,10)[0].values())` | `25` | 25 módulo directo. |
| `a.conteos(8,16)[2]` | `0` | Sin descarte al dividir. |
| `a.conteos(3,1)[1]` | `{0: 8}` | Único resultado. |
| `a.conteos(3,9)` | `ValueError: universo` | Destino fuera del universo. |
| `a.conteos(13,3)` | `ValueError: universo` | Límite didáctico. |
| `F(6,8)` | `Fraction(3, 4)` | Aceptación 3 bits→6. |
| `1/F(6,8)` | `Fraction(4, 3)` | Extracciones esperadas. |
| `F(10,16)` | `Fraction(5, 8)` | Aceptación 4 bits→10. |
| `1/F(10,16)` | `Fraction(8, 5)` | Extracciones esperadas. |
| `F(250,256)` | `Fraction(125, 128)` | Aceptación 8 bits→10. |
| `a.simulacion(42)==a.simulacion(42)` | `True` | Semilla de simulación fija. |
| `len(a.simulacion(42,10))` | `10` | Cantidad de extracciones. |
| `all(0<=x<6 for x in a.simulacion(42,10))` | `True` | Rango de simulación. |
| `a.api_sistema()` | `(16, True)` | Solo tamaño y rango, no imprime bytes ni certifica entropía. |
| `a.simulacion(42,101)` | `ValueError: simulación` | Límite de muestra ilustrativa. |

## Colisión exacta y aproximada

Preparación del intérprete (desde la carpeta del módulo con codigo en PYTHONPATH):

```python
import colisiones as c
import math
from fractions import Fraction as F
```

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `c.exacta(8,2)` | `Fraction(1, 8)` | Dos extracciones. |
| `c.exacta(8,3)` | `Fraction(11, 32)` | Tres extracciones. |
| `c.exacta(16,3)` | `Fraction(23, 128)` | Caso de laboratorio. |
| `c.exacta(365,0)` | `Fraction(0, 1)` | Cero muestras. |
| `c.exacta(365,1)` | `Fraction(0, 1)` | Una muestra. |
| `float(c.exacta(365,22))` | `0.475695307663` | Antes de 23 días. |
| `float(c.exacta(365,23))` | `0.507297234324` | Paradoja cumpleaños. |
| `float(c.exacta(365,24))` | `0.538344257915` | Crecimiento. |
| `c.exacta(4,5)` | `Fraction(1, 1)` | Principio del palomar. |
| `float(c.exacta(65536,100))` | `0.0727844905189` | Exacta para universo de 16 bits. |
| `c.aproximada(16,100)` | `0.0727490201252` | Aproximación correspondiente. |
| `c.aproximada(32,1000)` | `0.000116292144049` | Espacio b32. |
| `c.aproximada(32,10000)` | `0.0115728810571` | Diez mil. |
| `c.aproximada(64,1000000)` | `2.71050268397e-08` | Un millón. |
| `c.aproximada(128,1000000)` | `1.46936646916e-27` | Espacio b128. |
| `c.aproximada(256,2)` | `8.63616855509e-78` | Probabilidad diminuta no cero. |
| `1-math.exp(-2**(-256))` | `0` | Pérdida de precisión con fórmula ingenua. |
| `-math.expm1(-2**(-256))` | `8.63616855509e-78` | Estabilidad cuando λ pequeño. |
| `math.sqrt(2*365*math.log(2))` | `22.4943868956` | Umbral cumpleaños aproximado. |
| `math.sqrt(2*2**32*math.log(2))` | `77162.7432356` | Umbral de modelo b32. |
| `c.exponente_espacio(1024)` | `10` | log2 del universo. |
| `c.exponente_espacio(10**6)` | `19.9315685693` | No equivale a fuerza de contraseña humana. |
| `c.exacta(0,5)` | `ValueError: universo o muestra` | Universo inválido. |
| `c.exacta(10,1001)` | `ValueError: universo o muestra` | Límite de cálculo exacto. |

**Total: 111 expresiones evaluadas.** Los errores ValueError indicados son casos negativos esperados, no fallos del catálogo.
