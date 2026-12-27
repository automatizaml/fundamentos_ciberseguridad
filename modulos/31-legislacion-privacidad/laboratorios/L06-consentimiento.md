# L06-consentimiento · Ledger de grants y revokes; no extrapola finalidad, tenant o versión.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L06-consentimiento
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L06_consentimiento -v
```

**Código:** [`consentimiento`](../codigo/privacidad.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

El orden de eventos de fixture controla revocación; alcance por versión/tenant/finalidad.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `true` |
| 2 | `false` |
| 3 | `false` |
| 4 | `false` |
| 5 | `false` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Añade revocación de otro tenant y verifica que no altere el titular objetivo.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
