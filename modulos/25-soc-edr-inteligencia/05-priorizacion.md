# Lección 05 — Triage: impacto, confianza, severidad, criticidad y orden de atención

[Índice](README.md) · [Anterior](04-workflow.md) · [Siguiente](06-cola.md)

## Desarrollo técnico

Severidad de señal estima gravedad técnica, confianza estima solidez de hipótesis, impacto negocio depende de activos, tenant y continuidad, prioridad es orden de trabajo. Un evento de bajo confidence en infraestructura crítica puede necesitar revisión urgente sin declarar incidente. Un match confirmado de falso positivo no tiene mismo impacto que violación de autorización. La política local debe ser visible; no transformar un score arbitrario en probabilidad. CVSS severidad de vulnerabilidad, EPSS predicción (lección 32), no prioridad de alerta por sí.

El modelo prioridad.py usa 0..4 por impacto, confianza, criticidad y exposición; score=3I+2C+2A+E+4 si evidencia activa. Override P1 si activa e impacto≥3, P2 si score≥21, P3≥10, P4 resto. Es un borrador de aula deliberado, no estándar. Si I4/C2/A4/E3 activa, score31 y P1. Otro caso severo sin evidencia activa puede P2; eso no significa seguro. Evalúa cómo cambiar ponderación altera atención. Un caso de privacidad con una sola evidencia fuerte puede exigir escalamiento inmediato aunque no volumen. No mezclar confianza con gravedad ni bajar score para mejorar KPI. Triage urgente requiere definir tiempo de ack y escalamiento, contacto, evidencia mínima y autoridad. Separar revisión urgente de acción disruptiva. Explica por qué el puntaje se calcula con escalas ordinales, no se interpreta como métrica probabilística.

## Práctica y evidencia

- [Laboratorio 03: prioridad](laboratorios/03-prioridad.md) · [Código](codigo/prioridad.py)
- [Laboratorio 05: sla](laboratorios/05-sla.md) · [Código](codigo/sla.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R756, R759, R778 en el [catálogo de fuentes](../../docs/referencias.md).
