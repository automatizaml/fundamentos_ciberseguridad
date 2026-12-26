# L24-backlog · Recuperación del atraso

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [28](../28-backlog-y-capacidad.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: 100/h, 4h falla, capacidad 120/h.
- Abre la función `continuidad.backlog y interval_queue` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py backlog
python3 -B -m unittest discover -s tests -k "*Continuity.test_queue_negative" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
{
  "extra": {
    "clear_hours": 4.0,
    "pending": 400
  },
  "insufficient": {
    "clear_hours": null,
    "pending": 400
  },
  "intervals": [
    {
      "pending": 300,
      "processed": 200
    },
    {
      "pending": 100,
      "processed": 300
    },
    {
      "pending": 0,
      "processed": 200
    }
  ],
  "needed_4h": 200.0,
  "normal": {
    "clear_hours": 20.0,
    "pending": 400
  }
}
~~~

## Interpretación y modificación
Usa 200/h y 90/h; calcula capacidad necesaria en 4 h. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: No modela abandonos ni prioridad.

## Prueba negativa
Caso: llegadas negativas. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
