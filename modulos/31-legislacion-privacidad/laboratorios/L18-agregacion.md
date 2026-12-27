# L18-agregacion · Suprime grupos menores al umbral; no acredita anonimización.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L18-agregacion
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L18_agregacion -v
```

**Código:** [`agregacion`](../codigo/privacidad.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

Agrupa y suprime bajo umbral; no publica ni siquiera conteo pequeño en el ejemplo.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `{"A":{"n":2,"media":15},"B":{"suprimido":true}}` |
| 2 | `{"A":{"suprimido":true}}` |
| 3 | `{"A":{"n":3,"media":20}}` |
| 4 | `{}` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Construye dos reparticiones solapadas y explica riesgo de diferencias.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
