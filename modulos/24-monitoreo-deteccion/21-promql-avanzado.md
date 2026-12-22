# Lección 21 — PromQL II: agregación, matching, ratios ponderados y no-data

[Índice](README.md) · [Anterior](20-promql.md) · [Siguiente](22-histogramas.md)

## Desarrollo técnico

sum by(service,env) reduce otras dimensiones, without elimina nombradas. Operación binaria alinea labels; on e ignoring cambian matching, group_left/right permiten relaciones muchos-a-uno/uno-a-muchos con restricciones. Muchos-a-muchos aritmética suele error; no reparar sin comprender. Ejemplo:
~~~promql
sum by (job) (rate(aula_requests_total{outcome="error"}[5m]))
/
sum by (job) (rate(aula_requests_total[5m]))
~~~
Error serie ausente no devuelve 0 automáticamente; inicializa series de dominio conocido y test missing. Total=0 no SLI 100%. Comparación >0.01 sin bool filtra; con bool devuelve valores 0/1 para matching; en alerting los elementos presentes activan, por lo que bool sin filtro posterior error común. A 1/10=10%, B 1/990≈.101%; media 5,05%; global 2/1000=.2%. Mide global o peso igual según pregunta. Recording rules resultados reutilizables, no sustituyen fuente. Intervalo, labels, retención, stale. No promediar p95. Prueba series faltantes, reset, cero y label diferente en promtool (pendiente). slo.py modelo. Al agregar usuarios/tenants, no publicar granularidad por identidad.

## Práctica y evidencia

- [Laboratorio 17: slo](laboratorios/17-slo.md) · [Código](codigo/slo.py)
- [Laboratorio 19: cardinalidad](laboratorios/19-cardinalidad.md) · [Código](codigo/cardinalidad.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R713, R714, R715, R723 en el [catálogo de fuentes](../../docs/referencias.md).
