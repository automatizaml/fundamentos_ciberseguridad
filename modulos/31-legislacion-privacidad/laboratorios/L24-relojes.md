# L24-relojes · Horas transcurridas UTC y fechas locales de referencia; revisión jurídica de cómputo.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L24-relojes
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L24_relojes -v
```

**Código:** [`relojes`](../codigo/regulacion.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

Horas en UTC y fechas locales separadas; alerta tardía visible, sin inventar plazo si no hay envío.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `{"alerta_limite":"2026-12-26T13:00:00-03:00","actualizacion_limite":"2026-12-29T10:00:00-03:00","alerta_tardia":false,"fecha_final_referencia":"2027-01-10","fecha_plan_oiv_referencia":null,"fecha_final_tras_gestion_referencia":null}` |
| 2 | `{"alerta_limite":"2026-12-26T13:00:00-03:00","actualizacion_limite":"2026-12-27T10:00:00-03:00","alerta_tardia":false,"fecha_final_referencia":"2027-01-10","fecha_plan_oiv_referencia":"2027-01-02","fecha_final_tras_gestion_referencia":null}` |
| 3 | `{"alerta_limite":"2026-12-26T13:00:00-03:00","actualizacion_limite":"2026-12-29T10:00:00-03:00","alerta_tardia":true,"fecha_final_referencia":"2027-01-10","fecha_plan_oiv_referencia":null,"fecha_final_tras_gestion_referencia":null}` |
| 4 | `"HOLD"` |
| 5 | `"HOLD"` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Prueba alerta omitida y cruce DST. Comprueba 3 horas reales; no interpretes fecha como resolución jurídica.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
