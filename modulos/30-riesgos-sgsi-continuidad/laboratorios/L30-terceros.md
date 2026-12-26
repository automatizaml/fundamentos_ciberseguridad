# L30-terceros · Score, cobertura y criterio obligatorio

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [36](../36-riesgo-de-terceros.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: proveedor con score observado .925 y requisito desconocido.
- Abre la función `gobierno.vendor` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py terceros
python3 -B -m unittest discover -s tests -k "*Governance.test_vendor_zero" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
{
  "coverage": 0.6666666666666666,
  "critical": [
    "responsabilidad crítica"
  ],
  "observed_score": 0.925,
  "state": "HOLD",
  "unknown": [
    "responsabilidad crítica"
  ]
}
~~~

## Interpretación y modificación
Completa evidencia crítica con score=1; comprueba revisión, no aprobación. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: Criterio contractual real pendiente.

## Prueba negativa
Caso: pesos cero. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
