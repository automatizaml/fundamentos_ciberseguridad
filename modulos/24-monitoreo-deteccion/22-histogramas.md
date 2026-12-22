# Lección 22 — Histogramas clásicos/nativos, percentiles y SLO de latencia

[Índice](README.md) · [Anterior](21-promql-avanzado.md) · [Siguiente](23-cardinalidad.md)

## Desarrollo técnico

Classic histogram _bucket label le acumulativo, _count y _sum; +Inf=count. Observaciones .05,.08,.12,.18,.30s, límites .1,.2,.5 →[2,4,5,5]. ≤.2:4/5=80%. p80 interpolado .2 aunque cuarta real .18. Error depende ancho bucket y distribución. histograma.py retorna None cola infinita, no semántica exacta histogram_quantile.
~~~promql
histogram_quantile(0.95,
  sum by (job,le) (rate(aula_duration_seconds_bucket[5m])))
~~~
Mantener le, no sumar con límites diferentes sin análisis. No promedio de p95 entre hosts. Summary percentil cliente no agregable fácilmente. Native histograms representación/compatibilidad/queries distintas, verificar binario/backend. Para SLO 95% ≤300ms, usa bucket .3/total si límite exacto/población válida. Si p95 sube, segmenta ruta/dependencia. Units seconds; panel ms. RAG latencia total/subetapas, queue y streaming afectan TTFT y duración final. No mezclarlos. Buckets cerca objetivo, no arbitrarios; contar observaciones: n=1 no robusto. Prueba cola +Inf y no monotonía. Captura distribución sin payload.

## Práctica y evidencia

- [Laboratorio 18: histograma](laboratorios/18-histograma.md) · [Código](codigo/histograma.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R711, R714, R716 en el [catálogo de fuentes](../../docs/referencias.md).
