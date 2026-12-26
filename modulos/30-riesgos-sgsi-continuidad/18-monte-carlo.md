# 18 · Simulación Monte Carlo: del escenario a miles de años virtuales

**Competencia:** implementar un modelo de pérdida compuesto, entender sus algoritmos, reproducirlo y comprobar supuestos.

Un modelo probabilístico completo es una receta generativa: especifica cómo se generan eventos y pérdidas. Monte Carlo aproxima su distribución mediante repeticiones pseudoaleatorias. No se simulan ataques ni servicios; cada iteración representa un año sintético. La nube de resultados no es evidencia empírica del futuro: refleja lo que se asumió.

~~~mermaid
flowchart TD
 A[Fijar tasa, severidad, horizonte y seed] --> B[Repetir año simulado]
 B --> C[Muestrear N eventos]
 C --> D[Muestrear severidad de cada evento]
 D --> E[Sumar pérdidas del año]
 E --> F[Guardar total]
 F -->|n años no completos| B
 F --> G[Media, cuantiles, probabilidad de exceder y cola]
~~~

## Algoritmo Poisson y severidad

Para tasas pequeñas/medianas, el algoritmo multiplicativo de Knuth genera U independientes uniformes en [0,1); empieza con producto p=1 y contador 0, multiplica hasta p≤exp(−λ), devuelve contador−1. Para λ=0 se retorna 0. Este algoritmo requiere aproximadamente λ+1 uniformes; para λ grande puede ser ineficiente y exp(−λ) podría subdesbordar. El código de aula limita λ≤30 por componente y usa suma de Poisson independientes para tasas mayores solo si se diseña explícitamente. No se usa como biblioteca estadística de producción.

La severidad triangular se muestrea con la biblioteca random, parámetros a,b,m. Es importante pasar moda en la posición correcta (random.triangular(low, high, mode)). Se usa un generador local random.Random(seed), no el RNG global; se preservan semilla, versión y cantidad de iteraciones. No es un generador criptográfico, no debe usarse para OTP.

## Pseudocódigo

~~~python
for year in range(n_years):
    count = poisson(rng, rate)
    total = 0.0
    for event in range(count):
        total += rng.triangular(min_loss, max_loss, mode_loss)
    annual_losses.append(total)
~~~

Por ejemplo, λ=0,6 y triangular de 2/5/20 M. ALE analítica 0,6×9=5,4 M/año. P(L=0)=exp(−0,6)≈54,88% porque severidad positiva. En 20.000 años virtuales la media debería acercarse a 5,4 M y fracción sin pérdida a 0,5488, con error Monte Carlo. El resultado será exacto solo para mismos código, parámetros y versión RNG; no hay que exigir igualdad a esperanza teórica.

## Comprobar simulador

1. Tasa 0 produce todos ceros.
2. Severidad constante k produce pérdidas múltiplos de k.
3. Media observada se contrasta con teórica en tolerancia razonable.
4. Semilla fija reproduce la lista en la misma ejecución.
5. Valores NaN/inf, negativos o orden inválido se rechazan.
6. Se evalúa convergencia y variación entre semillas.

**Práctica:** ejecuta [Monte Carlo](laboratorios/L10-monte-carlo.md) y compara con fórmula. Luego aumenta n y cambia el extremo b; examina en capítulo siguiente qué ocurre con estimaciones de cola. Código [modelos](codigo/cuantitativo.py).
