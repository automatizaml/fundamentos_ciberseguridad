# Lección 2.2 — Bits, bytes, números y formatos

[Anterior](01-arquitectura.md) · [Inicio](README.md) · [Siguiente](03-cpu-ejecucion.md)

## 1. Representación de información

Un bit representa una alternativa binaria. Un byte, en los sistemas y formatos que estudiaremos, tiene ocho bits. Con n bits pueden representarse 2^n configuraciones distintas. La interpretación depende del formato acordado: esos bits pueden ser un número, parte de un texto, una instrucción o un bloque cifrado.

| Decimal | Binario (8 bits) | Hexadecimal |
|---:|---|---|
| 0 | 00000000 | 00 |
| 1 | 00000001 | 01 |
| 13 | 00001101 | 0D |
| 127 | 01111111 | 7F |
| 255 | 11111111 | FF |

Cada posición del número binario sin signo tiene peso 2^i. En 00001101, los pesos presentes son 8 + 4 + 1 = 13. Cada dígito hexadecimal equivale a cuatro bits, lo que facilita interpretar volcados y documentos de protocolo.

Un valor de 32 bits sin signo ofrece 4.294.967.296 estados: de 0 hasta 4.294.967.295. Para enteros con signo en complemento a dos, los mismos 32 bits suelen representar desde −2.147.483.648 hasta 2.147.483.647. Por ejemplo, en ocho bits, 11111111 es 255 sin signo y −1 en complemento a dos. El bit alto no cambia por cambiar la interpretación.

## 2. Tamaño, desbordamiento y lenguajes

En una suma de 8 bits sin signo, 255 + 1 produce matemáticamente 256, que no cabe en el espacio de ocho bits. Una aritmética modular de ocho bits reduce el resultado módulo 256 y produce 0. La CPU puede registrar indicadores de acarreo y, según instrucción, desbordamiento con signo.

En C, las reglas para enteros sin signo y con signo son diferentes; las operaciones de enteros sin signo se comportan modularmente según su tipo, mientras el desbordamiento aritmético de enteros con signo no debe tratarse como un comportamiento modular garantizado. Python usa enteros de precisión arbitraria en su tipo int, con límites prácticos de memoria, así que Python no reproduce automáticamente el comportamiento de un registro de ocho bits. El ejercicio usa una máscara explícita para simularlo.

Desde seguridad importan longitud y rango. Si una longitud de archivo se decodifica en un tipo demasiado pequeño, puede convertirse en un valor inesperado. Una validación correcta comprueba primero límites y solo después reserva memoria o interpreta elementos. Nunca se debe confundir una longitud indicada en los datos con la cantidad real de bytes disponibles.

## 3. Orden de bytes (endianness)

Los números multibyte pueden almacenarse en distinto orden. Para el valor 0x12345678:

| Dirección relativa | +0 | +1 | +2 | +3 |
|---|---|---|---|---|
| Big endian | 12 | 34 | 56 | 78 |
| Little endian | 78 | 56 | 34 | 12 |

Los bytes dentro de cada elemento se organizan según el formato; el número matemático no cambia. El orden de bytes tampoco describe el orden de los bits dentro de cada byte. Los formatos de datos deben especificar su convención independientemente del host. Serializar datos en orden nativo es riesgoso cuando distintos componentes deben intercambiarlos.

En Python:

```python
import struct
print(struct.pack(">I", 0x12345678).hex())  # 12345678
print(struct.pack("<I", 0x12345678).hex())  # 78563412
```

I con prefijo explícito representa un entero sin signo de cuatro bytes, y el prefijo determina el orden. Al usar formats nativos pueden aparecer diferencias en tamaño/alineación de acuerdo con plataforma. Para archivos/protocolos, preferimos formatos documentados con tamaño fijo.

## 4. Texto, codificación y caracteres

Los caracteres no son bytes por definición. Por ejemplo, el texto «á» codificado en UTF-8 ocupa dos bytes (c3 a1). La cantidad de caracteres de una cadena no necesariamente coincide con el tamaño codificado. Las aplicaciones deben definir una codificación y validar la secuencia antes de interpretarla.

Ejemplo Python:

```python
texto = "á"
print(len(texto), len(texto.encode("utf-8")))
```

El primero es 1, el segundo 2. Esto explica por qué un límite de caracteres en un formulario puede no ser suficiente para limitar los bytes enviados a una base de datos. También es relevante para comparar nombres y detectores; la normalización de texto debe ser explícita y acorde con el dominio.

## 5. Un formato binario pequeño y verificable

Nuestro laboratorio diseña el siguiente registro local ficticio:

```text
Offset     Tamaño                Significado
0          4 bytes               Magic: SAD1
4          2 bytes               Longitud L, big endian sin signo
6          L bytes               Texto UTF-8 (máximo 120 bytes)
```

El campo magic identifica la versión de formato, no autentica el mensaje. El campo longitud describe cuántos bytes deben estar presentes. El parser comprobará cabecera, identificador, límite, tamaño total y UTF-8 válido antes de devolver un texto. No reserva memoria a partir de una longitud no validada. Rechaza también datos extra: aquí un archivo representa exactamente un registro.

Al usar una fuente no confiable, la práctica profesional añade límites de lectura antes de recibir grandes objetos, validación del contexto, autenticación cuando se requiere y restricciones de recursos. Este ejemplo en memoria no demuestra que una aplicación completa resista agotamiento de recursos.

## 6. Práctica

En [02-A](laboratorios/02A-bytes.md) ejecutarás programas en Python y C, construirás registros y observarás cómo se rechazan los que incumplen el formato.

**Fuentes:** [R09, R11 y R12](../../docs/referencias.md).
