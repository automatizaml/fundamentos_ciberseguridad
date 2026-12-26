# 20 · Convergencia, error Monte Carlo y riesgo del modelo

**Competencia:** distinguir estimación numérica precisa de hipótesis válidas.

Por ley de grandes números, con observaciones iid de esperanza finita, media muestral converge a esperanza. Para estimador de media, error estándar aproximado s/√n donde s es desviación muestral. Para proporción de excedencias p̂, SE≈√(p̂(1−p̂)/n); un intervalo normal puede fallar cerca de 0/1 o con pocos excedentes. Usa Wilson para una proporción bajo ensayos independientes, o intervalo exacto. Si las simulaciones comparten una variable global por todas las iteraciones, no son iid y la fórmula puede fallar.

## Ejemplo

En 10.000 años virtuales se observan 500 pérdidas>umbral, p̂=5%. SE≈0,00218, es decir 0,218 puntos porcentuales. Un IC normal aproximado 95% sería 4,57–5,43%. No es prudente certificar cumplir límite 5% en ese escenario. Con cuatro veces n, el SE baja a la mitad. La precisión de modelo sigue siendo independiente de la incertidumbre sobre tasa, severidad y dependencias.

Para riesgo de probabilidad 0,001, 10.000 simulaciones producen unos 10 excedentes en media; estimación de cola será inestable. Interpreta cero como ausencia en muestra, no imposibilidad. Para cuantiles y ES, evalúa estabilidad usando semillas independientes, o bootstrap de años iid cuando proceda. Bootstrap de una distribución que omitió la cola no inventa eventos que el modelo excluyó.

## Riesgo del modelo

| Fuente de error | Ejemplo | Respuesta |
|---|---|---|
| numérico | pocas iteraciones, índice de VaR erróneo | pruebas, convergencia |
| parámetros | tasa basada en 1 incidente | rangos o posterior |
| estructura | supuesta independencia | escenarios comunes |
| datos | detección incompleta | medir cobertura |
| uso | extrapolar pyme ficticia a empresa real | indicar población y límites |

La cifra puede tener seis decimales y carecer de validez. Redondea según precisión útil; conserva resultados brutos y metadatos. Un informe debe poder explicar qué cambiaría la decisión si una hipótesis se mueve.

## Experimento

[convergencia](laboratorios/L12-convergencia.md) ejecuta escenarios con 1.000, 5.000, 20.000 años y misma familia/semillas definidas; muestra SE media, excedencia y Wilson. No garantiza disminución monotónica del error específico. Repite con semillas distintas y observa variación. Si se necesita decidir en frontera y el error del modelo es más grande que error Monte Carlo, invierte esfuerzo en evidencia, no en más simulaciones.
