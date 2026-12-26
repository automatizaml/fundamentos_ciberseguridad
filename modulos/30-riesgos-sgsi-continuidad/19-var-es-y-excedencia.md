# 19 · Percentiles, VaR, Expected Shortfall y curvas de excedencia

**Competencia:** medir riesgo de cola sin confundir percentil con pérdida máxima ni promedio.

Sea L pérdida anual no negativa. F(x)=P(L≤x). VaR al nivel α se define como inf{x:F(x)≥α}; en muestra empírica ordenada de n observaciones, usa índice ceil(αn)−1. No uses por defecto interpolación de percentiles si buscas inversa empírica. Si VaR95=CLP 20 M, no afirma que L será menor a ese monto en todos los años ni que las pérdidas del 5% peor sean 20 M.

Expected Shortfall ESα promedia cuantiles en el tramo superior (α,1]. Para muestra, toma masa 1−α del final, ponderando fracción de la observación frontera. Esto evita sesgo en datos discretos con empates; no es simplemente E[L|L>VaR] ni E[L|L≥VaR], porque pueden tener masas distintas de 5%. Para muestra [0,0,1,3,10] y α=0,7, tamaño de cola 1,5: VaR=3, ES=(10+0,5×3)/1,5≈7,667. P(L>3)=1/5; P(L≥3)=2/5. 

| Año simulado (ordenado) | L (millones CLP) |
|---|---:|
| 1–2 | 0 |
| 3 | 1 |
| 4 | 3 |
| 5 | 10 |

## Curva de excedencia

La curva EP(x)=P(L>x) es decreciente. Su forma permite leer qué presupuesto excede cierto nivel de probabilidad. Distingue estrictamente > de ≥: para cierres y umbrales, igualdad importa. El capítulo 05 fija convención. Reporta junto con n, seed, horizonte, población y supuestos.

VaR no es en general subaditivo en distribuciones discretas: dos riesgos individualmente con probabilidad 4% de pérdida de 10 y en otro caso 0, independientes, tienen VaR95=0 cada uno. Agregados, P(cero)=0,9216, por lo que VaR95=10. No sumar percentiles para obtener capital ni «riesgo total». Para pérdidas integrables, ES posee mejores propiedades de coherencia bajo su definición integral, pero también depende del modelo.

## Interpretar decisión

Si el apetito es P(L>20 M)≤5%, el VaR puede aproximar el criterio, pero los átomos y límites requieren evaluar directamente excedencia. ES aporta información sobre magnitud condicional extrema. Reporta también probabilidad de cero, media y escenarios de estrés. No mezcles costos del control con pérdidas si el límite se definió antes del costo; si necesitas costo total, declara L+gasto.

**Práctica:** [cola](laboratorios/L11-cola.md): comprueba tie, fracción de cola, umbral igual y α inválido. Usa [Monte Carlo](laboratorios/L10-monte-carlo.md) para generar percentiles 90/95/99; explica por qué ES99 necesita más iteraciones que mediana.
