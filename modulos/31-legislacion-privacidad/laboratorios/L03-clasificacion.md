# L03-clasificacion · Clasifica campos conocidos del catálogo de fixture, no registros reales.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L03-clasificacion
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L03_clasificacion -v
```

**Código:** [`clasificacion`](../codigo/privacidad.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

El diccionario es clasificación limitada; campos nuevos no se asumen inocuos.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `{"correo":"PERSONAL"}` |
| 2 | `{"salud":"SENSIBLE"}` |
| 3 | `{"biometria":"ESPECIAL_REVISAR"}` |
| 4 | `{"nuevo":"REVISAR"}` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Añade un campo de salud derivado; documenta revisión y añade catálogo sintético.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
