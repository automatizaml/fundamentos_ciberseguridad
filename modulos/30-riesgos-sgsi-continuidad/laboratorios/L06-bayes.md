# L06-bayes · Actualización Beta-Binomial

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [14](../14-datos-e-incertidumbre.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: prior Beta(1,1) y Beta(2,8), n=20,x=0.
- Abre la función `cuantitativo.beta_update` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py bayes
python3 -B -m unittest discover -s tests -k "*Frequency.test_posterior_invalid" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
{
  "posterior_p_gt_10pct": 0.10941898913151242,
  "prior_2_8": {
    "a": 2,
    "b": 28,
    "mean": 0.06666666666666667,
    "sd": 0.04480143366881647
  },
  "uniform": {
    "a": 1,
    "b": 21,
    "mean": 0.045454545454545456,
    "sd": 0.04343332208663223
  }
}
~~~

## Interpretación y modificación
Añade dos fallas a 20 casos y examina media/posterior. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: Ensayos comparables; prior explícito.

## Prueba negativa
Caso: x mayor que n. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
