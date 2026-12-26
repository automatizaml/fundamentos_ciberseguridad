# 22 · Sensibilidad, incertidumbre de parámetros y análisis de estrés

**Competencia:** descubrir qué supuestos dominan la decisión y evaluar escenarios alternativos.

Un análisis de sensibilidad cambia un factor a la vez conservando el resto; un análisis de escenarios cambia conjuntos coherentes; simulación de parámetros refleja incertidumbre explícita. No son lo mismo. En ALE λμ, sensibilidad local a λ es μ y a μ es λ. En elasticidades porcentuales, ambas son 1. Sin embargo, si la tasa puede variar 10× y la severidad solo 20%, la tasa domina rango de ALE.

## Tabla de tornado manual

Base λ=0,6 y μ=9 M → ALE=5,4 M. Valores hipotéticos:

| Factor | Bajo | Alto | ALE bajo | ALE alto |
|---|---:|---:|---:|---:|
| tasa λ | 0,2 | 1,2 | 1,8 M | 10,8 M |
| severidad media | 6 M | 15 M | 3,6 M | 9 M |
| ambos adversos | 1,2 y 15 M | — | — | 18 M |

Los límites individuales no son intervalos de confianza. Cambiar dos factores simultáneamente produce interacción multiplicativa. Si la severidad incluye tiempo de recuperación y el aumento de tasa satura equipo, una dependencia estructural puede hacer peor resultado. En análisis de estrés, prueba hipótesis extremas plausibles, aunque no asignes frecuencia; no confundas con percentil.

## Incertidumbre anidada

Para tasa λ incierta, modela distribución de parámetros (ejemplo triangular 0,2/0,6/1,2). Extrae λ en la capa exterior, luego simula años condicionales. Distingue distribución predictiva (mezcla) de distribución de indicadores condicionales (por ejemplo, incertidumbre de ALE=λμ). El código de aula usa una capa exterior para calcular ALE y un ejemplo predictivo. No mezcla posterior sin declarar significado. Si el objetivo es riesgo de un año, se integra sobre λ; si el objetivo es saber confianza en política, se informa qué fracción de parámetros admisibles podría exceder límite.

## Decisión robusta

Si una acción tiene beneficio esperado neto positivo bajo todas las hipótesis y satisface límites, el argumento es más robusto. Si cruza frontera al variar un parámetro no medido, solicita medición de ese parámetro y registra decisión reversible/temporal. Las restricciones críticas no se postergan solo porque falte cálculo.

**Práctica:** [sensibilidad](laboratorios/L14-sensibilidad.md) y [incertidumbre](laboratorios/L15-incertidumbre.md). Ordena factores por amplitud de impacto y cambia rangos; no uses correlación artificial ni concluyas precisión clínica/financiera.
