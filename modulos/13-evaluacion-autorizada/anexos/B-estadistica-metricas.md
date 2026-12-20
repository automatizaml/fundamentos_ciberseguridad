# Anexo B — Muestreo, triage y métricas

Desde la carpeta del módulo, abre una sesión interactiva en una VM propia aislada: `PYTHONPATH=codigo python3 -Bi anexos/preparacion.py`. Copia cada expresión en el prompt Python o consulta [preparación](preparacion.py). Todos son observaciones/cálculos de fixtures, no acciones sobre activos. Se ejecutaron con Python 3.12.16; resultados reales de aula. Valores de salida se representan mediante repr; None es N/D.

## Muestreo sin reemplazo

| Expresión | Propósito e interpretación | Resultado |
|---|---|---|
| `math.comb(10,3)` | Cantidad de muestras de 3 en 10 | `120` |
| `math.comb(9,3)` | Muestras sin único defecto | `84` |
| `mu.prob_omitir(10,1,3)` | Omisión exacta | `Fraction(7, 10)` |
| `float(mu.prob_omitir(10,1,3))` | Probabilidad decimal | `0.7` |
| `1-mu.prob_omitir(10,1,3)` | Probabilidad de detección | `Fraction(3, 10)` |
| `mu.prob_omitir(10,1,0)` | Ninguna observación | `Fraction(1, 1)` |
| `mu.prob_omitir(10,1,10)` | Censo | `Fraction(0, 1)` |
| `mu.prob_omitir(10,0,10)` | Ningún defecto supuesto | `Fraction(1, 1)` |
| `mu.prob_omitir(10,2,9)` | Selección que necesariamente incluye defecto | `Fraction(0, 1)` |
| `round(float(mu.prob_omitir(100,5,10)),6)` | Muestra inicial | `0.583752` |
| `round(float(mu.prob_omitir(100,5,44)),6)` | Antes de mínimo | `0.050736` |
| `round(float(mu.prob_omitir(100,5,45)),6)` | Mínimo para criterio | `0.046206` |
| `mu.n_minimo(100,5,F(1,20))` | Objetivo 5 defectos, alfa 5% | `45` |
| `mu.n_minimo(100,1,F(1,20))` | Defecto aislado | `95` |
| `mu.n_minimo(100,10,F(1,20))` | Diez defectos | `25` |
| `mu.n_minimo(100,5,F(1,100))` | Alfa 1% | `59` |
| `mu.n_minimo(100,5,F(1,10))` | Alfa 10% | `37` |
| `mu.n_minimo(50,5,F(1,20))` | Población menor | `22` |
| `mu.n_minimo(10,0,F(1,20))` | Objetivo imposible bajo D=0 | `None` |
| `mu.n_minimo(10,10,F(1,20))` | Todos defectuosos | `1` |
| `round((1-5/100)**45,6)` | Aproximación binomial | `0.09944` |
| `mu.muestra(["A1","A2","A3","A4"],2)` | Selección reproducible | `['A2', 'A4']` |
| `mu.muestra(["A4","A3","A2","A1"],2)` | Orden del marco no cambia fixture | `['A2', 'A4']` |
| `len(mu.muestra(list("abcdef"),6))` | Censo de IDs | `6` |

## Matriz de confusión y base rate

| Expresión | Propósito e interpretación | Resultado |
|---|---|---|
| `tr.metricas(9,99,891,1)["precision"]` | Precisión exacta | `Fraction(1, 12)` |
| `tr.metricas(9,99,891,1)["sensibilidad"]` | Sensibilidad | `Fraction(9, 10)` |
| `tr.metricas(9,99,891,1)["especificidad"]` | Especificidad | `Fraction(9, 10)` |
| `tr.metricas(9,99,891,1)["exactitud"]` | Exactitud | `Fraction(9, 10)` |
| `tr.metricas(9,99,891,1)["prevalencia"]` | Prevalencia | `Fraction(1, 100)` |
| `tr.metricas(90,90,810,10)["precision"]` | Prevalencia 10%, mismo detector | `Fraction(1, 2)` |
| `tr.metricas(450,50,450,50)["precision"]` | Prevalencia 50% | `Fraction(9, 10)` |
| `tr.metricas(0,0,990,10)["exactitud"]` | Siempre negativo | `Fraction(99, 100)` |
| `tr.metricas(0,0,990,10)["sensibilidad"]` | Siempre negativo no detecta | `Fraction(0, 1)` |
| `tr.metricas(10,990,0,0)["precision"]` | Siempre positivo | `Fraction(1, 100)` |
| `tr.metricas(0,0,10,0)["precision"]` | Sin alertas, N/D | `None` |
| `tr.metricas(0,0,10,0)["sensibilidad"]` | Sin positivos reales, N/D | `None` |
| `tr.metricas(10,0,0,0)["especificidad"]` | Sin negativos reales, N/D | `None` |
| `tr.metricas(0,0,0,0)["exactitud"]` | Sin población | `None` |
| `F(9,10)*F(1,100)/(F(9,10)*F(1,100)+F(1,10)*F(99,100))` | Bayes exacto | `Fraction(1, 12)` |
| `(9+99)*10/60` | Horas de revisión sintética | `18.0` |
| `len(tr.agrupar([alerta,replace(alerta,herramienta="B",evidencia="E2")]))` | Una clave de agrupación | `1` |
| `len(tr.agrupar([alerta,replace(alerta,build="B2")]))` | Separar builds | `2` |
| `len(tr.agrupar([alerta,replace(alerta,activo="A2")]))` | Separar activos | `2` |
| `len(next(iter(tr.agrupar([alerta,replace(alerta,evidencia="E2")]).values())))` | Conservar dos observaciones | `2` |

## Incertidumbre y cartera

| Expresión | Propósito e interpretación | Resultado |
|---|---|---|
| `tuple(round(x,6) for x in me.wilson(0,30))` | IC Wilson 0/30 | `(0, 0.113513)` |
| `tuple(round(x,6) for x in me.wilson(0,100))` | Mayor n | `(0.0, 0.036993)` |
| `tuple(round(x,6) for x in me.wilson(30,30))` | 30 éxitos no implica certeza | `(0.886487, 1.0)` |
| `tuple(round(x,6) for x in me.wilson(15,30))` | Proporción .5 | `(0.331541, 0.668459)` |
| `me.wilson(0,0)` | Sin muestra | `None` |
| `me.resumen([t],al.T0)["abiertos"]` | Abierto al inicio | `1` |
| `me.resumen([t],al.T0+timedelta(hours=1))["abiertos_vencidos"]` | Vencimiento inclusivo | `0` |
| `me.resumen([t],al.T0+timedelta(hours=2))["abiertos_vencidos"]` | Vencido | `1` |
| `me.resumen([t],al.T0+timedelta(hours=4))["cerrados"]` | Cierre pasado | `1` |
| `me.resumen([t],al.T0+timedelta(hours=4))["cumplimiento_cerrados"]` | Cierre tarde | `0.0` |
| `me.resumen([t],al.T0-timedelta(seconds=1))["abiertos"]` | Ticket futuro | `0` |
| `me.resumen([t],al.T0)["cumplimiento_cerrados"]` | Sin cierres | `None` |
| `me.resumen([replace(t,cerrado=t.vence)],t.vence)["cumplimiento_cerrados"]` | Cierre justo a plazo | `1.0` |

No interpretar valores de fixtures como evidencia jurídica, evaluación de un producto real, severidad CVSS calculada o permiso para ejecutar acciones externas.
