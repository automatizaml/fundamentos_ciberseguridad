# 23 · Tratamiento, costo de controles, eficacia y priorización

**Competencia:** comparar alternativas de evitar, reducir, compartir o retener sin convertir la economía en permiso para incumplir requisitos.

Evitar es dejar de realizar una actividad o cambiarla para eliminar ese escenario dentro del alcance; puede crear otro. Reducir cambia probabilidad, consecuencia o ambas. Compartir redistribuye parte de pérdidas mediante contrato/seguro, pero no transfiere toda responsabilidad o efectos sobre terceros. Retener implica decisión consciente, condiciones y revisión. Cerrar un riesgo como «aceptado» no equivale a aplicado ni a imposible.

## Economía simple

Si ALE actual 5,4 M, control reduce tasa 40% (λ=0,36) y severidad media 30% (μ=6,3 M), ALE objetivo=2,268 M; reducción=3,132 M. Costo anual recurrente 1 M; beneficio neto esperado 2,132 M sin inversión inicial. Reducción combinada 1−0,6×0,7=58%, no 70%, porque efectos se multiplican bajo premisa de actuación sobre factores distintos. Si dos controles actúan sobre la misma pérdida y dependen de la misma fuente, no asumas independencia ni suma de eficacias.

Para inversión C0=3 M, costo anual c=1 M, reducción esperada constante B=3,132 M, horizonte 3 años, tasa de descuento hipotética 10%, VAN=−C0+Σ(B−c)/(1+0,1)^t ≈2,30 M. La tasa no es una recomendación financiera; debe definirse con dueño y política contable. Incluye costos de operación, mantenimiento, formación, incidentes de cambio, salida y capacidad; modela beneficios con sensibilidad.

## Tratamientos obligatorios y portfolio

Primero filtra requisitos y riesgos no tolerables. Para alternativas factibles, considera beneficio, cola, disponibilidad de personas, dependencias, tiempo para implementar y riesgo nuevo. En un conjunto pequeño, enumerar subconjuntos permite comparar bajo presupuesto. Evita sumar beneficios de controles solapados; el objetivo de cartera puede ser no lineal. Un algoritmo de mochila es modelo de aula, no motor automático de decisión.

Un seguro ficticio con deducible d y límite m paga min(max(L−d,0),m) si todo el evento está cubierto; pérdida retenida=L−pago+prima. En realidad hay exclusiones, franquicias, obligaciones y endosos; no asumir cobertura. Evalúa impacto no cubierto y riesgo de contraparte.

**Práctica:** [tratamiento](laboratorios/L16-tratamiento.md), [cartera](laboratorios/L17-cartera.md) y [transferencia](laboratorios/L18-transferencia.md). Compara control costoso que satisface una restricción frente a otros de mayor VAN que no la satisfacen. Discute qué dato falta para asegurar beneficio. Fuente [IR 8286B](referencia/fuentes.md#r920).
