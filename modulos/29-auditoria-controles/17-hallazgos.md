# 17. Construcción de un hallazgo sólido

[Índice](README.md)

**Objetivo: transformar una falla en un informe accionable.**

## Desarrollo

Hallazgo: criterio esperado, condición observada, referencia de prueba válida, alcance, impacto y causa (si probada), recomendación, owner y estado. Evitar adjetivos vagos («sistema inseguro») y acusaciones. Diferenciar incumplimiento probado, debilidad de diseño y limitación de evaluación. Un desconocido puede ser brecha de cobertura o hallazgo de ausencia de evidencia si eso constituye criterio formal, pero no afirmar falla técnica específica sin prueba.

Ejemplo: C-02 exige que sesión revocada no lea objeto. En staging ficticio se observa OK cuando esperaba DENY. Evidence e-fail-02, versión, rol y ámbito. Impacto potencial: una identidad revocada podría acceder a objeto en condiciones probadas; no afirmar exposición real. Recomendación: revisar autorización/revocación y retest positivo/negativo; owner API. Causa no establecida, no inventarla. 

El modelo finding exige campos no vacíos y crea OPEN_REVIEW. No valida la verdad de texto; responsabilidad independiente. Mantener evidencia minimizada y referencias restringidas. 

## Práctica y referencias

Ejercicio: redacta hallazgo para backup fuente verificada pero independencia desconocida: mejor «cobertura pendiente» vs «backup destruido». Referencias NIST 800-115 y 53A.

[Fuentes oficiales](referencia/fuentes.md).
