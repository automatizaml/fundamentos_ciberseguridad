# Lección 29 — Versionado CTI, revocación, lifecycle y deduplicación durable

[Índice](README.md) · [Anterior](28-taxii.md) · [Siguiente](30-misp.md)

## Desarrollo técnico

Un indicador puede cambiar validez, confidence y markings. Guardar latest por id sin historia impide explicar por qué regla de ayer alertó. Guardar todas versiones y estado efectivo, auditar ingesta y source; revocado no volver a activo por llegada tardía de versión antigua. En STIX modified identifica versión según objeto; ejemplo local usa int simplificado. intelstore.py SQLite (id,version) PK, revisiones insertadas, mismo id/version y revoked distinto conflicto, query max(version) por id: a v2 revoked domina a v1 active aunque orden llegada invertido; b v1 activo. No implementa TTL, contenido completo, concurrency/ACL ni defensa contra actualización maliciosa. El filtro active es no revocado latest, debe sumar validity time y markings. En real política de revocación final y validación STIX; no permitir que una nueva versión reanime sin revisión apropiada. Mantener fuente verificable, separar embargo/tlp, last_seen y ingest timestamp.

Retrospectivo: si match hace 10 días y hoy indicador revocado, conservar contexto histórico, marcar obsoleto y revisar caso en lugar de borrar. TTL expira y no elimina original por defecto; política retención vigente. Reconciliar en SIEM/XDR con versión efectiva, no exportar todo dataset. Almacenar CTI pública y privada en colecciones distintas, acceso a tenants/owners. Consultas versionadas y logs de acceso. Probar conflicto y duplicado. No descargar CTI real.

## Práctica y evidencia

- [Laboratorio 22: intelstore](laboratorios/22-intelstore.md) · [Código](codigo/intelstore.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R774, R775, R780 en el [catálogo de fuentes](../../docs/referencias.md).
