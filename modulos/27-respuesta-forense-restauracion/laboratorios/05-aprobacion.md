# Laboratorio 05. Autorización separada

**Objetivo:** Propuesta sin ejecución, tenant y caducidad. [Teoría](../06-alcance.md) · [Código](../codigo/aprobacion.py) · [Demostración](../codigo/demo.py) · [Pruebas](../tests/test_ir27.py).

## Preparación
Desde la raíz del módulo, Python 3 y biblioteca estándar, sin red, sin credenciales, sin sudo. No adaptar a fuentes de terceros. Leer el código: identificar entradas, validación, resultado y límite.

## 1. Ejecutar el ejemplo

~~~bash
python3 -B codigo/demo.py aprobacion
~~~

Salida observada (fixture de aula; hashes de archivos de motor pueden variar):

~~~json
"PROPOSAL_ONLY"
~~~

## 2. Prueba de contrato

~~~bash
python3 -B -m unittest discover -s tests -k Aprobacion
~~~

Resultado real: **5 pruebas aprobadas**. Las pruebas aíslan un comportamiento: revisar el setup, la entrada, el resultado esperado y los negativos antes de editar.

| Caso | Objetivo de inspección |
|---|---|
| `test_candidate` | Revisar la aserción y explicar la condición observada. |
| `test_self` | Revisar la aserción y explicar la condición observada. |
| `test_expired` | Revisar la aserción y explicar la condición observada. |
| `test_scope` | Revisar la aserción y explicar la condición observada. |
| `test_rollback` | Revisar la aserción y explicar la condición observada. |

## 3. Práctica independiente
Cambiar actor aprobador a solicitante, expirar y cambiar tenant; verificar rechazos. Trabaja en una copia de los ejemplos de aula; antes de ejecutar, predice el resultado, conserva comando, salida reducida y comparación con la predicción. Si una condición no se cumple, explica por qué el resultado debe ser REVISAR/HOLD, no una excepción ignorada. 

## 4. Entrega
Una evidencia positiva, una negativa, una explicación de la propiedad que se comprueba y el límite. **Límite:** No IAM ni respuesta activa. El éxito local no acredita un control de producción. El alumno no cambia sistemas reales.
