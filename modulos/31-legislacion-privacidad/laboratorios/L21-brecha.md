# L21-brecha · Identifica ruta futura candidata y casos actuales o desconocidos.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L21-brecha
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L21_brecha -v
```

**Código:** [`brecha`](../codigo/regulacion.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

Temporalidad y riesgo se evalúan antes de categorías de comunicación.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `"REVISAR_REGIMEN_ACTUAL_Y_SECTOR"` |
| 2 | `"AGENCIA_Y_AFECTADOS_REVISAR"` |
| 3 | `"AGENCIA_REVISAR"` |
| 4 | `"HOLD"` |
| 5 | `"DOCUMENTAR_REVISIÓN"` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Añade caso menor14 y analiza hechos inciertos.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
