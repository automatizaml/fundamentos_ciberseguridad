# L02-aplicabilidad · Separa indicios positivos, negativos documentados e incertidumbre.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L02-aplicabilidad
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L02_aplicabilidad -v
```

**Código:** [`aplicabilidad`](../codigo/privacidad.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

None es incertidumbre y no falsa exclusión; se valida registro, no la ley.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `{"privacidad":"CANDIDATA"}` |
| 2 | `{"anci":"REVISAR"}` |
| 3 | `{"laboral":"NO_INDICIO_DOCUMENTADO"}` |
| 4 | `{"privacidad":"CANDIDATA","anci":"REVISAR"}` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Agrega categoría sectorial desconocida y comprueba REVISAR.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
