# Lección 14 — Identidad de archivo, hashes, firmas, reputación y provenance

[Índice](README.md) · [Anterior](13-fuentes.md) · [Siguiente](15-inventario.md)

## Desarrollo técnico

SHA-256 identifica bytes con alta resistencia a colisión para uso habitual. Igual hash de archivo asegura igualdad práctica de bytes con referencia, no seguridad semántica. Un archivo permitido puede tener vulnerabilidades o acciones inesperadas; uno que cambia legítimamente por update requiere reconcilio. Diferencia hash, firma criptográfica (quién firmó según cadena de confianza y política), provenance (origen y proceso build), reputación (observaciones de fuentes) y ejecución observada. Hash de contenido sensible puede facilitar reidentificación; no compartir huellas de secretos de baja entropía ni documentos privados. No subir muestras a servicios terceros sin autorización.

hashes.py usa bytes "aula documento" y baseline set de hash: APPROVED_BYTES si coincide, REVIEW_BYTES si un byte cambia. No escanea malware ni verifica firma. En supply chain, referencia digest y attestation con verificación aprobada, comprobar sujeto, builder, origen y política (M22). En ocurrencia, hash observado vincula evento con indicador, no confirma infección. Si FIM cambió config, correlaciona actor, release, ticket y autoridad. No abrir ejecutable desconocido ni descargar muestras; para reglas YARA usa texto artificial. Señal de reputación negativa puede estar obsoleta; valid_from/until y fuente determinan necesidad de revisión.

## Práctica y evidencia

- [Laboratorio 10: hashes](laboratorios/10-hashes.md) · [Código](codigo/hashes.py)
- [Laboratorio 16: evidencia](laboratorios/16-evidencia.md) · [Código](codigo/evidencia.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R784, R787, R789 en el [catálogo de fuentes](../../docs/referencias.md).
