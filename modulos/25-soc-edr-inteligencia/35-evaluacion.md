# Lección 35 — Evaluación de detecciones: precisión, recall, episodios y falsos negativos

[Índice](README.md) · [Anterior](34-deteccion-codigo.md) · [Siguiente](36-decisiones.md)

## Desarrollo técnico

M24 desarrolla matriz de confusión. En SOC, evaluar por episodio, no por número de alertas: diez alertas del mismo caso no diez TP. Ground truth parcial y resolución humana sesgada; si no sabemos, unknown, no marcar como TN. medicion.py recibe id único y truth (True/False/None), pred bool. 5 filas: TP1 FP1 TN1 FN1 unknown1 ⇒ precision.5 recall.5; unknown 1 separado. Precision TP/(TP+FP), recall TP/(TP+FN); sin denominador None. Si 1 evento grave en 1000, FPR1% entre 999 genera ~10 FP; incluso recall100% precisión ~9%. No optimizar accuracy de mayoritaria. Evaluar costo de FP/FN, tiempo triage, coverage, aplicación y turno. Si unknown alertados altos, mejorar investigación y calidad; no rebajar sensibilidad automáticamente.

Supongamos regla v1 100 casos: 8 TP, 12 FP, 2 FN, 78 TN. Precision40%, recall80%; v2 9 TP, 6 FP, 1 FN, 84 TN ⇒60%,90% suponiendo mismas cohortes. No comparar sin igual denominador, versión, población, calendario, fuente y ground truth. Validar fuera de fixtures calibradas y cambios de schema. No ensayar ataques para obtener verdad: usar evento sintético, tabletop, simulación inocua y controles de prueba aprobados. Cierre requiere retest y evidencia de regla/owner. Definir abstención y escalamiento para no observar. No medir éxito SOC sólo por alert count.

## Práctica y evidencia

- [Laboratorio 26: medicion](laboratorios/26-medicion.md) · [Código](codigo/medicion.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R760, R759, R756 en el [catálogo de fuentes](../../docs/referencias.md).
