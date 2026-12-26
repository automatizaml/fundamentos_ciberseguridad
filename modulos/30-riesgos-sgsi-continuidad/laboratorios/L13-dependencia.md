# L13-dependencia · Pérdidas de cartera con causa común

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [21](../21-dependencia-y-portafolio.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: marginal p=.1, q=0,.06,.1, pérdida 10 M.
- Abre la función `cuantitativo.dependence` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py dependencia
python3 -B -m unittest discover -s tests -k "*Quantitative.test_invalid_common" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
{
  "0": {
    "both": 0.010000000000000002,
    "conditional": 0.1,
    "mean": 2000000.0,
    "none": 0.81,
    "one": 0.18
  },
  "0.06": {
    "both": 0.06170212765957447,
    "conditional": 0.042553191489361715,
    "mean": 2000000.0,
    "none": 0.8617021276595744,
    "one": 0.07659574468085108
  },
  "0.1": {
    "both": 0.1,
    "conditional": 0.0,
    "mean": 2000000.0,
    "none": 0.9,
    "one": 0.0
  }
}
~~~

## Interpretación y modificación
Aumenta q mientras conserva marginal; calcula P(ambos) y E[L]. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: Modelo Bernoulli de dos servicios.

## Prueba negativa
Caso: q>p. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
