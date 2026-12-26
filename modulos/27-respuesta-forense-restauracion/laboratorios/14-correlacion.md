# Laboratorio 14. Asociaciones por ventana

**Objetivo:** Request ID, tenant y ventana. [Teoría](../18-correlacion.md) · [Código](../codigo/correlacion.py) · [Demostración](../codigo/demo.py) · [Pruebas](../tests/test_ir27.py).

## Preparación
Desde la raíz del módulo, Python 3 y biblioteca estándar, sin red, sin credenciales, sin sudo. No adaptar a fuentes de terceros. Leer el código: identificar entradas, validación, resultado y límite.

## 1. Ejecutar el ejemplo

~~~bash
python3 -B codigo/demo.py correlacion
~~~

Salida observada (fixture de aula; hashes de archivos de motor pueden variar):

~~~json
[
  [
    "ea3ee40b16ade4962a23f0f1a02e3a06de5a7f0da1d101903f79552a29d65516",
    "6054cb2c42604c8c661c92ad7254e2f2623a4e565dcd0ccb1261b1208630cf67"
  ]
]
~~~

## 2. Prueba de contrato

~~~bash
python3 -B -m unittest discover -s tests -k Correlacion
~~~

Resultado real: **4 pruebas aprobadas**. Las pruebas aíslan un comportamiento: revisar el setup, la entrada, el resultado esperado y los negativos antes de editar.

| Caso | Objetivo de inspección |
|---|---|
| `test_boundary` | Revisar la aserción y explicar la condición observada. |
| `test_window` | Revisar la aserción y explicar la condición observada. |
| `test_scope` | Revisar la aserción y explicar la condición observada. |
| `test_noid` | Revisar la aserción y explicar la condición observada. |

## 3. Práctica independiente
Comparar 59 y 60 s, tenant b y request_id nulo; justificar falsos positivos evitados. Trabaja en una copia de los ejemplos de aula; antes de ejecutar, predice el resultado, conserva comando, salida reducida y comparación con la predicción. Si una condición no se cumple, explica por qué el resultado debe ser REVISAR/HOLD, no una excepción ignorada. 

## 4. Entrega
Una evidencia positiva, una negativa, una explicación de la propiedad que se comprueba y el límite. **Límite:** Asociación no es causalidad. El éxito local no acredita un control de producción. El alumno no cambia sistemas reales.
