# Laboratorio 09. Cadena hash de custodia

**Objetivo:** Anclar head y detectar truncamiento. [Teoría](../12-custodia.md) · [Código](../codigo/custodia.py) · [Demostración](../codigo/demo.py) · [Pruebas](../tests/test_ir27.py).

## Preparación
Desde la raíz del módulo, Python 3 y biblioteca estándar, sin red, sin credenciales, sin sudo. No adaptar a fuentes de terceros. Leer el código: identificar entradas, validación, resultado y límite.

## 1. Ejecutar el ejemplo

~~~bash
python3 -B codigo/demo.py custodia
~~~

Salida observada (fixture de aula; hashes de archivos de motor pueden variar):

~~~json
{
  "head": "f39e7f5331194009f6f8592cb513852c1cbfc6550aa761461f0f3a62ce13d03f",
  "truncated": false,
  "valid": true
}
~~~

## 2. Prueba de contrato

~~~bash
python3 -B -m unittest discover -s tests -k Custodia
~~~

Resultado real: **5 pruebas aprobadas**. Las pruebas aíslan un comportamiento: revisar el setup, la entrada, el resultado esperado y los negativos antes de editar.

| Caso | Objetivo de inspección |
|---|---|
| `test_ok` | Revisar la aserción y explicar la condición observada. |
| `test_tamper` | Revisar la aserción y explicar la condición observada. |
| `test_truncate` | Revisar la aserción y explicar la condición observada. |
| `test_reorder` | Revisar la aserción y explicar la condición observada. |
| `test_duplicate` | Revisar la aserción y explicar la condición observada. |

## 3. Práctica independiente
Alterar actor y truncar registros, verificar con head previo. Trabaja en una copia de los ejemplos de aula; antes de ejecutar, predice el resultado, conserva comando, salida reducida y comparación con la predicción. Si una condición no se cumple, explica por qué el resultado debe ser REVISAR/HOLD, no una excepción ignorada. 

## 4. Entrega
Una evidencia positiva, una negativa, una explicación de la propiedad que se comprueba y el límite. **Límite:** No certifica identidad, firma ni cadena formal. El éxito local no acredita un control de producción. El alumno no cambia sistemas reales.
