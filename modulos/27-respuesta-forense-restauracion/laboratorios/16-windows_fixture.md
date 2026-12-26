# Laboratorio 16. Evento Windows sintético

**Objetivo:** XML cerrado inventado. [Teoría](../20-windows.md) · [Código](../codigo/windows_fixture.py) · [Demostración](../codigo/demo.py) · [Pruebas](../tests/test_ir27.py).

## Preparación
Desde la raíz del módulo, Python 3 y biblioteca estándar, sin red, sin credenciales, sin sudo. No adaptar a fuentes de terceros. Leer el código: identificar entradas, validación, resultado y límite.

## 1. Ejecutar el ejemplo

~~~bash
python3 -B codigo/demo.py windows_fixture
~~~

Salida observada (fixture de aula; hashes de archivos de motor pueden variar):

~~~json
{
  "channel": "Lab27",
  "id": 90027,
  "record": 42
}
~~~

## 2. Prueba de contrato

~~~bash
python3 -B -m unittest discover -s tests -k Windows
~~~

Resultado real: **3 pruebas aprobadas**. Las pruebas aíslan un comportamiento: revisar el setup, la entrada, el resultado esperado y los negativos antes de editar.

| Caso | Objetivo de inspección |
|---|---|
| `test_xml` | Revisar la aserción y explicar la condición observada. |
| `test_dtd` | Revisar la aserción y explicar la condición observada. |
| `test_missing` | Revisar la aserción y explicar la condición observada. |

## 3. Práctica independiente
Quitar nodo requerido o incluir DTD, observar rechazo. Trabaja en una copia de los ejemplos de aula; antes de ejecutar, predice el resultado, conserva comando, salida reducida y comparación con la predicción. Si una condición no se cumple, explica por qué el resultado debe ser REVISAR/HOLD, no una excepción ignorada. 

## 4. Entrega
Una evidencia positiva, una negativa, una explicación de la propiedad que se comprueba y el límite. **Límite:** No EVTX, evento 90027 ficticio. El éxito local no acredita un control de producción. El alumno no cambia sistemas reales.
