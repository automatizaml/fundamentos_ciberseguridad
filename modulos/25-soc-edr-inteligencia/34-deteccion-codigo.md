# Lección 34 — Detección como código: reglas, revisión, pruebas y publicación

[Índice](README.md) · [Anterior](33-retrohunt.md) · [Siguiente](35-evaluacion.md)

## Desarrollo técnico

Cada regla debe tener id, versión, hipótesis, fuente/esquema, alcance, condición, datos requeridos, severidad justificada, excepciones, falsos positivos conocidos, owner, tests y runbook. Repositorio versionado con revisión; los datos son fixtures y no logs de producción. Pipeline CI valida sintaxis, tests positivos/negativos, seguridad de datos, mapeo de campos, no deploy automático a producción. Una regla aprobada debe primero staging y shadow, verificar cobertura y ruido; luego promoción autorizada, monitoreo rendimiento y rollback. No copiar reglas que describen conducta ofensiva sin entender semántica; aquí regla inocua sobre resultado de autorización sintético.

fixture_replay.py cuatro eventos, condición tenant=target AND kind=authorization AND result=unexpected_allow. En ta sólo a; tb sólo c; b expected deny no match, d backup no match. La etiqueta unexpected_allow es evaluación de un contrato independiente, no presunción de actor. El mecanismo no genera solicitudes ni evalúa RLS real. La misma regla con campo outcome distinto no funcionaría: mapeo de schema importa. Para Sigma, formato portable no garantiza conversión backend; incluir fixture del mapeo y control negativo. Para YARA, patrón de bytes (anexo) sobre texto inofensivo; match representa indicador, no malware. Mantener casos positivos y benignos separados del test de campo ausente, ruido, replay, versión y tenant. Revisar cambios por equipos y registrar por qué se desactiva alerta, no borrar evidencias.

## Práctica y evidencia

- [Laboratorio 25: fixture_replay](laboratorios/25-fixture_replay.md) · [Código](codigo/fixture_replay.py)
- [Laboratorio 26: medicion](laboratorios/26-medicion.md) · [Código](codigo/medicion.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R783, R760, R784 en el [catálogo de fuentes](../../docs/referencias.md).
