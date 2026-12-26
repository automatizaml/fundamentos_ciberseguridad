# L11-cola · VaR y Expected Shortfall

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [19](../19-var-es-y-excedencia.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: muestra [0,0,1,3,10], α=.7, umbral 3.
- Abre la función `cuantitativo.tail` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py cola
python3 -B -m unittest discover -s tests -k "*Quantitative.test_alpha_one" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
{
  "es": 7.666666666666667,
  "exceedance": 0.2,
  "mean": 2.8,
  "n": 5,
  "var": 3,
  "zero": 0.4
}
~~~

## Interpretación y modificación
Calcula para α=.8 y umbral 3; contrasta masa >3 y >=3. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: Empates requieren masa fraccional.

## Prueba negativa
Caso: α=1, pérdida negativa. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
