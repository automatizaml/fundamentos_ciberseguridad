# Laboratorio 02-A — Bytes, formatos y validación

[Volver al módulo](../README.md) · [Teoría](../02-representacion-binaria.md)

**Objetivo:** representar el mismo dato de formas diferentes y verificar que un lector de registros no confíe ciegamente en una longitud declarada. **Tiempo:** 60–90 minutos. **Alcance:** cadenas y registros ficticios, sin archivos externos ni red.

## Preparación

Desde la raíz del repositorio, entra al directorio del módulo. Los ejemplos utilizan Python 3.10+ y su biblioteca estándar (en Windows, si corresponde, sustituye `python3` por `py -3`). No se necesitan permisos administrativos.

```bash
cd modulos/02-arquitectura
python3 --version
python3 codigo/representacion.py
```

## 1. Predecir y observar

Antes de ejecutar, escribe los cuatro bytes correspondientes a `0x12345678` en cada orden. La salida verificada fue:

```text
Decimal: 305419896; hexadecimal: 12345678
Big endian: 12345678
Little endian: 78563412
Suma simulada en 8 bits: 0
Registro: 534144310002c3a1
Texto recuperado: á
Rechazo esperado: longitud real no coincide
```

La cadena hexadecimal final se divide en `53 41 44 31 | 00 02 | c3 a1`. Los cuatro primeros bytes identifican el formato ficticio SAD1, los siguientes dos codifican la longitud 2 y los últimos representan «á» en UTF-8. Un carácter no equivale necesariamente a un byte.

## 2. Leer el programa

Abre [representacion.py](../codigo/representacion.py). Estas expresiones cumplen funciones distintas:

- `struct.pack(">I", n)` serializa el entero como cuatro bytes en orden big endian.
- `struct.Struct(">4sH")` define una cabecera de seis bytes con identificador y longitud sin signo de dos bytes.
- `texto.encode("utf-8")` transforma texto en bytes; `len(datos)` mide los bytes resultantes.
- `leer_registro` valida la cabecera, el identificador, el máximo y la concordancia de longitud antes de decodificar. Exige la longitud exacta, sin sobrantes.
- La máscara `& 0xFF` retiene los ocho bits inferiores; Python no limita los enteros a ocho bits por defecto.

Este formato no incorpora autenticación criptográfica, cifrado ni firma. El identificador no prueba quién creó un registro.

## 3. Construir un experimento

Abre Python desde el directorio del módulo y ejecuta:

```python
import sys
sys.path.insert(0, "codigo")
from representacion import crear_registro, leer_registro

for texto in ("Hola", "año", "á", ""):
    registro = crear_registro(texto)
    print(repr(texto), len(texto), len(texto.encode("utf-8")), registro.hex())
    assert leer_registro(registro) == texto
```

Explica las diferencias de tamaño. Luego ensaya, exclusivamente sobre los datos generados:

```python
r = crear_registro("Hola")
for caso in (r[:-1], r + b"x", b"XYZ1" + r[4:]):
    try:
        leer_registro(caso)
    except ValueError as error:
        print("Rechazado:", error)
    else:
        raise AssertionError("Se aceptó un registro inválido")
```

El primer registro está truncado, el segundo contiene bytes extra y el último tiene identificador incorrecto. Todos deben rechazarse.

## 4. Segundo lenguaje: C (opcional)

Si ya tienes un compilador C11, ejecuta en Linux/macOS:

```bash
mkdir -p resultados
cc -std=c11 -Wall -Wextra -Werror -pedantic codigo/bytes_c.c -o resultados/bytes_c
./resultados/bytes_c
```

[bytes_c.c](../codigo/bytes_c.c) copia la representación de un entero del propio programa a un arreglo de exactamente su tamaño mediante `memcpy`. No depende de punteros a otros procesos ni lee más allá del objeto. La conversión explícita a `uint8_t` muestra reducción modular de un resultado entero.

En Linux x86-64 se observó:

```text
Valor: 0x12345678
Representación nativa: 78 56 34 12
Reducción explícita a 8 bits: 0
```

El orden nativo depende de la plataforma; el resultado numérico de la reducción no. No se verificó la compilación en Windows ni macOS. Si no tienes compilador, documenta la lectura del código y omite la ejecución de C.

## 5. Desafío y evidencia

- Agrega una prueba con 60 caracteres «á» (120 bytes) y otra con 61 (122 bytes). Predice aceptación y rechazo.
- ¿Qué ocurriría si el campo de longitud declarara 65535? ¿Qué comprobación previene el procesamiento?
- Ejecuta `python3 -m unittest discover -s tests -v`. Conserva salida, versión, ejemplo hexadecimal anotado y explicación.
- Si falla la importación, revisa el directorio actual; si falla C por ausencia de compilador, continúa con Python. No desactives advertencias ni cambies permisos para resolverlo.
- Cierra Python al terminar. El ejecutable local, si lo creaste, queda en resultados/ y puede borrarse.

**Criterio:** distinguir caracteres de bytes y demostrar al menos tres rechazos reproducibles. Referencias R11 y R12 en [fuentes](../../../docs/referencias.md).
