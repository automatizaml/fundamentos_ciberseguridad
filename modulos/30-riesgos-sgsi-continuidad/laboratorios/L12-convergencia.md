# L12-convergencia · Error numérico y Wilson

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [20](../20-convergencia-y-error.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: 1k/5k/20k años, seed 30.
- Abre la función `cuantitativo.convergence y wilson` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py convergencia
python3 -B -m unittest discover -s tests -k "*Quantitative.test_wilson_invalid" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
[
  {
    "es95": 27110778.58443766,
    "mean": 5333179.218502916,
    "n": 1000,
    "p_exceed": 0.056,
    "se_mean": 243866.7246546341,
    "var95": 20735513.117148645,
    "wilson": [
      0.043374813385442,
      0.07202334814973096
    ]
  },
  {
    "es95": 26540575.373331472,
    "mean": 5284103.61800109,
    "n": 5000,
    "p_exceed": 0.052,
    "se_mean": 106320.0757863848,
    "var95": 20277796.852482215,
    "wilson": [
      0.04618252452365877,
      0.058505336419112416
    ]
  },
  {
    "es95": 26901852.869874522,
    "mean": 5338344.4629214145,
    "n": 20000,
    "p_exceed": 0.05445,
    "se_mean": 53767.31501991192,
    "var95": 20712901.1075794,
    "wilson": [
      0.05139003546491438,
      0.05768108786468045
    ]
  }
]
~~~

## Interpretación y modificación
Compara SE de media, intervalos Wilson y variación ES; cambia seed. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: Error Monte Carlo no es riesgo del modelo.

## Prueba negativa
Caso: éxitos>n. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
