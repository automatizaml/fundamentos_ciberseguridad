# Lección 06 — Colas de trabajo, asignación, idempotencia y concurrencia

[Índice](README.md) · [Anterior](05-priorizacion.md) · [Siguiente](07-metricas.md)

## Desarrollo técnico

Las herramientas generan muchas alertas sobre un mismo episodio; separar alert_id de case_id. Debe existir asignación atómica, porque dos analistas pueden reclamar mismo caso. Cola por (prioridad, antigüedad, ID); duplicado de ID no crea asunto nuevo; si ID mismo pero datos distintos requiere reconciliación y log de conflicto (el ejemplo sólo rechaza duplicado). Prioridad estricta puede producir starvation: agregar escalamiento por edad con owner y override auditado. Acusar recibo no resuelve. Medir en curso, pendiente, blocked y antigüedad máxima.

cola.py usa SQLite on-disk temporal con PK y dos conexiones. BEGIN IMMEDIATE adquiere intención de escritura y selecciona caso sin owner ordenado. UPDATE condicionado a owner IS NULL y COMMIT; rollback ante excepción. Prueba dos conexiones secuenciales: urgente primero, bajo segundo, vacío; no prueba carreras multihilo, lock timeout ni lease. En producción registrar claim_time, lease/renovación, requeue autorizado y actor autenticado. Si worker muere, no se olvida caso; diseñar recuperación de asignación. Operación sobre estado de expediente, no endpoints. Control de carga y scope por tenant en DB real, transacciones, acceso mínimo. Evita retry automático de contención por el mero hecho de que ticket sigue pendiente.

## Práctica y evidencia

- [Laboratorio 04: cola](laboratorios/04-cola.md) · [Código](codigo/cola.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R759, R756 en el [catálogo de fuentes](../../docs/referencias.md).
