# L23-grafo · Ruta crítica y dependencias

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [27](../27-mapa-de-dependencias.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: red, identidad, DB, objetos, API, validación.
- Abre la función `continuidad.critical_path` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py grafo
python3 -B -m unittest discover -s tests -k "*Continuity.test_graph_cycle" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
{
  "finish": {
    "api": 3.0,
    "db": 2.5,
    "identidad": 1.5,
    "objetos": 2.0,
    "red": 0.5,
    "validacion": 3.5
  },
  "hours": 3.5,
  "order": [
    "red",
    "db",
    "identidad",
    "objetos",
    "api",
    "validacion"
  ],
  "path": [
    "red",
    "db",
    "api",
    "validacion"
  ],
  "serial_hours": 6.0
}
~~~

## Interpretación y modificación
Reduce tiempo DB a 1 h; identifica ruta nueva. Añade ciclo en copia. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: Paralelismo ideal; no asigna recursos.

## Prueba negativa
Caso: ciclo y nodo ausente. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
