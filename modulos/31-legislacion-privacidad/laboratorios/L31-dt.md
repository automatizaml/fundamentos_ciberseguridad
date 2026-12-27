# L31-dt · Checklist sintético de evidencias; no equivale a pronunciamiento DT.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L31-dt
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L31_dt -v
```

**Código:** [`dt`](../codigo/evidencia.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

Lista de requisitos observables, no interpretación del criterio laboral.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `[]` |
| 2 | `["autorizacion_previa"]` |
| 3 | `["correo_personal_final"]` |
| 4 | `["acceso_directo","acceso_trabajo","autorizacion_previa","cobertura","correo_personal_final","impresion","inalterabilidad","papel","ratificacion"]` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Marca entrega final desconocida; añade prueba de correo no corporativo en staging.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
