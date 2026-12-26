# Guía técnica · Modelo de riesgo cuantitativo auditable de principio a fin

## Formulación de escenario

Falla de servicio hipotético que ocasiona pérdida incremental. Horizonte anual, moneda CLP de aula, perspectiva operador, excluye daños no monetizables (se reportan aparte). Unidad evento de disrupción, no alertas ni solicitudes. El modelo supone tasa Poisson constante λ=.6 y severidad triangular 2/5/20 millones (mín, moda, máx). No se ajustó a datos reales. Se usa pérdida compuesta, no reproducción de ninguna metodología propietaria.

## Descomponer frecuencia y magnitud

Un enfoque de análisis basado en factores (como las familias de métodos de análisis cuantitativo) puede separar frecuencia de oportunidades de que ocurra un evento, probabilidad condicional de que produzca pérdida y magnitud de consecuencias. Ejemplo ilustrativo: 12 incidentes de proveedor/año, fracción condicional de 0,05 que impacta servicio → tasa esperada .6/año bajo supuestos de exposición y thinning independiente. Si existe dependencia temporal, estimar frecuencia de pérdida directamente o usar modelo condicional. Desglosar pérdidas directas y efectos de terceros, no duplicar. No es implementación certificada de Open FAIR ni taxonomía formal.

## Cálculo analítico

μ=(2+5+20)/3=9 M. Var(X)=15,5 M² (millones al cuadrado). ALE=.6×9=5,4 M. Var(L)=.6×(15,5+81)=57,9 M², desviación 7,609 M. P(L=0)=exp(−.6)≈.54881.

## Simulación y validación

~~~bash
python3 -B codigo/demo.py ale
python3 -B codigo/demo.py monte-carlo
python3 -B codigo/demo.py convergencia
python3 -B codigo/demo.py cola
python3 -B codigo/integrador.py
~~~

Resultado observado Python 3.12.16, n=20.000, semilla 30: media CLP 5.338.344; VaR95 CLP 20.712.901; ES95 CLP 26.901.853; excedencia >20 M 5,445%, 1.089/20.000; intervalo Wilson 95% 5,139–5,768%; proporción cero 55,615%. El intervalo cuantifica variabilidad numérica bajo hipótesis iid del simulador, no incertidumbre causal o jurídica. Límite ficticio 5%: BREACH_MODEL. El error de la media respecto de ALE teórica es −61.656 (~−1,14%), no un sesgo demostrado. El máximo triangular de 20 M por evento no limita pérdida anual porque N puede ser >1.

## Comparar tratamiento

Si se reduce tasa 40% y severidad 30%: tasa objetivo .36, media 6,3 M, ALE 2,268 M, reducción 3,132 M. Costo anual 1 M; inversión 3 M; descuento de aula 10%, 3 años; VAN esperado de diferencia ~2,302 M. Para examinar cola objetivo, escalar a/m/b por .7 y λ por .6:

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import simulate,tail; print(tail(simulate(.36,1.4e6,3.5e6,14e6,20000,30),.95,20e6))'
~~~

Esta invocación se incluye en catálogo y se registra. Aun si baja excedencia, no implica implementación ni validación. Revisar si eficacia es realista y dependencias, tiempo de instalación y riesgos nuevos.

## Ampliar escenario

- Variar tasa por temporada (p.ej. meses cierre vs otros); si los conteos independientes por intervalos son Poisson, se suman tasas integradas, pero severidad puede diferir. 
- Incorporar evento común a servicios que comparten proveedor mediante variables condicionales, sin sumar costos duplicados.
- Evaluar sensibilidad de rango, escenarios extremos plausibles y parámetros inciertos. Con datos poco confiables, informar rangos y decisión robusta, no un decimal.
- Probar alternativas de transferencia con exclusiones explícitas; el modelo de deducible no representa contrato real.
- Documentar criterio de aceptación, autoridad y fechas. Rechazar el uso de ALE para compensar obligaciones críticas.

## Expediente de modelo

ID, propietario, versión, fuente de datos y fecha, unidad, hipótesis, distribución, código/seed/n, pruebas, resultados, sensibilidad, límites y fecha revisión. Probar con muestra conocida, tasa cero, severidad constante, p inválida, cola discreta y comparación a fórmula. Conservar resultado bruto en [JSON](../fixtures/integrador-resultado.json). Revisar antes de reutilizar para otro servicio. No ejecutar sobre sistemas externos.
