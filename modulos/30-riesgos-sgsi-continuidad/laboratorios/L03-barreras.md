# L03-barreras · Fallas independientes y causa común

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [09](../09-bowtie-y-barreras.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: p1=.1, p2=.2, q=.05.
- Abre la función `cuantitativo.common_failure` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py barreras
python3 -B -m unittest discover -s tests -k "*Frequency.test_bad_probability" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
{
  "common": 0.069,
  "independent": 0.020000000000000004
}
~~~

## Interpretación y modificación
Aumenta q a .2 y calcula de nuevo; comprueba q=0. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: Condicionalidad e independencia son hipótesis.

## Prueba negativa
Caso: probabilidad mayor a 1. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
