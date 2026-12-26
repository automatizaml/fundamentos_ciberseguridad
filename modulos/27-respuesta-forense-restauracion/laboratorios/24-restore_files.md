# Laboratorio 24. Archivo TAR de aula

**Objetivo:** Allowlist, límites y rechazo de enlaces. [Teoría](../31-archivos.md) · [Código](../codigo/restore_files.py) · [Demostración](../codigo/demo.py) · [Pruebas](../tests/test_ir27.py).

## Preparación
Desde la raíz del módulo, Python 3 y biblioteca estándar, sin red, sin credenciales, sin sudo. No adaptar a fuentes de terceros. Leer el código: identificar entradas, validación, resultado y límite.

## 1. Ejecutar el ejemplo

~~~bash
python3 -B codigo/demo.py restore_files
~~~

Salida observada (fixture de aula; hashes de archivos de motor pueden variar):

~~~json
{
  "members": [
    "config.json",
    "document.txt"
  ],
  "same": true
}
~~~

## 2. Prueba de contrato

~~~bash
python3 -B -m unittest discover -s tests -k RestoreFiles
~~~

Resultado real: **4 pruebas aprobadas**. Las pruebas aíslan un comportamiento: revisar el setup, la entrada, el resultado esperado y los negativos antes de editar.

| Caso | Objetivo de inspección |
|---|---|
| `test_roundtrip` | Revisar la aserción y explicar la condición observada. |
| `test_disallowed` | Revisar la aserción y explicar la condición observada. |
| `test_size` | Revisar la aserción y explicar la condición observada. |
| `test_link` | Revisar la aserción y explicar la condición observada. |

## 3. Práctica independiente
Añadir miembro no permitido o de 4097 bytes; no extraer al disco. Trabaja en una copia de los ejemplos de aula; antes de ejecutar, predice el resultado, conserva comando, salida reducida y comparación con la predicción. Si una condición no se cumple, explica por qué el resultado debe ser REVISAR/HOLD, no una excepción ignorada. 

## 4. Entrega
Una evidencia positiva, una negativa, una explicación de la propiedad que se comprueba y el límite. **Límite:** No extractor general. El éxito local no acredita un control de producción. El alumno no cambia sistemas reales.
