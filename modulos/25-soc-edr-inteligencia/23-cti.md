# Lección 23 — Inteligencia de amenazas: necesidades, ciclo, niveles y feedback

[Índice](README.md) · [Anterior](22-evidencia.md) · [Siguiente](24-indicadores.md)

## Desarrollo técnico

CTI convierte observaciones en conocimiento accionable: planificación (Priority Intelligence Requirements), recolección autorizada, procesamiento/normalización, análisis, distribución y feedback. Datos brutos son hechos/observaciones, información agrega contexto, inteligencia responde pregunta de decisión con relevancia y confianza. Estratégica orienta riesgo y recursos, operacional escenarios y prioridades, táctica comportamientos y mitigaciones, técnica indicadores y observaciones. Una lista de IP del día sin contexto no es inteligencia suficiente. Prioriza fuentes primarias, metodología, fecha, población y cobertura.

Ejemplo PIR para Firmatraza: ¿qué señales defensivas relevantes para cuentas de acceso y documentos deben priorizarse en los próximos cambios? Para Deepquery: ¿qué errores y eventos indican uso de herramienta fuera de scope sin leer prompts? Para Odoo: ¿qué vulnerabilidades publicadas afectan versiones instaladas con exposición confirmada? Cada PIR tiene owner, fuentes autorizadas, periodicidad, decisión esperada y criterios de revisión. No descargar feeds en este curso ni contactar terceros. CTI.py classifica source primary/secondary/unknown, freshness, applicability, corroboración y conflicto. CORROBORATED no implica verdad absoluta o probabilidad; lead only se valida, stale no acción automática. Feedback: ¿inteligencia mejoró cobertura, cambió prioridad, redujo tiempo o FP? Retirar indicadores obsoletos y revisar fuentes que generan ruido. Confianza y relevancia diferentes.

## Práctica y evidencia

- [Laboratorio 17: cti](laboratorios/17-cti.md) · [Código](codigo/cti.py)
- [Laboratorio 18: indicadores](laboratorios/18-indicadores.md) · [Código](codigo/indicadores.py)
- [Laboratorio 19: tlp](laboratorios/19-tlp.md) · [Código](codigo/tlp.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R759, R774, R780, R781 en el [catálogo de fuentes](../../docs/referencias.md).
