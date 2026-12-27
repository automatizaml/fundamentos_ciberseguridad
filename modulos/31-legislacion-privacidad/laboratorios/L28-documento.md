# L28-documento · Vincula digest, actor, versión e intención, sin firmar.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L28-documento
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L28_documento -v
```

**Código:** [`documento`](../codigo/evidencia.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

Digest de texto exacto y versión más intención; no prueba que actor es real.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `"CANDIDATO_A_REVISIÓN"` |
| 2 | `"HOLD"` |
| 3 | `"HOLD"` |
| 4 | `"HOLD"` |
| 5 | `"HOLD"` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Agrega cambio de un carácter y ausencia de fecha.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
