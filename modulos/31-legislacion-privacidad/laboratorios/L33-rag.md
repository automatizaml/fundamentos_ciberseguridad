# L33-rag · Filtra antes de recuperación; nunca consulta un LLM.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L33-rag
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L33_rag -v
```

**Código:** [`rag`](../codigo/evidencia.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

Filtro de tenant, rol, vigencia, finalidad antes de recuperación; sin modelo ni red.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `["D1"]` |
| 2 | `["D2"]` |
| 3 | `[]` |
| 4 | `[]` |
| 5 | `[]` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Agrega documento de salud con otro rol y comprueba filtrado.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
