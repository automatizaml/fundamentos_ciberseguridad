# L04-frecuencia · Probabilidad y tasa

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [13](../13-probabilidad-y-frecuencia.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: Poisson: λ=.5; p=.2.
- Abre la función `cuantitativo.any_event y rate_for` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py frecuencia
python3 -B -m unittest discover -s tests -k "*Frequency.test_one" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
{
  "invalid": "p=1 no tiene tasa finita",
  "lambda_p20": 0.22314355131420976,
  "p_lambda_half": 0.3934693402873666,
  "p_quarter": 0.05425839099682419
}
~~~

## Interpretación y modificación
Transforma p=.2 anual a trimestre y verifica retorno a tasa anual. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: No se extrapola a campañas dependientes.

## Prueba negativa
Caso: p=1 no finita y tasa negativa. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
