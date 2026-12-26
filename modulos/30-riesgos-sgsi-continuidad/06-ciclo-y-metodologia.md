# 06 · Diseñar una metodología repetible de gestión de riesgos

**Competencia:** diseñar reglas antes de evaluar escenarios para permitir comparaciones y evitar sesgos.

Un registro de riesgos no constituye una metodología. Necesita reglas de identificación, análisis, evaluación, tratamiento y monitoreo. Dos analistas deben poder explicar diferencias utilizando las mismas escalas y datos. No se exige que siempre coincidan; sí que sus discrepancias sean trazables. Adopta un método proporcional a la magnitud de la decisión: cualitativo para triage; cuantitativo para inversión, riesgo de cola y capacidad; evaluación más rigurosa si el resultado es irreversible.

## Ciclo práctico

1. Fijar contexto, objetivos, horizonte (por ejemplo, próximos 12 meses), unidades y límites.
2. Identificar servicios, activos, dependencias, amenazas y debilidades con entrevistas y evidencia autorizada.
3. Escribir escenarios delimitando evento, alcance, denominador y tipos de pérdida.
4. Estimar riesgo inherente y actual, considerar evidencia, rango e incertidumbre.
5. Contrastar con criterios de aceptación preaprobados, no cambiar criterios para que cuadre el resultado.
6. Elegir tratamiento, responsable, recursos, plazo y resultado objetivo.
7. Validar la operación del control, recalcular con evidencia y decidir sobre residual.
8. Monitorear cambios, incidentes, KRI, vencimientos y actualizar aprendizaje.

El método distingue análisis (qué distribución o escala describe el riesgo) de evaluación (si esa magnitud satisface los criterios). Un 5% anual es descriptivo; «no aceptable» es normativo frente a un límite aprobado. En ningún caso una matriz o motor automatizado sustituye la autoridad humana.

## Ejemplo: cambio de riesgo por evidencia

Se cree que el proceso recupera cualquier documento en 2 horas, por configuración de backup. En un ejercicio se restaura la base en 1 h, pero faltan objetos de la misma versión. Se generan dos resultados: duración del paso DB y fracaso del criterio integral. El riesgo actual debe reevaluarse. No se disminuye impacto porque una subprueba aprobó. Se asigna un tratamiento para respaldos coherentes, se fija una prueba integral y se revisa la eficacia tras repetirla.

## Cadencias y disparadores

El riesgo material requiere revisión frecuente, y todos requieren disparadores de cambio. No basta una revisión anual si cambia el proveedor de identidad, el esquema de autorización, la cantidad de clientes o el volumen de datos. El método define también cuándo retirar un riesgo: evidencia de que ya no aplica, cambio de alcance o fusión justificada; nunca borrarlo para mejorar la métrica.

**Práctica:** versiona una metodología v1 de dos páginas con criterios, roles, escalas, evidencia y cadencias. Crea v2 por cambio de horizonte; conserva resultados anteriores y explica qué comparaciones ya no son válidas. Relaciona con [ISO 31000](referencia/fuentes.md#r909), [ISO/IEC 27005](referencia/fuentes.md#r913) y [NIST SP 800-30](referencia/fuentes.md#r917).
