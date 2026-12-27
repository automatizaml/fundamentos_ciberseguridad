# L07-minimizacion · Política de lista permitida por finalidad.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L07-minimizacion
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L07_minimizacion -v
```

**Código:** [`minimizacion`](../codigo/privacidad.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

El conjunto de campos solicitados debe estar contenido en lista cerrada de finalidad.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `"CANDIDATO_A_REVISIÓN"` |
| 2 | `"HOLD"` |
| 3 | `"HOLD"` |
| 4 | `"HOLD"` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Prueba metadata inesperada y distingue campos obligatorios de permitidos.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
