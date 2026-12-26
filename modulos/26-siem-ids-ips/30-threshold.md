# 30. Threshold y suppression: efecto y límites

[Índice del módulo](README.md) · [Código relacionado](codigo/threshold.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de threshold y suppression: efecto y límites. **Prerrequisito:** M24-M25 y las secciones anteriores.

Coincidencias masivas inundan SOC. Threshold limita emisión según política; suppression filtra avisos, no dedup ni remedio causa. Suricata depende de type (limit/threshold/both...), count, seconds, track por origen/destino/regla y modo. En IPS, ciertas acciones drop/reject aplican a paquetes incluso cuando threshold limita avisos. No interpretar como "sólo bloqueo primeros N". Aula sólo alertas offline.

Modelo ventana fija floor(t/Δ), K por bucket: [0,1,2],K2,Δ10 → T,T,F; [9,10],K1 ambas por cruzar bucket. No reproduce algoritmo producto. Tracking IP compartida puede ocultar señales de otros tenants; supresión requiere alcance, expiry, owner y retest. Evitar permanente por defecto.

Objetivo señal útil con pérdida controlada, no bajar volumen arbitrariamente. Guardar matches si disponibles, emitidos y casos etiquetados, separar throttle de ingestión. Agrupar alerta legítima 2.000/h en caso con conteo/primer-último timestamp; referencia evidencia. Cambiar threshold en staging, test positivo/negativo/límite, observar CPU y revisar tras expiración.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a threshold.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R812 — [Suricata 8.0.7 thresholds](https://docs.suricata.io/en/suricata-8.0.7/rules/thresholding.html). Rate limit de alertas y acción IPS.
- R814 — [Suricata 8.0.7 EVE output](https://docs.suricata.io/en/suricata-8.0.7/output/eve/eve-json-output.html). Configuración y community ID.
