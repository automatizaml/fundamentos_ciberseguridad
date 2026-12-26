# 16. Indicadores de auditoría y denominadores

[Índice](README.md)

**Objetivo: informar desempeño sin confundir aprobación y cobertura.**

## Desarrollo

Para estados de control, n aplicables = total menos NA aprobados. Cobertura concluyente=(PASS+FAIL)/n; aprobación aplicables=PASS/n; aprobación concluyentes=PASS/(PASS+FAIL). Cada métrica responde pregunta diferente. Con 2 PASS,2 FAIL,1 PARTIAL,1 UNKNOWN: n=6; cobertura 4/6=66,7%; aprobación aplicable 2/6=33,3%; aprobación concluyentes 2/4=50%. Un dashboard que sólo reporta 50% omite que un tercio conserva falta evidencia. Si denominador cero, None, no 100%.

No ponderar sin definir unidades y propósito. Un control crítico fallido no debe quedar escondido por promedio de muchos menores. Separar severidades, edad, due date, owner, estado, riesgo residual y tendencia por version. No comparar tasas de dos auditorías con cambios de población sin reconciliar criterios. Evitar score único comercial de «seguridad 90%».

Ejemplo People Analytics: cobertura de evaluación y resultados de evaluados son distintos; mostrar ambos y población. Aplicar misma disciplina. 

## Práctica y referencias

Ejercicio: agrega NA aprobado y UNKNOWN, recalcula y justifica denominadores. Referencia CSF Organizational Profiles y métricas propias.

[Fuentes oficiales](referencia/fuentes.md).
