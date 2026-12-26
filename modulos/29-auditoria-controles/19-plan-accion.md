# 19. Remediación, SLA interno y due dates

[Índice](README.md)

**Objetivo: convertir hallazgos en resultados verificables.**

## Desarrollo

Plan de acción incluye causa o hipótesis, owner, fecha objetivo, dependencia, fondo/tiempo, control transitorio, riesgo residual, procedimiento de cambio, retest y criterio de cierre. Un plazo interno no es obligación legal. El código deadline compara UTC y considera overdue sólo después de vencimiento; exacto due sigue OPEN según convención de aula. CLOSED_VERIFIED evita cargar backlog cerrado, pero exige evidencia aprobada.

Si hallazgo tiene alto impacto y owner carece de recursos, escalar gestión de riesgo, no modificar fecha sin razón. Conservar fecha original y revisada. Separar SLA de mitigación, corrección y verificación. Cambio desplegado no implica cierre. Si se requiere plataforma nueva, no declarar «resuelto por ticket» sin prueba. 

Ejemplo: problema de permiso backup, owner DevOps revisa política en staging, negativo writer no borra historial, positivo writer crea copia permitida, restaurador recupera, registrar evidencia y fecha. Si negativo falla, volver OPEN y preservar evidencia. En producción no ejecutar procedimientos de cambio de esta unidad.

## Práctica y referencias

Consolidación: plan de dos hallazgos C-02 y C-06 e indicador de atraso sin datos reales. Referencias 53A, M16.

[Fuentes oficiales](referencia/fuentes.md).
