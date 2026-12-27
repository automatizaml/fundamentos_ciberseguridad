# L12-restore-privacidad · Usa backup SQLite real en memoria y reconciliación por tenant/id.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L12-restore-privacidad
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L12_restore_privacidad -v
```

**Código:** [`restore_privacidad`](../codigo/privacidad.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

backup copia entre conexiones; el delete se aplica solo a DB restaurada de memoria; la clave compuesta evita cruzar tenant.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `{"antes":3,"despues":[["A","D1"],["A","D2"],["B","D1"]]}` |
| 2 | `{"antes":3,"despues":[["A","D2"],["B","D1"]]}` |
| 3 | `{"antes":3,"despues":[["A","D1"],["A","D2"]]}` |
| 4 | `{"antes":3,"despues":[["A","D2"],["B","D1"]]}` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Restaura sin ledger, luego con ledger y compara resultados; agrega otro derivado simulado.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
