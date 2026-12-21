# Lección 28 — Deriva de infraestructura, idempotencia, cambios y aprobación

[Índice](README.md) · [Anterior](27-state.md) · [Siguiente](29-disponibilidad.md)

Drift es discrepancia entre configuración deseada (código versionado) y efectiva (API, runtime, evidencia), causada por cambios manuales, automatización externa, defaults de proveedor, actualizaciones o incidentes. Puede ser adaptación autorizada o desviación riesgosa. Un diff identifica diferencia, no razón; decide owner y proceso. Si DB quedó públicamente accesible pero código dice private, cambiar code para que coincida "actual" justificaría una exposición sin análisis. Si operador aplicó regla de emergencia autorizada, registrar fecha, razón, compensatorio, expiración y reconciliar por cambio revisado.

El script compara diccionarios de cuatro estados: missing esperado no observado, extra no esperado, changed valor distinto, coincidencia implícita. Ejemplo db.public False→True, region no observado, extra nuevo. No consulta state/API y no aplica remedio. Evita auto-remediación destructiva: si regla firewall elimina acceso admin, recuperación requiere consola y owner; si remueve endpoint legítimo, disponibilidad se afecta. Define policy-as-code preventiva, detectiva y corrección manual/planned con canary. Idempotencia significa repetir operación con mismo resultado esperado bajo condiciones, no garantía contra cambios concurrentes.

En IaC un plan puede indicar reemplazo de recurso aunque nombre parecido permanezca; DB, IP, discos y llaves pueden sufrir pérdida o downtime. Revisa actions, lifecycle, dependencias, unknown y backups; no tratar no-op como "seguro" si security baseline faltante. Cuando se incorpore manualmente recurso existente, procedimiento import y comparación requieren revisión específica, no ejecutar contra cuenta real. Usa plan de rollback y prueba de recuperación (módulo 21).

## Práctica y evidencia

- [Laboratorio 25: drift](laboratorios/25-drift.md) · [Código](codigo/drift.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R662, R663, R668 en el [catálogo de fuentes](../../docs/referencias.md).
