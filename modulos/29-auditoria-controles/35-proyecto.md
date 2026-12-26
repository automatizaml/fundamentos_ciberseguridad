# 35. Proyecto integrador: auditoría de extremo a extremo

[Índice](README.md)

**Objetivo: producir informe técnico y plan de mejora reproducibles.**

## Desarrollo

Caso ficticio: api-a, db-a y backup-a. Seis criterios locales A29-01 a 06. Tests modelo: permisos PASS; revocación FAIL; restore e integridad PASS; backup source PASS/independence NOT_RUN; log-health UNKNOWN; upload-gate FAIL. Los resultados de fixtures son inventados; sólo las pruebas SQLite de tenant/backup y ledger ejecutan motor real de aula, no confundirlos con verificación de aplicación.

Ejecutar integrador. Pares 6, estados 2 PASS,2 FAIL,1 PARTIAL,1 UNKNOWN; cobertura 4/6, aprobación 2/6 aplicables, 2/4 concluyentes. Críticos A29-02/04/06 → HOLD. Explicar cada criterio. Comparar snapshot exacto 2 filas, origen posterior3, integridad ok; b/d1 diferente a a/d1 y accesos cruzado/guest denegados en modelo. 

Entregable: autorización ficticia, matriz, prueba con expected/observed/ref, evidencia, denominadores, dos hallazgos de falla y una brecha, priorización, plan/owner/due, retest sugerido, limitaciones, declaración de no auditoría de sistemas reales. Proponer próxima campaña de staging con controles pendientes. 

## Práctica y referencias

No cambiar recursos reales ni ejecutar pruebas no autorizadas. Referencias 53A, CSF Profiles, M27–28.

[Fuentes oficiales](referencia/fuentes.md).
