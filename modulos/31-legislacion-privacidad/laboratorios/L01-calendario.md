# L01-calendario · Selecciona frontera temporal general; no sustituye consulta de versiones.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L01-calendario
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L01_calendario -v
```

**Código:** [`calendario`](../codigo/privacidad.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

La fecha de corte y límite se mantienen explícitos; no usar el reloj del equipo para decidir versión.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `"RÉGIMEN_ACTUAL"` |
| 2 | `"RÉGIMEN_ACTUAL"` |
| 3 | `"REFORMA_PREVISTA"` |
| 4 | `"REFORMA_PREVISTA"` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Añade caso del día anterior, y revisa Ley 21.855 si cambia calendario.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
