# 29. Auditoría de detección, logs y respuesta

[Índice](README.md)

**Objetivo: evaluar señales, cobertura, calidad y acción.**

## Desarrollo

Un sistema SIEM activo no garantiza cobertura. Inventariar fuentes, heartbeat, identidad y versiones; reconciliar eventos, gaps, retención, latencia y privacidad. M26/28 incluyen fixtures y métricas. Probar alerta con un marcador benigno de aula, negativo operación normal, fuente perdida, duplicado y conflicto. No generar ataques ni activar respuesta destructiva. 

Un control de respuesta exige owner, procedimiento aprobado, alcance, decisión, evidencia, rollback y tabletop. No se valida por recibir correo automático; comprobar flujo de expediente, prioridad, evidencia, retest y revisión. Evitar datos privados en SIEM y tickets. 

Criterio A29-05 log-health UNKNOWN en integrador; no hay evidencia concluyente. Informar faltante, no decir que monitor falla necesariamente ni que funciona. Si un criterio exige registro de salud con frecuencia, falta de registro mismo puede constituir hallazgo específico. 

## Práctica y referencias

Ejercicio: diseña matriz de tres fuentes, observación de latencia y gap, relación con M24. Referencias CSF Detect/Respond, M24–28.

[Fuentes oficiales](referencia/fuentes.md).
