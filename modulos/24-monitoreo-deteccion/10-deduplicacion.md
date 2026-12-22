# Lección 10 — Identidad, replay, ventanas de deduplicación y conflictos

[Índice](README.md) · [Anterior](09-entrega.md) · [Siguiente](11-integridad.md)

## Desarrollo técnico

ID cliente no autoridad única: fuente autenticada, generación, ID durable y hash payload. Dos fuentes producen "1" legítimamente. Replay exacto cuenta una vez, no alerta por entrega. Mismo ID/payload distinto bug, colisión o manipulación; no preferir último. dedup.py diccionario clave fuente+evento, SHA-256 JSON claves ordenadas. Elimina diferencia por orden de claves, no normaliza todos tipos/Unicode/números, no JCS. Hash no autentica. En distribuido estado compartido/particionado, TTL dedup mayor que atraso de replay medido, storage acotado y garantía al reinicio. Si TTL expira antes de recuperar cola, duplicado reaparece; indefinido memoria crece.

Tres eventos distintos y dos replay: regla recibe cinco pero tres episodios. Umbral cuatro cambia tras dedup. Mismo ID outcome success nuevo: no esconder, registrar conflicto sin payload. Distinguir dedup eventos, alertas y notificaciones. Agrupar notificación no elimina evidencia. Un cambio de schema puede alterar hash aunque semántica equivalente; fijar contrato canónico. Probar source distinto y claves reordenadas.

## Práctica y evidencia

- [Laboratorio 08: dedup](laboratorios/08-dedup.md) · [Código](codigo/dedup.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R692, R696 en el [catálogo de fuentes](../../docs/referencias.md).
