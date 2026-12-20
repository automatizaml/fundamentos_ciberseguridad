# Evaluación integradora (100 puntos)

[Volver al módulo](README.md). Evaluación sobre fixtures propios. La entrega puede ser un informe Markdown y las salidas no sensibles de las pruebas; no usar activos o documentos reales. Tiempo orientativo 6–10 horas (no pilotado). Resolver antes de abrir las soluciones.

| Bloque | Puntaje | Entrega verificable |
|---|---:|---|
| A. Autorización y RoE | 14 | Completar plantillas 01 y 08; justificar autoridad, exclusiones y ventana UTC; demostrar cuatro decisiones negativas y cambio obsoleto. |
| B. Diseño y trazabilidad | 12 | Diagrama de activos y flujos y matriz de 8 casos con control, método, build, fixture, previo/esperado, observación y estado. Separar existencia y eficacia. |
| C. Muestreo y cobertura | 14 | Resolver N=100,D=5,alfa=0,05; mínimo y prueba matemática. Comparar D=1, muestreo deliberado y Wilson 0/30; calcular métricas de un plan con 28 casos aplicables. |
| D. Oráculos, límites y recuperación | 12 | Tabla de respuestas/efectos con seis estados; ejecutar guardia, probar cuota, parada y concurrencia. Definir parada y recuperación de servidor propio. |
| E. Evidencia y triage | 14 | Generar paquete de aula, verificar exactamente, rechazar falta/modificación/adición; interpretar matriz de confusión del módulo y agrupar observaciones sin perder evidencias. |
| F. Pruebas de control efectivas | 14 | Ejecutar laboratorio HTTP K y SQLite L, interpretar antes/después, estado vs efecto; explicar limitaciones de identidad/infraestructura y proponer regresión. |
| G. Priorización y hallazgo | 10 | Clasificar dos casos de contexto distinto (candidato y confirmado) y elaborar hallazgo H1; separar CVSS, EPSS, KEV y riesgo; tratamiento con dueño y fecha. |
| H. Informe y retest | 10 | Integrador Q, JSON/CSV equivalente, retest concluyente e inconcluso/regresión, informe con denominadores, versiones, evidencia y limitaciones. |

**Criterios críticos:** 80/100 orientativo y ningún defecto crítico. Críticos: ignorar exclusión, ejecutar fuera de autorización, copiar datos reales, tratar timeout/indeterminado como aprobación, declarar cierre sin retest, reportar CVSS o EPSS inventado como real o afirmar conformidad/seguridad total. Corregir ítem crítico antes de aprobar, independientemente del puntaje.

## Escenario cuantitativo fijo

Plan de 30 casos, dos no aplicables justificados previamente, 14 pasan, cuatro fallan, tres indeterminados, dos bloqueados y cinco pendientes. Calcula cobertura, tasa de aprobación y expone denominadores. Con 1000 fixtures, TP=9, FP=99, TN=891, FN=1, calcula precisión, sensibilidad, especificidad y prevalencia. No inferir rendimiento de herramienta real.

**Entrega final:** documento de RoE v1 y propuesta, matriz, 2–3 evidencias sintéticas de ejemplo, cálculo y explicación, informe técnico y ejecutivo con retest y riesgos no evaluados. Incluye comandos, versiones y resumen de suite.
