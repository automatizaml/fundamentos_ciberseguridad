# L15-incertidumbre · Parámetros y predictiva

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [22](../22-sensibilidad-y-escenarios.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: tasa triangular, severidad constante.
- Abre la función `cuantitativo.parameter_uncertainty` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py incertidumbre
python3 -B -m unittest discover -s tests -k "*Quantitative.test_triangle_order" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
{
  "conditional_ale": {
    "es": 9799630.16472277,
    "exceedance": 0.015,
    "mean": 5984696.066687303,
    "n": 2000,
    "var": 9232735.092184793,
    "zero": 0.0
  },
  "predictive": {
    "es": 26100000.0,
    "exceedance": 0.147,
    "mean": 5886000.0,
    "n": 2000,
    "var": 18000000.0,
    "zero": 0.538
  }
}
~~~

## Interpretación y modificación
Reduce rango de λ al valor fijo .6; identifica dispersión predictiva restante. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: No se ajusta una posterior con datos reales.

## Prueba negativa
Caso: triangular inválida. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
