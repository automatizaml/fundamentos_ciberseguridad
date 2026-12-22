# Lección 41 — EPS, retención, dimensionamiento y FinOps

[Índice](README.md) · [Anterior](40-evaluacion.md) · [Siguiente](42-operacion.md)

## Desarrollo técnico

Costo agentes, CPU parse, egreso, réplicas, índice, storage, backup, consultas, on-call. GB decimal bruto =eps × bytes/evento ×86400 × días /1e9. 100eps×500B×30d=129.6GB; compresión.4×2 réplicas=103.68GB estimados sin índice/WAL/backup; medir compresión real. 20k series a15s=115.2M samples/día; bytes/sample TSDB y churn, no ratio fijo. Debug loop/schema nuevo multiplica. Límites fuente/tenant, tiers retención, presupuesto; no descartar auditoría crítica silenciosamente. Disco compartido afecta app, volúmenes y headroom. Réplica no backup, restore reglas/evidencia. Limita rango y concurrencia query.

VPS pequeño: métricas esenciales, logs seguridad/digest, no RAG completo. Comparar alojado/autogestionado por residencia, soporte, costo egreso y on-call, sin cotizar. Ubicación backups/logs M23. Práctica hipótesis, no mide ni recomienda producto. Si EPS se duplica manteniendo todo, bruto y comprimido duplican; no inferir memoria exacta. Dimensionar cola y peak aparte de media, retención de pruebas y de negocio según obligación. Evaluar umbral de alerta antes de llegar al disco lleno.

## Práctica y evidencia

- [Laboratorio 30: capacidad](laboratorios/30-capacidad.md) · [Código](codigo/capacidad.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R718, R737, R692 en el [catálogo de fuentes](../../docs/referencias.md).
