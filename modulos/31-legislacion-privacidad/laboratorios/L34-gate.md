# L34-gate · Revisión humana aunque toda evidencia local pase; pendientes bloquean.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L34-gate
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L34_gate -v
```

**Código:** [`gate`](../codigo/evidencia.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

Estado favorable local y evidencia no sustituyen pruebas abiertas; nunca devuelve conformidad legal.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `{"estado":"PENDIENTE","pendientes":["staging"]}` |
| 2 | `{"estado":"PENDIENTE","pendientes":["control"]}` |
| 3 | `{"estado":"REVISIÓN_HUMANA","pendientes":[]}` |
| 4 | `{"estado":"PENDIENTE","pendientes":[]}` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Agrega criterio ANCI con NO_EJECUTADO y comprueba pendiente.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
