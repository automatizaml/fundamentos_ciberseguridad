# Laboratorio 15. Interpretar log Linux de aula

**Objetivo:** Perfil cerrado de línea sintética. [Teoría](../19-linux.md) · [Código](../codigo/linux_fixture.py) · [Demostración](../codigo/demo.py) · [Pruebas](../tests/test_ir27.py).

## Preparación
Desde la raíz del módulo, Python 3 y biblioteca estándar, sin red, sin credenciales, sin sudo. No adaptar a fuentes de terceros. Leer el código: identificar entradas, validación, resultado y límite.

## 1. Ejecutar el ejemplo

~~~bash
python3 -B codigo/demo.py linux_fixture
~~~

Salida observada (fixture de aula; hashes de archivos de motor pueden variar):

~~~json
{
  "action": "reload",
  "ref": "chg-01",
  "result": "ok",
  "unit": "demo.service"
}
~~~

## 2. Prueba de contrato

~~~bash
python3 -B -m unittest discover -s tests -k Linux
~~~

Resultado real: **3 pruebas aprobadas**. Las pruebas aíslan un comportamiento: revisar el setup, la entrada, el resultado esperado y los negativos antes de editar.

| Caso | Objetivo de inspección |
|---|---|
| `test_valid` | Revisar la aserción y explicar la condición observada. |
| `test_invalid` | Revisar la aserción y explicar la condición observada. |
| `test_trailing` | Revisar la aserción y explicar la condición observada. |

## 3. Práctica independiente
Añadir campo y acción desconocida, observar rechazo; no leer journal host. Trabaja en una copia de los ejemplos de aula; antes de ejecutar, predice el resultado, conserva comando, salida reducida y comparación con la predicción. Si una condición no se cumple, explica por qué el resultado debe ser REVISAR/HOLD, no una excepción ignorada. 

## 4. Entrega
Una evidencia positiva, una negativa, una explicación de la propiedad que se comprueba y el límite. **Límite:** No parser journald nativo. El éxito local no acredita un control de producción. El alumno no cambia sistemas reales.
