# L02-matriz · Matriz ordinal y fronteras

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [10](../10-estimacion-cualitativa.md), [11](../11-matrices-y-sesgos.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: escalas ancladas, UNKNOWN, monotonía.
- Abre la función `gobierno.matrix_decision` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py matriz
python3 -B -m unittest discover -s tests -k "*Governance.test_matrix_impact" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
{
  "cases": [
    {
      "p_class": 1,
      "priority": "A"
    },
    {
      "p_class": 2,
      "priority": "A"
    },
    {
      "p_class": 5,
      "priority": "A"
    },
    {
      "p_class": null,
      "priority": "UNKNOWN"
    },
    {
      "p_class": 1,
      "priority": "HOLD"
    }
  ],
  "invalid": false,
  "matrix": [
    "BBBMM",
    "BBMMA",
    "BMMAA",
    "MAACC",
    "AACCC"
  ],
  "valid": true
}
~~~

## Interpretación y modificación
Compara p=0,0099 y p=0,01 con I=5; introduzca una celda decreciente y verifique matrix_valid. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: Prioridad ordinal, no pérdida ni promedio.

## Prueba negativa
Caso: impacto 0 y matriz no monotónica. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
