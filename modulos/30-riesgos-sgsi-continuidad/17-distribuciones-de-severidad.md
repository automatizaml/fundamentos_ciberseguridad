# 17 · Modelos de distribuciones: triangular, lognormal y escenarios discretos

**Competencia:** elegir representación por evidencia y consecuencias, no por conveniencia.

Una distribución describe posibles valores de pérdida y peso de cada valor. Escenario discreto: 70% eventos leves de 1 M, 25% severos de 10 M, 5% extremos de 80 M. Media=0,7×1+0,25×10+0,05×80=7,2 M. La mediana es 1 M, el percentil 95 con definición inversa de CDF es 10 M (justo acumulado 95%), y el promedio del peor 5% es 80 M. La separación muestra cola pesada relativa. En datos discretos, el percentil puede ocultar un salto.

## Triangular

Con mínimo a, moda m y máximo b (a≤m≤b), densidad lineal creciente a la moda y decreciente al extremo. Media=(a+m+b)/3, varianza=(a²+m²+b²−am−ab−mb)/18. Para a=2, m=5, b=20 millones, media 9 M: la moda 5 no es la media. La distribución no asigna probabilidad fuera del rango. Es apropiada como síntesis de estimación experta acotada, no prueba de límites. Si a=m=b usa constante. Valores inválidos deben rechazarse.

## Lognormal

Si log(X) es Normal(μ,σ²), X>0 y presenta asimetría positiva. Mediana exp(μ), media exp(μ+σ²/2). Con mediana 5 M y σ=1, media ≈8,24 M; percentil 95 ~=5 M×exp(1,64485)≈25,90 M. No hay máximo finito, lo que puede resultar irreal si existe cota física/contractual; trunca explícitamente con consecuencia sobre media y cola, no recorta silenciosamente. No estimes σ de un par de incidentes como si fuese estable.

Para elicitar, pregunta: «Entre eventos comparables, ¿qué pérdida solo sería superada en uno de veinte?». Dos cuantiles positivos p50 y p95 permiten σ=ln(p95/p50)/1,64485 bajo modelo lognormal, que luego debe confrontarse con otras estimaciones. No impongas lognormal si hay masa en cero o multimodalidad; los ceros por no evento se modelan mediante conteo separado.

## Selección y validación

Un evento leve y otro catastrófico pueden ser modos diferentes, mejor modelados como mezcla que una triangular amplia. Compara cuantiles, media, soporte, mecanismo físico y resultados de estrés. Valida contra datos fuera del ajuste cuando haya suficiente evidencia; si no hay, declara escenarios exploratorios.

**Práctica:** [distribuciones](laboratorios/L09-distribuciones.md). Calcula media y varianza triangular, parámetros lognormal y pérdida discreta. ¿Por qué cambiar la máxima de triangular altera incluso el valor esperado? Compara mediana, media, p95 sin afirmar que alguna familia es verdadera.
