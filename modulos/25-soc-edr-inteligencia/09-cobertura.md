# Lección 09 — Matriz de capacidades, ATT&CK, D3FEND y prueba de cobertura

[Índice](README.md) · [Anterior](08-capacidad.md) · [Siguiente](10-endpoint.md)

## Desarrollo técnico

ATT&CK organiza tácticas, técnicas y subtécnicas observadas, con estrategias de detección y componentes de datos; versión cambia. No es catálogo para ejecutar conductas, ni lista que garantiza cobertura. D3FEND organiza conceptos defensivos; vínculo conceptual requiere prueba concreta. Selecciona comportamientos relevantes a activos y prioriza detecciones defensivas: cambio de política sin ticket, acceso privilegiado fuera de alcance, pérdida de telemetría, anomalía de autorización. Mapea técnica sólo si fuente y comportamiento corresponden; evita copiar IDs no verificados. Una celda verde debe indicar qué se probó, fecha, entorno y límites.

cobertura.py clasifica seis requisitos: aplicabilidad, fuente, parser, positivo, negativo, dueño. Si fuente ausente, NO_TELEMETRY; parser no, NO_PARSER; sólo positivo sin negativo UNTESTED; owner ausente UNOWNED. VERIFIED_FIXTURE es evidencia local, no verified production. Cálculo ejemplo 12 casos definidos, 9 con fuente, 8 parseados, 6 positivo/negativo, 5 dueño: 5/12 =41,7% del universo aplicado; no "9/12 protegidos". Evita inflar denominador agregando técnicas no aplicables, documenta exclusiones. Revalidar tras cambio sensor, OS, parser, versión de regla, permisos y entorno. Regla publicada por comunidad no prueba operacional. Anexo de plantillas permite matriz por activo y fuente.

## Práctica y evidencia

- [Laboratorio 06: cobertura](laboratorios/06-cobertura.md) · [Código](codigo/cobertura.py)
- [Laboratorio 25: fixture_replay](laboratorios/25-fixture_replay.md) · [Código](codigo/fixture_replay.py)
- [Laboratorio 07: sensor](laboratorios/07-sensor.md) · [Código](codigo/sensor.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R760, R761, R762, R793 en el [catálogo de fuentes](../../docs/referencias.md).
