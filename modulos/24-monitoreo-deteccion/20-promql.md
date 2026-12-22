# Lección 20 — PromQL I: selectores, instant/range vectors, rate e increase

[Índice](README.md) · [Anterior](19-scrape.md) · [Siguiente](21-promql-avanzado.md)

## Desarrollo técnico

Consulta instantánea valor por serie en tiempo evaluación; range query evalúa expresión entre start/end con step; range vector metric[5m] muestras de cada serie en ventana. Step del panel no la ventana de cálculo. Selector filtra labels; =,!=,=~,!~. No regex amplia/sin alcance. Ejemplos pendientes engine:
~~~promql
up{job="aula-api"}
sum by (job) (rate(aula_requests_total[5m]))
sum(increase(aula_requests_total[1h]))
absent(up{job="aula-api"})
~~~
rate aproxima promedio por segundo counter, increase total extrapolado ventana, irate dos muestras recientes y volátil. Suficientes muestras, resets, extrapolación. counter.py (0,10),(10,30),(20,2),(30,12) incrementos20+2+10=32, 32/30≈1,067/s. No exacto PromQL rate; extrapola bordes y reset no observado puede perder incremento. Nunca sumar counters primero y rate agregado: otro proceso puede esconder reset. Rate por serie, después sum. Panel error/total necesita matching y denominador; no forzar cero ausencia. Motor lookback/staleness; muestra vieja no estado actual. Contrasta targets, edad y reglas. No consultas a servidor real.

## Práctica y evidencia

- [Laboratorio 16: counter](laboratorios/16-counter.md) · [Código](codigo/counter.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R713, R714, R715 en el [catálogo de fuentes](../../docs/referencias.md).
