# 11 · Matrices de riesgo: diseño, uso responsable y paradojas

**Competencia:** interpretar el color como decisión ordinal, detectar empates y no sumar scores.

Una matriz combina categorías de probabilidad e impacto con una regla de prioridad aprobada. La siguiente es original para aula, celdas B baja, M media, A alta, C crítica (filas impacto y columnas probabilidad 1–5).

| I/P | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 5 | A | A | C | C | C |
| 4 | M | A | A | C | C |
| 3 | B | M | M | A | A |
| 2 | B | B | M | M | A |
| 1 | B | B | B | M | M |

Es monotónica: aumentar una dimensión nunca disminuye la decisión. Pero no es una escala cardinal. En matrices de producto, 2×5 y 5×2 dan 10, aun siendo consecuencias radicalmente diferentes. Con una política de integridad obligatoria, el caso I=5 puede necesitar una decisión distinta. Una matriz debe declarar sus reglas de excepción y tratar UNKNOWN por separado. El color no prioriza automáticamente por retorno de inversión.

## Paradoja de rangos

Supón dos riesgos con estimaciones puntuales anuales:
- R1: probabilidad 0,009, pérdida de CLP 100 M → esperanza CLP 900.000.
- R2: probabilidad 0,49, pérdida de CLP 2 M → esperanza CLP 980.000.

Esperanzas cercanas; R1 tiene cola de 100 M, R2 no. Una matriz puede clasificarlos distinto por su consecuencia catastrófica; otra podría igualarlos. No hay contradicción si la matriz expresa apetito y no expectativa monetaria. El problema aparece cuando se interpreta la etiqueta como medida exacta comparable.

La media de colores de todos los riesgos no tiene significado. Si la escala es ordinal, recodificar 1,2,3,4,5 como 1,2,8,9,10 conserva orden y cambia promedios. Reporta recuentos por categoría, movimiento, excepciones y cobertura; agrega monetariamente con modelos coherentes cuando proceda.

## Revisión de matriz

Prueba límites, consistencia monotónica, celdas extremas, casos frontera, desconocidos y cambio de versión. Usa ejemplos hipotéticos con expectativas explícitas. No adaptes colores a partir del presupuesto disponible; cambia y aprueba el criterio públicamente si hay una razón de negocio. Si el límite es una restricción dura, se aplica fuera del color.

**Práctica:** ejecuta [matriz](laboratorios/L02-matriz.md). Identifica dos celdas con mismo producto y distinta decisión; modifica una fila para violar monotonía y deja que la prueba la detecte. Explica cuándo necesitarías una distribución de pérdida en vez de matriz.
