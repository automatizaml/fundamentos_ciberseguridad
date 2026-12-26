# 13 · Probabilidad, frecuencia y horizonte temporal

**Competencia:** convertir correctamente entre probabilidad y tasa bajo supuestos explícitos, no tratar eventos/año como porcentajes.

Si un incidente puede ocurrir a lo sumo una vez al año, una variable Bernoulli B toma valor 1 con probabilidad p y 0 con 1−p. Su esperanza es p eventos/año. Si el evento se puede repetir, contar sucesos es distinto de estimar la probabilidad de que ocurra por lo menos uno. Un proceso Poisson ideal de tasa λ constante por año tiene conteo N con P(N=k)=exp(−λ)λ^k/k!, E[N]=Var(N)=λ. Supone incrementos independientes, tasa constante en el período y eventos individuales; no es universal para seguridad, donde hay campañas, estacionalidad y agrupaciones.

## Derivación

P(N≥1)=1−P(N=0)=1−exp(−λ). Si λ=0,5/año, probabilidad ~39,35%, no 50%. Si λ=3/año, probabilidad ~95,02%, no 300%. Invirtiendo, λ=−ln(1−p) para 0≤p<1 y bajo el mismo modelo. Para horizonte t años, λt. Para p anual=0,2 y misma tasa, probabilidad en un trimestre es 1−(1−0,2)^(1/4) ≈ 5,43%. Dividir p por cuatro es aproximación cuando p es pequeño. Es peligroso escalar linealmente probabilidades altas.

| λ eventos/año | P(al menos uno) | E[N] en 90 días (365 días/año) |
|---:|---:|---:|
| 0,1 | 9,52% | 0,0247 |
| 0,5 | 39,35% | 0,1233 |
| 1 | 63,21% | 0,2466 |
| 3 | 95,02% | 0,7397 |

## Exposición y unidad de observación

Si hay 200.000 documentos/año y tasa de error por documento 1/100.000, la frecuencia esperada de errores es 2/año si los ensayos tienen misma probabilidad. P(al menos un error), bajo independencia, es 1−(1−0,00001)^200000 ≈ 86,47%. Un error de código en una versión puede afectar muchos documentos, rompiendo independencia. Entonces el escenario quizá debe ser «un despliegue introduce error sistémico» con severidad de lote, no un Bernoulli por documento. Confundir unidad produce falsa precisión.

Una tasa observada (ej. 2 eventos en 4 años) y una probabilidad subjetiva son estimaciones, no propiedades inmutables. Registra período, exposición, cobertura de detección y cambios. Con datos de diferentes servicios, no sumes tasas sin examinar si los eventos son disjuntos.

## Práctica y errores

[Laboratorio de frecuencia](laboratorios/L04-frecuencia.md): verifica conversiones, p=0, rechaza p=1 y valores no finitos. Cambia horizonte y compara exacto vs aproximación. Responde: ¿qué probabilidad anual corresponde a 0,2 eventos/mes? ¿Qué ocurre si la tasa crece en fin de mes? Modela por intervalos y usa tasa integrada, si el supuesto Poisson no homogéneo es razonable. Consulta [NIST IR 8286A](referencia/fuentes.md#r919).
