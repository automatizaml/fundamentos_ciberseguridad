# L08-derechos-plazos · Compara objetivo interno actual y fechas de referencia futuras.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L08-derechos-plazos
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L08_derechos_plazos -v
```

**Código:** [`derechos_plazos`](../codigo/privacidad.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

La salida actual es objetivo interno, no plazo de entrega; la futura referencia de fecha no valida prórroga.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `{"regimen":"actual","objetivo_interno":"2026-12-27","regla":"ART16_REVISAR_DOS_HABILES_SIN_PRONUNCIAMIENTO"}` |
| 2 | `{"regimen":"actual","objetivo_interno":"2027-10-15","regla":"ART16_REVISAR_DOS_HABILES_SIN_PRONUNCIAMIENTO"}` |
| 3 | `{"regimen":"futuro","fecha_referencia":"2027-11-14","regla":"PRONUNCIAMIENTO"}` |
| 4 | `{"regimen":"futuro","fecha_referencia":"2027-12-14","regla":"PRORROGA_REQUIERE_JUSTIFICACION"}` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Agrega año bisiesto y verifica aritmética; documenta transición y feriados aparte.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
