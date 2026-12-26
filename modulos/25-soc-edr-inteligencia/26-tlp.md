# Lección 26 — FIRST TLP 2.0, compartición, necesidad de saber y datos sensibles

[Índice](README.md) · [Anterior](25-confianza.md) · [Siguiente](27-stix.md)

## Desarrollo técnico

TLP es marcado de compartición, no cifrado ni clasificación legal completa. TLP:RED restringe a destinatarios originales; AMBER a organización y clientes con necesidad de saber para protegerse; AMBER+STRICT sólo organización; GREEN dentro de comunidad, no canales públicos; CLEAR distribución sin restricciones TLP, sujeta a otras obligaciones. Fuente puede fijar condiciones adicionales; pedir autorización para exceder círculo. No inferir licencia, GDPR/ley chilena, secreto comercial ni permiso de procesamiento. Un incidente puede contener datos personales aunque marcado CLEAR, entonces no se publica automáticamente.

tlp.py recibe clasificación, scope declarado y necessary/community. RED original True, RED organization False; AMBER+STRICT cliente False; AMBER cliente con necesidad True; GREEN público False; CLEAR público True sólo regla TLP. Modelo no autentica destinatarios, ni transfiere datos; dominio "community" debe definirse por fuente, no cualquier colega. Real gateway aplica controles de acceso, contrato, registro exportación y revisión por titular. Marca TLP 2.0 no se debe confundir con STIX 2.1 core markings históricas; integración requiere mapping documentado y soporte de extensión/objeto, no copiar campo arbitrario. Regla: comparten sólo indicadores permitidos y minimizados, no evidencias de clientes, tokens ni hashes de documentos. Al fusionar información, respetar la restricción aplicable más estricta y fuentes; no rebajar.

## Práctica y evidencia

- [Laboratorio 19: tlp](laboratorios/19-tlp.md) · [Código](codigo/tlp.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R776, R774 en el [catálogo de fuentes](../../docs/referencias.md).
