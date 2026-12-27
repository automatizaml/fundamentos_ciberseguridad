# L25-rutas · Propone rutas paralelas sin envío o dictamen legal.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L25-rutas
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L25_rutas -v
```

**Código:** [`rutas`](../codigo/regulacion.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

Las rutas son candidatas independientes; no se cancela privacidad por ANCI.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `["CSIRT_REVISAR","PRIVACIDAD_REVISAR_VERSION","CLIENTE_REVISAR"]` |
| 2 | `["ANCI_PENDIENTE","PRIVACIDAD_PENDIENTE","CONTRATO_PENDIENTE"]` |
| 3 | `["PRIVACIDAD_REVISAR_VERSION"]` |
| 4 | `[]` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Agrega contrato desconocido y ANCI significativo.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
