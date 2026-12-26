# L26-restore · Consistencia DB-objetos, SQLite real

**Objetivo medible:** reproducir el modelo y explicar el resultado positivo y el caso negativo. Teoría: [30](../30-backups-y-consistencia.md).

## Alcance y requisitos
Desde la raíz del módulo, Python 3.12 (biblioteca estándar; probar otra versión antes de comparar exactitud de RNG). Sin red, permisos especiales, dependencias externas o datos reales. Solo fixtures propios; modelo no desplegable. El laboratorio SQLite usa memoria y se cierra al terminar. No editar datos de producción.

## Preparación y mecanismo
- Fixture: snapshot DB, cambios origen, hashes de objetos.
- Abre la función `continuidad.restore_demo` en [código](../codigo/) y la función de la práctica en [demo.py](../codigo/demo.py).
- Identifica entradas, unidades, supuestos, validación y valor de salida. Antes de ejecutar, calcula o predice el resultado según los capítulos enlazados.
- Ejecuta y compara con el resultado real registrado:

~~~bash
python3 -B codigo/demo.py restore
python3 -B -m unittest discover -s tests -k "*Continuity.test_restore_changed" -v
~~~

## Resultado observado (Python 3.12.16)
~~~json
{
  "changed_object": {
    "integrity": "ok",
    "mismatched": [
      "B"
    ],
    "missing": [],
    "state": "FAIL"
  },
  "coherent": {
    "integrity": "ok",
    "mismatched": [],
    "missing": [],
    "state": "PASS"
  },
  "missing_object": {
    "integrity": "ok",
    "mismatched": [],
    "missing": [
      "B"
    ],
    "state": "FAIL"
  },
  "restored_rows": 2,
  "source_rows": 3
}
~~~

## Interpretación y modificación
Modifica fixture de objeto y prueba falta de otro; observar FAIL pese integrity ok. Usa solamente copia del código/fixture en directorio de aula; restaura el original o elimina tu copia al terminar. No sobrescribas los resultados registrados. Explica qué cambió, qué permaneció fijo y por qué. Límite: No respalda producción ni almacenes nativos.

## Prueba negativa
Caso: objeto cambiado. Localiza el test de regresión anterior, revisa la condición esperada (excepción, HOLD, FAIL u otro resultado explícito según contrato), y explica por qué una implementación permisiva sería problemática. Si la prueba falla, guarda salida, revisa versión y lógica; no relajes criterios para lograr PASS.

## Evidencia y evaluación
Entrega interpretación con unidades, comando/versión, resultado normal, modificación y caso negativo. Distingue dato supuesto, cálculo, observación del mecanismo local y evidencia operativa ausente. No afirmar cumplimiento ISO o autorización de producción. Consulta [regresión](../registro-pruebas.md) y [resultados completos](../fixtures/demos-observadas.json).
