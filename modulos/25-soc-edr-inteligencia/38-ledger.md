# Lección 38 — Control de ejecución, estados, versiones, CAS y auditoría de propuestas

[Índice](README.md) · [Anterior](37-soar.md) · [Siguiente](39-dependencias.md)

## Desarrollo técnico

Sistema de casos y automatización pueden recibir callbacks o usuarios concurrentes. Estado PROPOSED v1 se aprueba a APPROVED v2; segundo operador usando versión v1 no debe sobrescribir. Compare-and-swap con condición WHERE id=? AND version=? AND state=?, incrementa versión y devuelve filas afectadas; éxito si una fila, 0 stale. No confundir CAS con autorización: comprobar permisos y aprobación fuera de ledger. acciones.py SQLite in-memory ledger de propuestas: PROPOSED→APPROVED→SIMULATED→REVIEWED, no saltear, duplicate stale. Demo final version4 reviewed. Simulado significa registro, no endpoint contenido ni reconfigurado. No prueba concurrencia simultánea, crash recovery, audit append-only ni replicación.

Producción: transacción de persistencia, historial inmutable apropiado con actor/timestamp/idempotency key y hash de solicitud, control de concurrencia, referencias evidencias, firma/aprobación verificable y canal autorizado. En caso de timeout remoto, no marcar éxito ni hacer retry ciego; consultar resultado dentro de scope, reconciliar y escalar. Si aprobación expira, pedir nueva revisión. Rollback no es siempre inverso (datos borrados, sesión revocada), plan de recuperación y condición de aceptación. Medir tasa de fallas y stale, no permitir edición manual de final. Un control de workflow previene parte del riesgo operativo, no garantiza prevención de incidente. Probar skip y stale.

## Práctica y evidencia

- [Laboratorio 29: acciones](laboratorios/29-acciones.md) · [Código](codigo/acciones.py)
- [Laboratorio 02: casos](laboratorios/02-casos.md) · [Código](codigo/casos.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R756, R782, R759 en el [catálogo de fuentes](../../docs/referencias.md).
