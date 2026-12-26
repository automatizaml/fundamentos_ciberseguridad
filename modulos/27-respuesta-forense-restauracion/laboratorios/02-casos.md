# Laboratorio 02. Estados de expediente

**Objetivo:** Transición CAS, versión y evidencia. [Teoría](../04-flujo.md) · [Código](../codigo/casos.py) · [Demostración](../codigo/demo.py) · [Pruebas](../tests/test_ir27.py).

## Preparación
Desde la raíz del módulo, Python 3 y biblioteca estándar, sin red, sin credenciales, sin sudo. No adaptar a fuentes de terceros. Leer el código: identificar entradas, validación, resultado y límite.

## 1. Ejecutar el ejemplo

~~~bash
python3 -B codigo/demo.py casos
~~~

Salida observada (fixture de aula; hashes de archivos de motor pueden variar):

~~~json
[
  {
    "last_evidence": "e",
    "reviewer": "r",
    "state": "TRIAGED",
    "version": 1
  },
  "UPDATED"
]
~~~

## 2. Prueba de contrato

~~~bash
python3 -B -m unittest discover -s tests -k Casos
~~~

Resultado real: **5 pruebas aprobadas**. Las pruebas aíslan un comportamiento: revisar el setup, la entrada, el resultado esperado y los negativos antes de editar.

| Caso | Objetivo de inspección |
|---|---|
| `test_update` | Revisar la aserción y explicar la condición observada. |
| `test_stale` | Revisar la aserción y explicar la condición observada. |
| `test_skip` | Revisar la aserción y explicar la condición observada. |
| `test_evidence` | Revisar la aserción y explicar la condición observada. |
| `test_reopen` | Revisar la aserción y explicar la condición observada. |

## 3. Práctica independiente
Intentar cerrar desde OPEN y repetir una versión obsoleta; explicar por qué se rechaza. Trabaja en una copia de los ejemplos de aula; antes de ejecutar, predice el resultado, conserva comando, salida reducida y comparación con la predicción. Si una condición no se cumple, explica por qué el resultado debe ser REVISAR/HOLD, no una excepción ignorada. 

## 4. Entrega
Una evidencia positiva, una negativa, una explicación de la propiedad que se comprueba y el límite. **Límite:** No integra gestor real. El éxito local no acredita un control de producción. El alumno no cambia sistemas reales.
