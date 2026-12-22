# Lección 29 — Loki: streams, labels, chunks, storage y multitenancy

[Índice](README.md) · [Anterior](28-grafana.md) · [Siguiente](30-logql.md)

## Desarrollo técnico

Stream conjunto labels, índice labels y chunks comprimidos. No indexa todas palabras en modelo base; consulta selecciona stream y filtra/parsea contenido. Alta cardinalidad streams pequeños y presión índice. env=lab,service=api,level=warn; request_id/actor no label. Structured metadata transporta atributos no indexados si schema/formato y versión compatibles. No auth_enabled=autenticación: proxy/gateway autentica y asigna tenant según identidad confiable. X-Scope-OrgID de cliente no autoridad por sí, no publicar Loki. Proteger queries, cifrado/retención/cuotas. Monolítico VPS para aula pequeña, no HA/durabilidad.

Retención chunks, índices, backend, copias y snapshots; borrar índice no todas copias. Query cost intervalo, series, contenido. No labels automáticos de JSON alta cardinalidad. Prueba atrasos/rechazos sin saturación. Loki operativo vs Wazuh indexer seguridad; objetivos superpuestos. Config Loki de referencia únicamente loopback, auth disabled sólo laboratorio aislado sin datos ni puerto publicado; nunca reutilizar producción. Ante storage externo, verificar soporte, claves y backup. Logs no archivo inmutable.

## Práctica y evidencia

- [Laboratorio 19: cardinalidad](laboratorios/19-cardinalidad.md) · [Código](codigo/cardinalidad.py)
- [Laboratorio 06: redaccion](laboratorios/06-redaccion.md) · [Código](codigo/redaccion.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R731, R732, R733, R736, R737 en el [catálogo de fuentes](../../docs/referencias.md).
