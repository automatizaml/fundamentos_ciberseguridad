# 20. Excepciones, compensatorios y aceptación de riesgo

[Índice](README.md)

**Objetivo: comprender por qué excepción no es PASS.**

## Desarrollo

Una excepción reconoce no cumplimiento bajo condiciones, duración y responsable formal, justificación, control compensatorio verificable, riesgo residual y revisión. No usarla para ocultar brechas o para declarar conformidad. NA difiere: criterio no aplica, no falla conocida cubierta por excepción. La aceptación debe corresponder al dueño con autoridad, no al auditor de modo implícito.

El código exception valida vencimiento, owner, compensating y reviewed. Resultado ACCEPTANCE_REVIEW es candidato a revisión, no aceptación real. Vencimiento exacto EXPIRED. Si no hay control compensatorio o aprobación, HOLD. Aun aceptada la excepción, hallazgo técnico permanece FAIL según criterio hasta retest; reporte puede separar estado riesgo y estado del control. 

Caso Softland legado: requisito de versión soportada no se demuestra. Plan de modernización con fabricante; aislamiento y restricciones autorizadas como compensatorios potenciales. No afirmar que compensan adecuadamente sin pruebas. Excepción corta, revisión y criterios; no desactivar seguridad ni operar fuera de política.

## Práctica y referencias

Ejercicio: diseñar excepción ficticia y probar expiración. Referencias CSF Govern; M30 previsto.

[Fuentes oficiales](referencia/fuentes.md).
