# L32-supresion · Filtra por revisión y lista de supresión; jamás envía.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L32-supresion
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L32_supresion -v
```

**Código:** [`supresion`](../codigo/evidencia.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

Revisión y retiro se aplican a cada ID; contradicciones bloquean.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `["C1"]` |
| 2 | `["C1","C2"]` |
| 3 | `["C2"]` |
| 4 | `[]` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Importa de nuevo C2 tras retirar y comprueba ausencia.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
