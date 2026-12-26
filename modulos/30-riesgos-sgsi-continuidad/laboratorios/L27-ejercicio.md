# L27-ejercicio · Gate de ejercicio y cobertura

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [31](../31-pruebas-y-ejercicios.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: 5 criterios hipotéticos, críticos UNKNOWN/PARTIAL.
- Abre la función `continuidad.exercise` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py ejercicio
python3 -B -m unittest discover -s tests -k "*Continuity.test_exercise_critical_na" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
{
  "applicable": 5,
  "blockers": [
    "T01",
    "T02",
    "T04"
  ],
  "conclusive": 2,
  "coverage": 0.4,
  "decision": "HOLD",
  "pass_applicable": 0.2,
  "pass_conclusive": 0.5,
  "passed": 1
}
~~~

## Interpretación y modificación
Cambia fixture a PASS completo y observa solo candidatura; deja crítico NA. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: No ejercicio operativo.

## Prueba negativa
Caso: crítico NA no permite aprobación. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
