# Lección 43 — Caso Firmatraza: firma, auditoría documental y multitenancy

[Índice](README.md) · [Anterior](42-operacion.md) · [Siguiente](44-deepquery.md)

## Desarrollo técnico

Arquitectura ficticia: proxy status/latencia agregada; API audit document.upload, policy.check, signature.request/completed, document.access/denial; worker cola/retry/duración; storage acceso objeto y KMS metadata uso. No documento, RUT, contenido firma, email, URL temporal, token o hash baja entropía como label. Original/evidencia de firma gestor protegido, no Loki. Matriz tenant-a→doc-a success esperado; tenant-b→doc-a denied esperado, success anomalía control. Actor pseudónimo, acción, tenant servidor, clase objeto, decisión/policy version, ID opaco bajo autorización. Alertas: workflow firma incompleto, rol no autorizado, cambio política, cola vieja, backup, cruce tenant, pérdida audit. Log success no validez jurídica firma.

Panel volumen estado, duración firma, workers, storage errores, último restore, entrega mail agregada sin dirección. Audit→app→storage ID, timestamp, coherencia; meta-monitor independiente, backup/retención separados. pipeline.py, integridad.py, auth.py, redaccion.py. Probar canario y aviso sin documento. Diseñar acceso lector operativo sin permiso evidencia de firma; admin despliegue no puede borrar auditoría. Revisión de control negativo y de no-data, no inspección real.

## Práctica y evidencia

- [Laboratorio 01: pipeline](laboratorios/01-pipeline.md) · [Código](codigo/pipeline.py)
- [Laboratorio 06: redaccion](laboratorios/06-redaccion.md) · [Código](codigo/redaccion.py)
- [Laboratorio 09: integridad](laboratorios/09-integridad.md) · [Código](codigo/integridad.py)
- [Laboratorio 10: auth](laboratorios/10-auth.md) · [Código](codigo/auth.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R692, R696, R736, R719 en el [catálogo de fuentes](../../docs/referencias.md).
