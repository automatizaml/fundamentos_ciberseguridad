# 33. Pérdida de paquetes, contadores y rendimiento

[Índice del módulo](README.md) · [Código relacionado](codigo/perdidas.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de pérdida de paquetes, contadores y rendimiento. **Prerrequisito:** M24-M25 y las secciones anteriores.

Packet loss disminuye visibilidad. Contador acumulado kernel_drops no pérdida por periodo. Delta actual-anterior para sensor/época/definición iguales; caída contador reset/unknown. Semántica kernel_packets/drops cambia según backend/versión; ratio modelo usa handled y dropped disjuntos, no equivalencia universal.

A handled90,dropped10 →10%; B ambos0 →indeterminado, no0%. Prev10 cur1 reset. Revisar NIC, decoder, reassembly gaps, memcap, flow emergency, CPU por hilo y disco EVE. Hilo saturado con CPU promedio baja: distribución/flow pesado. Incrementar memory cap sin planificación consume RAM/swap; no ajustar offload/interfaz/captura en producción por gráfica.

Rendimiento no sólo Mbps: PPS, bursts, reglas, app-layer, logging. EVE puede ser cuello aunque detector rápido. Medir con fixture, luego piloto autorizado, tasa y percentiles, pérdida/cobertura. No generar carga real. Priorizar análisis de salud antes de tuning de reglas.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a perdidas.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R816 — [Suricata 8.0.7 packet capture](https://docs.suricata.io/en/suricata-8.0.7/performance/packet-capture.html). Distribución de flujos.
- R817 — [Suricata 8.0.7 performance analysis](https://docs.suricata.io/en/suricata-8.0.7/performance/analysis.html). Salud, CPU y counters.
- R818 — [Suricata 8.0.7 rule management](https://docs.suricata.io/en/suricata-8.0.7/rule-management/index.html). Ciclo de reglas.
