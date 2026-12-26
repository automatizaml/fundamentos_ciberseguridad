# 27. Registro transaccional de evaluación y cierre

[Índice](README.md)

**Objetivo: evitar sobreescritura accidental de estado.**

## Desarrollo

Un equipo de auditoría puede tener dos revisores concurrentes. CAS actualiza registro sólo si id, tenant, estado y version esperados coinciden, devuelve rowcount. Si 0, revisar estado; no forzar. Un ledger no prueba integridad formal si actor puede reescribir DB, combinar control de acceso, auditoría independiente y cadena. 

Demo closure_ledger ejecuta SQLite en memoria. Inserta f1 a OPEN v0, UPDATE condicional lo cambia RETESTED v1. Repetición versión 0 y tenant b no cambian nada. Transacción posterior establece TEMP, falla ValueError sintético, rollback preserva RETESTED v1. Demuestra mecanismo transaccional, no cierre formal. No realiza cambio de servicios externos.

En un sistema de auditoría, incluir vínculo de evidencia, actor, hora, versión, aprobación y historial. Un cambio de hallazgo por API debe autorizarse por tenant y rol. Exportar informe por scope, no unir clientes. Cuando se modifica criterio, preservar versión inicial. 

## Práctica y referencias

Ejercicio: predecir rowcount y estado final. Referencia M18/M16.

[Fuentes oficiales](referencia/fuentes.md).
