# L29-cobertura · Indicadores separados

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [35](../35-indicadores-y-tableros.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: 8 PASS, 2 FAIL, 90 UNKNOWN.
- Abre la función `gobierno.coverage` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py cobertura
python3 -B -m unittest discover -s tests -k "*Governance.test_coverage_invalid" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
{
  "applicable": 100,
  "conclusive": 10,
  "coverage": 0.1,
  "pass_applicable": 0.08,
  "pass_conclusive": 0.8,
  "passed": 8
}
~~~

## Interpretación y modificación
Cambia 90 UNKNOWN a NA solo si aplicabilidad justificada; compara ratios. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: No mezclar población y aprobación.

## Prueba negativa
Caso: estado inválido. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
