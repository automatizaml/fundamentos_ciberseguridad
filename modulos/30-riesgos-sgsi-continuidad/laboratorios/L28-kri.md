# L28-kri · Semáforo, frescura y denominador

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [35](../35-indicadores-y-tableros.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: proporción=100%, vencido, 99%, población vacía.
- Abre la función `gobierno.kri` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py kri
python3 -B -m unittest discover -s tests -k "*Governance.test_kri_bad_n" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
{
  "breach": {
    "state": "BREACH",
    "value": 0.99
  },
  "na": {
    "state": "NA",
    "value": null
  },
  "ok": {
    "state": "OK",
    "value": 1.0
  },
  "unknown": {
    "state": "UNKNOWN",
    "value": null
  }
}
~~~

## Interpretación y modificación
Cambia fecha de corte y umbral inclusivo; verifica NA frente a UNKNOWN. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: Fecha simulada, no sistema real.

## Prueba negativa
Caso: numerador supera denominador. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
