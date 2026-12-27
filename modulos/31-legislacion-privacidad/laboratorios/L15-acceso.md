# L15-acceso · Autoriza objeto por tenant y rol mediante SQL parametrizado en memoria.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L15-acceso
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L15_acceso -v
```

**Código:** [`acceso`](../codigo/privacidad.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

SQL evalúa tenant y objeto juntos; rol de soporte no autoriza por defecto.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `"CANDIDATO_A_REVISIÓN"` |
| 2 | `"HOLD"` |
| 3 | `"CANDIDATO_A_REVISIÓN"` |
| 4 | `"HOLD"` |
| 5 | `"HOLD"` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Prueba tenant B con DOC-A y rol correcto.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
