# Lección 40 — Matriz de confusión, precisión, recall, prevalencia y evaluación

[Índice](README.md) · [Anterior](39-calidad.md) · [Siguiente](41-capacidad.md)

## Desarrollo técnico

TP verdadero alertado, FP benigno alertado, FN perdido, TN. Precision=TP/(TP+FP), recall=TP/(TP+FN), FPR=FP/(FP+TN). No 100% sin denominador; None. Ground truth real incompleto, separar fixtures etiquetados de revisión histórica autorizada y operación. 10 casos reales hipotéticos en10.000, recall.9 da9, FPR.01 de9990 ≈100 falsos; precisión9/109≈8.3%. Buena sensibilidad puede saturar. Accuracy 99.9% de todo benigno no útil. Episodio/unidad/dedup/ventana. FN autorización crítico costoso, priorizar cobertura + triage no métrica sola.

evaluacion.py 5 entradas TP1 FP1 FN1 TN2, precision=.5, recall=.5,FPR=1/3. Cambia predicciones, calcula tradeoff; no rendimiento producción. Casos benignos adversos (deploy aprobado), positivos controlados, faltantes, reloj y schema. Registra regla/fuente/etiquetas/versiones/fecha. No probar comportamiento peligroso para fabricar detección. Retest tras cambio, medir tiempo triage y costo aviso. No ocultar falsos negativos por no tener etiquetas; documentarlos como desconocidos. Usar validación fuera de las mismas fixtures que calibraron regla.

## Práctica y evidencia

- [Laboratorio 29: evaluacion](laboratorios/29-evaluacion.md) · [Código](codigo/evaluacion.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R752, R693, R692 en el [catálogo de fuentes](../../docs/referencias.md).
