# L01-trazabilidad · Mapa de activos y riesgos

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [07](../07-inventario-y-clasificacion.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: inventario y riesgos de fixtures/caso.json; detectar ID huérfano.
- Abre la función `gobierno.trace` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py trazabilidad
python3 -B -m unittest discover -s tests -k "*Governance.test_trace_duplicate" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
{
  "invalid": {
    "invalid_risks": [
      "R99"
    ],
    "unmapped_assets": [
      "A01",
      "A02",
      "A03",
      "A04"
    ]
  },
  "valid": {
    "invalid_risks": [],
    "unmapped_assets": []
  }
}
~~~

## Interpretación y modificación
Añade un activo nuevo no asociado en una copia del fixture; comprueba unmapped_assets. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: Una relación completa no acredita evaluación de riesgo.

## Prueba negativa
Caso: ID duplicado y activo inexistente. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
