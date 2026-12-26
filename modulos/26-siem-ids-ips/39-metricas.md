# 39. Precisión, recall y sesgo de cobertura

[Índice del módulo](README.md) · [Código relacionado](codigo/medicion.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de precisión, recall y sesgo de cobertura. **Prerrequisito:** M24-M25 y las secciones anteriores.

Precision=TP/(TP+FP), recall=TP/(TP+FN) con población etiquetada, unidad (evento, intento, flujo, caso) y ventana. TN requiere unidad. Si analista revisa sólo alertas, FN queda subobservado; fixtures y muestras autorizadas independientes. Unknown separado. Sintético evalúa mecanismo no prevalencia.

100 unidades:8TP,12FP,2FN,78TN; precision40%,recall80%,FPR=12/90=13,33%. Predice todo positivo: recall alto, triage malo. Todo negativo: precisión indefinida, recall0 si positivos. Denominador0: no definido. Si otras20 sin label informar aparte.

Medir ingestión válida, cobertura, lag, pérdida, triage, backlog, rule/version, incidentes y costo. No optimizar precision ocultando fuentes. Antes/después por población consistente. Marcador verifica trayecto no detección amenaza real; unit tests no prueban regla nativa.

Alta requiere positivo/negativo, reproducibilidad, fuentes, permisos, costo, owner, rollback. Gate pendiente si faltan pruebas. Negativo debe haber entrado al pipeline, si no confunde no match y no dato.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a medicion.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R829 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada con gestión de riesgos.
