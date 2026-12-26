# L22-objetivos · Medición RTO, RPO y capacidad

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [26](../26-rto-rpo-mtpd.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: tiempos minutos, falla 600, punto 590, servicio mínimo 750.
- Abre la función `continuidad.objectives` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py objetivos
python3 -B -m unittest discover -s tests -k "*Continuity.test_objectives_wrong_time" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
{
  "late": {
    "capacity": 120,
    "rpo": 10,
    "rto": 200,
    "state": "FAIL"
  },
  "pass": {
    "capacity": 120,
    "rpo": 10,
    "rto": 150,
    "state": "PASS"
  },
  "unknown": {
    "capacity": 120,
    "rpo": null,
    "rto": 150,
    "state": "UNKNOWN"
  }
}
~~~

## Interpretación y modificación
Cambia punto a 570; prueba tardanza y ausencia de evidencia. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: Tiempo observado de caso inventado.

## Prueba negativa
Caso: punto posterior a evento. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
