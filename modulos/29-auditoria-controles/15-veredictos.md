# 15. PASS, FAIL, PARTIAL, UNKNOWN y NA

[Índice](README.md)

**Objetivo: evitar que estados se vuelvan un falso semáforo.**

## Desarrollo

PASS: todas las determinaciones requeridas pasan con evidencia admisible; FAIL: al menos falla válida demuestra no cumplimiento; PARTIAL: hay positivas pero faltan requeridas, sin falla observada; UNKNOWN: sin evidencias concluyentes; NA: criterio no aplicable aprobado explícitamente. NOT_RUN se conserva a nivel prueba. No se puede equiparar PARTIAL a medio PASS ni UNKNOWN a FAIL sin política de evaluación explícita. Un NA no aprobado es UNKNOWN y se conserva en denominador.

El contrato control_verdict lista requeridas y resultados. Si pos PASS pero neg no ejecutado → PARTIAL. Si neg FAIL → FAIL incluso pos PASS. Si todas UNKNOWN/NOT_RUN → UNKNOWN. El código presupone que test verdict ya verificó evidence_status; no lo usar para datos de plataforma sin validación.

En el integrador 6 criterios, dos PASS, dos FAIL, uno PARTIAL y uno UNKNOWN. No exigir 100% para declarar toda organización segura ni definir scores de ISO. Gate de críticos falla si cualquiera no PASS (además scope y owner).

## Práctica y referencias

Práctica: añade resultado faltante y observa cambio, sin eliminar pruebas requeridas. Referencias 53A; taxonomía propia de aula.

[Fuentes oficiales](referencia/fuentes.md).
