# L09-distribuciones · Familias de severidad

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [17](../17-distribuciones-de-severidad.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: triangular 2/5/20; lognormal p50=5,p95=25.9.
- Abre la función `cuantitativo.triangle, lognormal_params, discrete_mean` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py distribuciones
python3 -B -m unittest discover -s tests -k "*Quantitative.test_discrete_wrong_sum" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
{
  "discrete_mean": 7.2,
  "lognormal": {
    "mean": 8.243362936252268,
    "mu_log": 1.6094379124341003,
    "sigma_log": 0.9999704711232145
  },
  "triangle": [
    9.0,
    15.5
  ]
}
~~~

## Interpretación y modificación
Aumenta máximo triangular a 40; compara media y dispersión. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: Un soporte acotado no prueba límite real.

## Prueba negativa
Caso: probabilidades no suman 1. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
