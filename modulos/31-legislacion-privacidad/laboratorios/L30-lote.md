# L30-lote · Congela identidad de objetos, hashes y autorización.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L30-lote
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L30_lote -v
```

**Código:** [`lote`](../codigo/evidencia.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

Compara manifiestos por ID/hash e intención; los duplicados bloquean.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `"CANDIDATO_A_REVISIÓN"` |
| 2 | `"CANDIDATO_A_REVISIÓN"` |
| 3 | `"HOLD"` |
| 4 | `"HOLD"` |
| 5 | `"HOLD"` |
| 6 | `"HOLD"` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Elimina un documento, agrega otro y modifica autorización; estudia CAS concurrente.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
