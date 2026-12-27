# L09-exportacion · Consulta SQLite con campos controlados y filtro tenant/sujeto.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L09-exportacion
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L09_exportacion -v
```

**Código:** [`exportacion`](../codigo/privacidad.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

La proyección de columnas es cerrada, y valores de tenant/sujeto son parámetros. Misma identidad ficticia en A y B.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `[{"id":"D-A"}]` |
| 2 | `[{"id":"D-B"}]` |
| 3 | `"HOLD"` |
| 4 | `"HOLD"` |
| 5 | `[]` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Prueba sujeto S2 en A y columna no permitida; revisa qué no cubre RLS.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
