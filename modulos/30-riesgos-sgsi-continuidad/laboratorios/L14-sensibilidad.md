# L14-sensibilidad · Tornado y límites

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [22](../22-sensibilidad-y-escenarios.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: λ .2–1.2; μ 6–15 M.
- Abre la función `cuantitativo.sensitivity` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py sensibilidad
python3 -B -m unittest discover -s tests -k "*Quantitative.test_sensitivity_base" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
[
  {
    "factor": "rate",
    "high": 10800000.0,
    "low": 1800000.0
  },
  {
    "factor": "severity",
    "high": 9000000.0,
    "low": 3600000.0
  }
]
~~~

## Interpretación y modificación
Duplica rango severidad, altera ranking; explica interacción. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: Rangos no son intervalos estadísticos.

## Prueba negativa
Caso: base fuera de rango. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
