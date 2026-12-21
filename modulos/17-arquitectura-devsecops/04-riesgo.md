# 17.04 — Priorización de diseño, incertidumbre y riesgo residual

[Índice](README.md) · [Laboratorio D](laboratorios/D-riesgo.md)

**Objetivo:** evaluar hipótesis y seleccionar controles sin confundir una matriz ordinal con probabilidad cuantificada de riesgo.

El impacto de un incumplimiento se refiere a consecuencias en un contexto: qué dato, cantidad de recursos legítimamente accesibles, obligaciones, pérdida de integridad o interrupción podrían verse afectados. La plausibilidad se refiere a condiciones conocidas de exposición y controles; no es una probabilidad empírica salvo que haya un modelo calibrado y evidencia. En un portal multitenant, un incumplimiento del límite de datos puede ser crítico para un requisito de negocio aunque no haya CVE. CVSS mide severidad en un contexto definido; no asigna automaticamente prioridad a una amenaza de diseño aún no comprobada.

Usamos una matriz pedagógica 3×3, con valores ordinales 1,2,3 para impacto y plausibilidad:

| Impacto / plausibilidad | 1 | 2 | 3 |
|---|---|---|---|
| 1 | BAJO | BAJO | MEDIO |
| 2 | BAJO | MEDIO | ALTO |
| 3 | MEDIO | ALTO | CRITICO |

No multiplicamos calificativos ordinales y presentamos el resultado como riesgo económico. La tabla traduce combinaciones a decisiones de atención hipotéticas; los umbrales no son normas ni medición estadística. Si una dimensión es desconocida, el resultado es INCIERTO. No asignar cero a una dimensión que no se evaluó.

## Control propuesto vs control efectivo

Una hipótesis de impacto alto y plausibilidad alta da CRITICO. Diseñar una segregación y estimar que baja la plausibilidad puede producir un residual hipotético MEDIO. Sin evidencia del control, residual devuelve NO_VERIFICADO. Una evidencia PASA en el modelo permite registrar la estimación posterior del aula, no demostrar una reducción real o calibrar una probabilidad. El impacto puede seguir alto aunque la plausibilidad baje. Documentar alcance y fecha de revisión. Si la evidencia posterior es parcial, no dar crédito completo a todo el sistema.

La aceptación de riesgos supone dueño, requisito, alternativa, efecto esperado, plazo, revisión y criterios de revocación. Un desarrollador no convierte una amenaza crítica en baja por necesidad de liberar una funcionalidad. No se utiliza una matriz para sustituir controles obligatorios, por ejemplo identidad y aislamiento que el producto necesita. El objetivo es priorizar trabajo y preguntas, no sumar un "score global" sin contexto.

**Actividad:** crea tres escenarios ficticios con justificación cualitativa de impacto y plausibilidad. Cambia la etiqueta de evidencia de PASA a BLOQUEADO, y explica por qué el residual no se calcula como si el control hubiera funcionado. Referencias R273, R255 y módulo 15.
