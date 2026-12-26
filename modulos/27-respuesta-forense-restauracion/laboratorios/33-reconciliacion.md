# Laboratorio 33. Conciliar unidades de negocio

**Objetivo:** Conteo, suma y aislamiento por tenant. [Teoría](../33-coherencia.md) · [Código](../codigo/reconciliacion.py) · [Demostración](../codigo/demo.py) · [Pruebas](../tests/test_ir27.py).

## Preparación
Desde la raíz del módulo, Python 3 y biblioteca estándar, sin red, sin credenciales, sin sudo. No adaptar a fuentes de terceros. Leer el código: identificar entradas, validación, resultado y límite.

## 1. Ejecutar el ejemplo

~~~bash
python3 -B codigo/demo.py reconciliacion
~~~

Salida observada (fixture de aula; hashes de archivos de motor pueden variar):

~~~json
[
  "a"
]
~~~

## 2. Prueba de contrato

~~~bash
python3 -B -m unittest discover -s tests -k Reconciliacion
~~~

Resultado real: **4 pruebas aprobadas**. Las pruebas aíslan un comportamiento: revisar el setup, la entrada, el resultado esperado y los negativos antes de editar.

| Caso | Objetivo de inspección |
|---|---|
| `test_total` | Revisar la aserción y explicar la condición observada. |
| `test_mismatch` | Revisar la aserción y explicar la condición observada. |
| `test_cross` | Revisar la aserción y explicar la condición observada. |
| `test_type` | Revisar la aserción y explicar la condición observada. |

## 3. Práctica independiente
Mantener conteos y cambiar una unidad, luego cambiar tenant; justificar control por clave. Trabaja en una copia de los ejemplos de aula; antes de ejecutar, predice el resultado, conserva comando, salida reducida y comparación con la predicción. Si una condición no se cumple, explica por qué el resultado debe ser REVISAR/HOLD, no una excepción ignorada. 

## 4. Entrega
Una evidencia positiva, una negativa, una explicación de la propiedad que se comprueba y el límite. **Límite:** Totales iguales no prueban igualdad lógica. El éxito local no acredita un control de producción. El alumno no cambia sistemas reales.
