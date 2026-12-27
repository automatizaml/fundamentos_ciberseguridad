# L27-custodia · Compara cadena de hashes y ancla de referencia; no prueba identidad ni tiempo.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L27-custodia
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L27_custodia -v
```

**Código:** [`custodia`](../codigo/evidencia.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

Cada hash enlaza evento y previo; ancla independiente indispensable.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `true` |
| 2 | `false` |
| 3 | `false` |
| 4 | `false` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Modifica evento y recalcula cadena; el ancla anterior sigue detectando cambio.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
