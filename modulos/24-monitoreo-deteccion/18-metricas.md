# Lección 18 — Series temporales, gauges, counters, histogramas y unidades

[Índice](README.md) · [Anterior](17-docker.md) · [Siguiente](19-scrape.md)

## Desarrollo técnico

Serie = nombre + conjunto completo de labels. Sample = valor/timestamp, no fila relacional genérica. Counter acumulativo aumenta salvo reset; gauge sube/baja (RSS, cola); histograma clásico buckets le acumulativos, _count/_sum; summary cuantiles en cliente y límites ventana. Distingue instantáneo, delta y tasa/s. Nombra unidades base seconds, bytes, _total; no mezclar ms y s.

~~~text
# HELP aula_requests_total Solicitudes ficticias
# TYPE aula_requests_total counter
aula_requests_total{outcome="success"} 97
aula_requests_total{outcome="error"} 3
~~~
exposicion.py emite texto Prometheus dos series y parse restringido; no parser general, HTTP endpoint, OpenMetrics negotiation ni librería cliente. Comprueba newline final, dominio, forma. En real librería cliente, endpoint privado y registry proceso; gunicorn/multiproceso necesita estrategia soportada. Counter no se suma entre tiempos sin incremento. Gauge espacio libre puede caer, rate no describe un gauge general; derivada si pertinente. status_class 2xx/4xx/5xx label acotado; path concreto/UUID/usuario/timestamp serie por ocurrencia. Autorización por operación y decisión sin tenant ilimitado. Prueba contador error >total rechazado; decidir si error es fallo de servicio o rechazo correcto.

## Práctica y evidencia

- [Laboratorio 15: exposicion](laboratorios/15-exposicion.md) · [Código](codigo/exposicion.py)
- [Laboratorio 16: counter](laboratorios/16-counter.md) · [Código](codigo/counter.py)
- [Laboratorio 18: histograma](laboratorios/18-histograma.md) · [Código](codigo/histograma.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R711, R712, R695 en el [catálogo de fuentes](../../docs/referencias.md).
