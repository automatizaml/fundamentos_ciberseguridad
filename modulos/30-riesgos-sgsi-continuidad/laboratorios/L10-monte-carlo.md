# L10-monte-carlo · Simulador compuesto

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [18](../18-monte-carlo.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: 20.000 años, seed 30, Poisson+triangular.
- Abre la función `cuantitativo.simulate` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py monte-carlo
python3 -B -m unittest discover -s tests -k "*Quantitative.test_mc_size" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
{
  "es": 26901852.869874522,
  "exceedance": 0.05445,
  "expected": 5400000.0,
  "mean": 5338344.4629214145,
  "n": 20000,
  "pzero_theory": 0.5488116360940265,
  "seed": 30,
  "var": 20712901.1075794,
  "zero": 0.55615
}
~~~

## Interpretación y modificación
Ejecuta con seed=31 en copia, cambia n y λ; contrasta media y P(cero) con fórmulas. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: Un año simulado no es observación real.

## Prueba negativa
Caso: n=0 y orden inválido. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
