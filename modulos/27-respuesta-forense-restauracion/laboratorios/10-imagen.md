# Laboratorio 10. Estructura binaria de aula

**Objetivo:** Parsear bloques y offsets. [Teoría](../13-imagen.md) · [Código](../codigo/imagen.py) · [Demostración](../codigo/demo.py) · [Pruebas](../tests/test_ir27.py).

## Preparación
Desde la raíz del módulo, Python 3 y biblioteca estándar, sin red, sin credenciales, sin sudo. No adaptar a fuentes de terceros. Leer el código: identificar entradas, validación, resultado y límite.

## 1. Ejecutar el ejemplo

~~~bash
python3 -B codigo/demo.py imagen
~~~

Salida observada (fixture de aula; hashes de archivos de motor pueden variar):

~~~json
[
  {
    "index": 0,
    "offset": 12,
    "sha256": "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
    "size": 3
  },
  {
    "index": 1,
    "offset": 17,
    "sha256": "959a45d44e6fcf58361ed004681556fe50129f2109e817dec098c00c9e5d2578",
    "size": 2
  }
]
~~~

## 2. Prueba de contrato

~~~bash
python3 -B -m unittest discover -s tests -k Imagen
~~~

Resultado real: **4 pruebas aprobadas**. Las pruebas aíslan un comportamiento: revisar el setup, la entrada, el resultado esperado y los negativos antes de editar.

| Caso | Objetivo de inspección |
|---|---|
| `test_roundtrip` | Revisar la aserción y explicar la condición observada. |
| `test_truncate` | Revisar la aserción y explicar la condición observada. |
| `test_trailing` | Revisar la aserción y explicar la condición observada. |
| `test_header` | Revisar la aserción y explicar la condición observada. |

## 3. Práctica independiente
Cambiar longitud del bloque, truncar últimos bytes y exigir rechazo. Trabaja en una copia de los ejemplos de aula; antes de ejecutar, predice el resultado, conserva comando, salida reducida y comparación con la predicción. Si una condición no se cumple, explica por qué el resultado debe ser REVISAR/HOLD, no una excepción ignorada. 

## 4. Entrega
Una evidencia positiva, una negativa, una explicación de la propiedad que se comprueba y el límite. **Límite:** Formato LAB27IMG inventado, no E01/DD. El éxito local no acredita un control de producción. El alumno no cambia sistemas reales.
