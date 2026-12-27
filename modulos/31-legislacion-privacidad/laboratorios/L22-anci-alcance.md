# L22-anci-alcance · Distingue alcance documentado, calificación y revisión pendiente.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L22-anci-alcance
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L22_anci_alcance -v
```

**Código:** [`anci_alcance`](../codigo/regulacion.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

Esencial y OIV son hechos independientes documentados; contradicción exige revisión.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `"ESENCIAL_OIV_DOCUMENTADO"` |
| 2 | `"ESENCIAL_NO_OIV_DOCUMENTADO"` |
| 3 | `"EXCLUSION_DOCUMENTADA_REVISAR"` |
| 4 | `"HOLD"` |
| 5 | `"HOLD"` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Añade esencial documentado y OIV desconocido.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
