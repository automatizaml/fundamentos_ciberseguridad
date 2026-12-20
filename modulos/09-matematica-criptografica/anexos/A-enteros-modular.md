# A — Representación, aritmética modular, Euclides y CRT

[Índice](../README.md) · [Referencias](../../../docs/referencias.md)

Referencia de expresiones exactas sobre enteros sintéticos. Para scripts, ejecutar python3 -B desde módulo. En PowerShell usar $env:PYTHONPATH='codigo' en sesión de laboratorio; en Bash/macOS PYTHONPATH=codigo python3. Los imports siguientes no necesitan paquetes externos. R112, R113.

Todos los resultados fueron calculados al generar este catálogo con Python 3.12.16. No se utilizan datos personales, claves reales ni servicios externos.

## Representación y medidas

Preparación del intérprete (desde la carpeta del módulo con codigo en PYTHONPATH):

```python
import bits as b
import math
from fractions import Fraction as F
```

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `bin(0x91)` | `'0b10010001'` | Notación binaria de entero. |
| `format(0x91,"08b")` | `'10010001'` | Palabra de ancho8. |
| `format(0x91,"02x")` | `'91'` | Dos hex. |
| `format(1,"016b")` | `'0000000000000001'` | Ceros iniciales añadidos. |
| `int("101101",2)` | `45` | Binario a entero. |
| `int("abcd",16)` | `43981` | Hex a entero. |
| `(255).bit_length()` | `8` | Bits necesarios. |
| `(256).bit_length()` | `9` | Nuevo bit al cruzar potencia de 2. |
| `(0).bit_length()` | `0` | Cero según Python. |
| `(0b101101).bit_count()` | `4` | Número de unos, no entropía. |
| `len(bytes.fromhex("0012ab"))` | `3` | Octetos, no longitud secreta. |
| `bytes.fromhex("0012ab").hex()` | `'0012ab'` | Conversión reversible. |
| `b.empaquetar(4660,2).hex()` | `'1234'` | Big endian. |
| `b.empaquetar(4660,2,"little").hex()` | `'3412'` | Little endian. |
| `b.empaquetar(1,4).hex()` | `'00000001'` | Longitud fija. |
| `b.desempaquetar(bytes.fromhex("1234"))` | `4660` | Big endian. |
| `b.desempaquetar(bytes.fromhex("1234"),"little")` | `13330` | Mismos bytes, distinta interpretación. |
| `b.empaquetar(256,1)` | `ValueError: entero, ancho o endian` | No trunca desborde. |
| `b.empaquetar(-1,1)` | `ValueError: entero, ancho o endian` | Modelo unsigned. |
| `b.desempaquetar(b"")` | `ValueError: octetos` | Rechaza vacío. |
| `2**8-1` | `255` | Mayor unsigned de octeto. |
| `2**16-1` | `65535` | Mayor unsigned de palabra 16. |
| `2**32` | `4294967296` | Cardinalidad de palabras 32. |
| `2**128` | `340282366920938463463374607431768211456` | Cardinalidad (no garantía de fuerza). |
| `"é".encode("utf-8").hex()` | `'c3a9'` | UTF-8 forma precompuesta. |
| `"e\u0301".encode("utf-8").hex()` | `'65cc81'` | Forma descompuesta; bytes diferentes. |
| `b"A\n".hex()` | `'410a'` | LF. |
| `b"A\r\n".hex()` | `'410d0a'` | CRLF. |
| `math.log2(256)` | `8` | Log base2 tamaño ideal. |
| `F("0.1")` | `Fraction(1, 10)` | Fracción decimal exacta. |
| `F(0.1)` | `Fraction(3602879701896397, 36028797018963968)` | Representación binaria de float convertida exactamente. |

## Operaciones a nivel de bits

Preparación del intérprete (desde la carpeta del módulo con codigo en PYTHONPATH):

```python
import bits as b
```

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `0xa5 ^ 0x3c` | `153` | XOR. |
| `hex(0x57 ^ 0x83)` | `'0xd4'` | XOR suma en F2 por coeficiente. |
| `hex(0xa5 & 0x3c)` | `'0x24'` | AND. |
| `hex(0xa5 \| 0x3c)` | `'0xbd'` | OR. |
| `hex((~0xa5)&0xff)` | `'0x5a'` | NOT en ancho 8. |
| `hex(0x91<<1)` | `'0x122'` | Desplazamiento Python sin máscara. |
| `hex((0x91<<1)&0xff)` | `'0x22'` | Desplazamiento truncado a 8. |
| `hex(0x91>>1)` | `'0x48'` | Desplazamiento derecho. |
| `hex(b.rotar_izq(0x91,1))` | `'0x23'` | Rotación, conserva bit alto. |
| `hex(b.rotar_izq(0x91,2))` | `'0x46'` | Rotación por dos. |
| `hex(b.rotar_izq(0x91,8))` | `'0x91'` | Ciclo completo. |
| `hex(b.rotar_izq(0x91,9))` | `'0x23'` | Reducción k mod ancho. |
| `b.xor(bytes.fromhex("a5"),bytes.fromhex("3c")).hex()` | `'99'` | XOR de bytes. |
| `b.xor(b"ABC",b"XYZ").hex()` | `'191b19'` | XOR sobre datos de aula. |
| `b.xor(b.xor(b"ABC",b"XYZ"),b"XYZ")` | `b'ABC'` | Involución. |
| `b.xor(b"A",b"AB")` | `ValueError: longitud` | Longitud incompatible. |
| `b.rotar_izq(256,1)` | `ValueError: palabra` | Ancho insuficiente. |
| `(1<<8)-1` | `255` | Máscara 8. |
| `(1<<16)-1` | `65535` | Máscara 16. |
| `((0x12<<8)\|0x34)` | `4660` | Composición de octetos. |
| `(0x1234>>8)&0xff` | `18` | Octeto alto. |
| `0x1234&0xff` | `52` | Octeto bajo. |

