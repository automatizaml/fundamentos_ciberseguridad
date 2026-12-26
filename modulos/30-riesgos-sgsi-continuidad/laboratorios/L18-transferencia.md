# L18-transferencia · Deducible, cobertura y prima

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [23](../23-tratamiento-y-costos.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: pérdida 8 M, deducible 1 M, límite 5 M.
- Abre la función `cuantitativo.transfer` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py transferencia
python3 -B -m unittest discover -s tests -k "*Quantitative.test_transfer_below_deductible" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
{
  "loss_0": {
    "payout": 0,
    "retained_plus_premium": 300000.0
  },
  "loss_8": {
    "payout": 5000000.0,
    "retained_plus_premium": 3300000.0
  }
}
~~~

## Interpretación y modificación
Compara pérdida 0, 0.5 M y 15 M; separa prima de pérdida. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: Contrato idealizado, no consejo de seguros.

## Prueba negativa
Caso: pérdida bajo deducible. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
