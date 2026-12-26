# L05-cero-observados · Cero eventos no es cero riesgo

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [14](../14-datos-e-incertidumbre.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: 3 años, detección .5; 100 pruebas.
- Abre la función `cuantitativo.zero_poisson y zero_binomial` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py cero-observados
python3 -B -m unittest discover -s tests -k "*Frequency.test_detection_zero" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
{
  "binomial_100": 0.029513049607039932,
  "poisson_3yr": 0.9985774245179969,
  "poisson_half": 1.9971548490359938
}
~~~

## Interpretación y modificación
Duplica exposición y compara límite; cambia detección a 1. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: Supone observaciones completas o d conocida.

## Prueba negativa
Caso: detección cero. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