## Congruencias y potencia

Preparación del intérprete (desde la carpeta del módulo con codigo en PYTHONPATH):

```python
import modular as m
import math
```

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `divmod(17,5)` | `(3, 2)` | Cociente y resto. |
| `divmod(-7,5)` | `(-2, 3)` | Módulo positivo, resto canónico. |
| `(-13)%7` | `1` | Representante 1. |
| `17%5==2%5` | `True` | Congruencia. |
| `(17+22)%7` | `4` | Suma modular. |
| `(17*22)%7` | `3` | Producto modular. |
| `((17%7)*(22%7))%7` | `3` | Reducir antes da lo mismo. |
| `(4*3)%12` | `0` | Divisor de cero. |
| `(3*1)%12==(3*5)%12` | `True` | No cancelación. |
| `pow(7,13,19)` | `7` | Potencia modular estándar. |
| `m.potencia(7,13,19)` | `7` | Cuadrados repetidos. |
| `m.potencia(5,11,17)` | `11` | Segundo vector. |
| `m.potencia(-7,13,19)` | `12` | Base negativa normalizada. |
| `m.potencia(0,0,19)` | `1` | Convención producto vacío. |
| `m.potencia(11,0,5)` | `1` | Identidad. |
| `m.potencia(5,1,17)` | `5` | Base reducida. |
| `m.potencia(5,2,17)` | `8` | Cuadrado. |
| `m.potencia(5,4,17)` | `13` | Cuadrado de cuadrado. |
| `m.potencia(5,8,17)` | `16` | Base de recombinación. |
| `m.potencia(2,100,17)` | `16` | Exponente mayor, residuo pequeño. |
| `m.potencia(2,-1,7)` | `ValueError: exponente` | Modelo rechaza exponentes negativos. |
| `m.potencia(2,3,1)` | `ValueError: entrada fuera de límites didácticos` | Módulo excluido. |
| `math.gcd(17,19)` | `1` | Coprimos. |
| `math.gcd(6,15)` | `3` | No coprimos. |
| `math.lcm(12,18)` | `36` | Mínimo común múltiplo. |

## Euclides, inverso y CRT

Preparación del intérprete (desde la carpeta del módulo con codigo en PYTHONPATH):

```python
import modular as m
from math import gcd,lcm
```

| Expresión | Resultado esperado | Interpretación |
|---|---|---|
| `m.egcd(240,46)` | `(2, -9, 47)` | MCD y coeficientes. |
| `240*(-9)+46*47` | `2` | Bézout. |
| `m.egcd(99,78)` | `(3, -11, 14)` | Nuevo caso. |
| `m.egcd(-7,19)` | `(1, 8, 3)` | Signos. |
| `m.egcd(0,5)` | `(5, 0, 1)` | Frontera. |
| `m.egcd(0,0)` | `ValueError: enteros` | Excluido. |
| `m.inverso(17,3120)` | `2753` | Inverso canónico. |
| `pow(17,-1,3120)` | `2753` | Verificación estándar. |
| `(17*2753)%3120` | `1` | Identidad. |
| `m.inverso(3,5)` | `2` | CRT básico. |
| `m.inverso(-3,11)` | `7` | Base negativa. |
| `m.inverso(7,19)` | `11` | Inverso de práctica. |
| `m.inverso(1,17)` | `1` | Identidad. |
| `m.inverso(16,17)` | `16` | Inverso de −1. |
| `m.inverso(6,15)` | `ValueError: no existe inverso` | No inverso. |
| `m.inverso(0,17)` | `ValueError: no existe inverso` | Cero sin inverso. |
| `m.crt(2,3,3,5)` | `(8, 15)` | 8 módulo 15. |
| `m.crt(3,7,6,11)` | `(17, 77)` | 17 módulo 77. |
| `m.crt(-1,5,0,7)` | `(14, 35)` | Residuos negativos. |
| `m.crt(0,3,0,5)` | `(0, 15)` | Solución cero. |
| `m.crt(1,6,3,9)` | `ValueError: módulos coprimos, producto acotado` | No coprimos. |
| `(8%3,8%5)` | `(2, 3)` | Verificar CRT. |
| `(23%3,23%5)` | `(2, 3)` | Otra solución de clase. |
| `gcd(7,11)` | `1` | Módulos coprimos. |
| `lcm(4,6)` | `12` | Generalización con módulo MCM (no implementada). |

**Total: 103 expresiones evaluadas.** Los errores ValueError indicados son casos negativos esperados, no fallos del catálogo.
