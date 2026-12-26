# 34. Gate de auditoría y criterio de cierre

[Índice](README.md)

**Objetivo: convertir resultados en decisiones explícitas.**

## Desarrollo

El gate audit_gate verifica críticos elegidos antes de prueba, todos PASS, scope_ok y owner_review True. Si alguno no pasa o owner falta, HOLD; si todo pasa, REVIEW_CANDIDATE, no certificación ni autorización. La selección de críticos debe estar documentada con impacto/riesgo. No eliminar criterio crítico por no poder probar. No sustituir auditoría de toda arquitectura por el gate local del curso.

Caso 6 controles: A29-02 fail, A29-04 partial, A29-06 fail: críticos no PASS. Además owner false. Resultado HOLD. Aunque backup SQLite perfecto y tenant lab a/b positivos, faltan evidencia de revocación, independencia y upload gate. M28 gate de servicio y M29 gate de auditoría distintos: no confundir estado de control con negocio disponible.

Retest puede cambiar resultado de un control, pero actualizar gate exige todas las evidencias actuales y revisión; conservar histórico, scope y excepciones. El gate editorial local verifica 26 demos y 100 tests, no acredita seguridad productiva.

## Práctica y referencias

Ejercicio: añade aprobación y modifica crítico, verifica aún HOLD si falta otro. Referencias CSF, 53A.

[Fuentes oficiales](referencia/fuentes.md).
