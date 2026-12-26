# L16-tratamiento · Costo y VAN hipotético

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [23](../23-tratamiento-y-costos.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: reducción frecuencia 40%, impacto 30%, tres años, descuento de aula.
- Abre la función `cuantitativo.treatment` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py tratamiento
python3 -B -m unittest discover -s tests -k "*Quantitative.test_treatment_bad" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
{
  "annual_net": 2132000.0,
  "current_ale": 5400000.0,
  "npv": 2301968.4447783614,
  "target_ale": 2268000.0
}
~~~

## Interpretación y modificación
Cambia costo y eficacia, compara escenarios; mantén restricción no monetaria aparte. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: No recomendación financiera.

## Prueba negativa
Caso: eficacia 110%. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
