# Lección 25 — SLI, SLO, SLA, error budget y burn rate multiventana

[Índice](README.md) · [Anterior](24-exporters.md) · [Siguiente](26-reglas.md)

## Desarrollo técnico

SLI request-based = buenas/elegibles. Población: 401 esperado, cliente cancela, 200 con autorización errónea. Seguridad e integridad objetivos separados; crítica no tolerada por presupuesto. SLA contrato, SLO objetivo interno. 99,9% permite .1% malas en ventana; no equivalente al temporal M23. 10.000 solicitudes/100 malas: SLI99%, burn=.01/.001=10. Si persiste consume 10×. Burn alto un minuto con 2 requests puede ruido; combinar ventana larga/corta y denominador mínimo. 30d y burn14.4 durante1h: 14.4×1/720=2% presupuesto; corta verifica persistencia. Threshold depende operación.

slo.py None total0; no inventa disponibilidad. Compara short/long; no PromQL. Alerta seguridad grave no se cancela por budget. SLI backup (último restore probado), ingestión (eventos a tiempo), latencia (bucket). Deepquery éxito autorizado y denegación correcta 403 no fallo de seguridad. Cambia SLO99.9 a99.5 y calcula burn mismo error; define qué alerta requiere page vs ticket. Exige volumen y cobertura, no silencios para mejorar indicador.

## Práctica y evidencia

- [Laboratorio 17: slo](laboratorios/17-slo.md) · [Código](codigo/slo.py)
- [Laboratorio 18: histograma](laboratorios/18-histograma.md) · [Código](codigo/histograma.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R728, R726, R711 en el [catálogo de fuentes](../../docs/referencias.md).
