# Lección 11 — Cadena de custodia, hashes, checkpoints y conservación independiente

[Índice](README.md) · [Anterior](10-deduplicacion.md) · [Siguiente](12-linux-audit.md)

## Desarrollo técnico

Si administrador cambia archivo y recalcula checksum almacenado junto a él, nuevo hash coherente pero evidencia perdida. Cadena h_i=H(seq_i,h_prev,payload_i) detecta cambios internos, reordenamiento y huecos si verificador conoce checkpoint confiable. No detecta truncamiento por sí: prefijo válido. Checkpoint independiente autenticado con secuencia, hash, hora y fuente; separar escritor, custodio y lector. integridad.py compara prefijo y cadena reescrita con checkpoint anterior: rechaza ambos. No firma/MAC/anclaje externo/WORM, no no repudio. Varias fuentes requieren cadena por generación, reconciliación y checkpoint periódico; cubrir pérdida último intervalo.

Conservación: original protegido acceso mínimo, copia trabajo, integridad, fecha, autoridad, transferencias, retención y disposición. Backend de búsqueda no necesariamente archivo inmutable. Versionado/Object Lock M23 con restore. No depositar logs reales en repo. Incidente preservar necesario, minimizar y seguir procedimientos. Compare hash de copia autorizada, no la copie a chat. Prueba manipulación y reorden.

## Práctica y evidencia

- [Laboratorio 09: integridad](laboratorios/09-integridad.md) · [Código](codigo/integridad.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R692, R693 en el [catálogo de fuentes](../../docs/referencias.md).
