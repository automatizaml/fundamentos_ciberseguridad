# Laboratorio 08. Copia exclusiva y hash

**Objetivo:** Fichero sintético, copia y digest. [Teoría](../11-adquisicion.md) · [Código](../codigo/adquisicion.py) · [Demostración](../codigo/demo.py) · [Pruebas](../tests/test_ir27.py).

## Preparación
Desde la raíz del módulo, Python 3 y biblioteca estándar, sin red, sin credenciales, sin sudo. No adaptar a fuentes de terceros. Leer el código: identificar entradas, validación, resultado y límite.

## 1. Ejecutar el ejemplo

~~~bash
python3 -B codigo/demo.py adquisicion
~~~

Salida observada (fixture de aula; hashes de archivos de motor pueden variar):

~~~json
{
  "bytes": 5,
  "copy_sha256": "df8145d63e9bbacd4acce954494bf25a4bfb4e46dcb2b11f8ef07375f33d78a9",
  "equal": true,
  "source_sha256": "df8145d63e9bbacd4acce954494bf25a4bfb4e46dcb2b11f8ef07375f33d78a9"
}
~~~

## 2. Prueba de contrato

~~~bash
python3 -B -m unittest discover -s tests -k Adquisicion
~~~

Resultado real: **5 pruebas aprobadas**. Las pruebas aíslan un comportamiento: revisar el setup, la entrada, el resultado esperado y los negativos antes de editar.

| Caso | Objetivo de inspección |
|---|---|
| `test_copy` | Revisar la aserción y explicar la condición observada. |
| `test_exclusive` | Revisar la aserción y explicar la condición observada. |
| `test_size` | Revisar la aserción y explicar la condición observada. |
| `test_profile` | Revisar la aserción y explicar la condición observada. |
| `test_symlink` | Revisar la aserción y explicar la condición observada. |

## 3. Práctica independiente
Repetir copia dentro del mismo temporal y observar exclusividad; probar límite de tamaño. Trabaja en una copia de los ejemplos de aula; antes de ejecutar, predice el resultado, conserva comando, salida reducida y comparación con la predicción. Si una condición no se cumple, explica por qué el resultado debe ser REVISAR/HOLD, no una excepción ignorada. 

## 4. Entrega
Una evidencia positiva, una negativa, una explicación de la propiedad que se comprueba y el límite. **Límite:** No es adquisición de disco o memoria. El éxito local no acredita un control de producción. El alumno no cambia sistemas reales.
