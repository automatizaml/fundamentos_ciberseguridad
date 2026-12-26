# Laboratorio 11. Metadatos del archivo

**Objetivo:** Tamaño y tiempos propios. [Teoría](../14-metadata.md) · [Código](../codigo/metadata.py) · [Demostración](../codigo/demo.py) · [Pruebas](../tests/test_ir27.py).

## Preparación
Desde la raíz del módulo, Python 3 y biblioteca estándar, sin red, sin credenciales, sin sudo. No adaptar a fuentes de terceros. Leer el código: identificar entradas, validación, resultado y límite.

## 1. Ejecutar el ejemplo

~~~bash
python3 -B codigo/demo.py metadata
~~~

Salida observada (fixture de aula; hashes de archivos de motor pueden variar):

~~~json
{
  "size": 3
}
~~~

## 2. Prueba de contrato

~~~bash
python3 -B -m unittest discover -s tests -k Metadata
~~~

Resultado real: **3 pruebas aprobadas**. Las pruebas aíslan un comportamiento: revisar el setup, la entrada, el resultado esperado y los negativos antes de editar.

| Caso | Objetivo de inspección |
|---|---|
| `test_size` | Revisar la aserción y explicar la condición observada. |
| `test_directory` | Revisar la aserción y explicar la condición observada. |
| `test_symlink` | Revisar la aserción y explicar la condición observada. |

## 3. Práctica independiente
Comparar tamaño y mtime tras escribir bytes propios en temporal, sin inferir autor. Trabaja en una copia de los ejemplos de aula; antes de ejecutar, predice el resultado, conserva comando, salida reducida y comparación con la predicción. Si una condición no se cumple, explica por qué el resultado debe ser REVISAR/HOLD, no una excepción ignorada. 

## 4. Entrega
Una evidencia positiva, una negativa, una explicación de la propiedad que se comprueba y el límite. **Límite:** ctime no prueba creación. El éxito local no acredita un control de producción. El alumno no cambia sistemas reales.
