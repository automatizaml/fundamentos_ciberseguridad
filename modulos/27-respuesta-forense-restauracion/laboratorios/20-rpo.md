# Laboratorio 20. Medición RPO y RTO

**Objetivo:** Objetivo versus medición. [Teoría](../26-recuperacion.md) · [Código](../codigo/rpo.py) · [Demostración](../codigo/demo.py) · [Pruebas](../tests/test_ir27.py).

## Preparación
Desde la raíz del módulo, Python 3 y biblioteca estándar, sin red, sin credenciales, sin sudo. No adaptar a fuentes de terceros. Leer el código: identificar entradas, validación, resultado y límite.

## 1. Ejecutar el ejemplo

~~~bash
python3 -B codigo/demo.py rpo
~~~

Salida observada (fixture de aula; hashes de archivos de motor pueden variar):

~~~json
{
  "rpo_ok": true,
  "rpo_seconds": 60.0,
  "rto_ok": true,
  "rto_seconds": 60.0
}
~~~

## 2. Prueba de contrato

~~~bash
python3 -B -m unittest discover -s tests -k Rpo
~~~

Resultado real: **3 pruebas aprobadas**. Las pruebas aíslan un comportamiento: revisar el setup, la entrada, el resultado esperado y los negativos antes de editar.

| Caso | Objetivo de inspección |
|---|---|
| `test_values` | Revisar la aserción y explicar la condición observada. |
| `test_goal` | Revisar la aserción y explicar la condición observada. |
| `test_order` | Revisar la aserción y explicar la condición observada. |

## 3. Práctica independiente
Cambiar objetivo a 59 s; explicar incumplimiento pese a restauración. Trabaja en una copia de los ejemplos de aula; antes de ejecutar, predice el resultado, conserva comando, salida reducida y comparación con la predicción. Si una condición no se cumple, explica por qué el resultado debe ser REVISAR/HOLD, no una excepción ignorada. 

## 4. Entrega
Una evidencia positiva, una negativa, una explicación de la propiedad que se comprueba y el límite. **Límite:** No SLA real. El éxito local no acredita un control de producción. El alumno no cambia sistemas reales.
