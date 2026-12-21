# Lección 35 — Presupuesto operativo, límites, cuotas y seguridad de consumo

[Índice](README.md) · [Anterior](34-snapshots.md) · [Siguiente](36-incidentes.md)

Costos cloud incluyen compute hora/mes, almacenamiento aprovisionado/uso, backup/snapshot, egress, IP, LB, DNS, logging, KMS/secret API, scanner y operaciones de DB/objetos según proveedor. Los precios y cuotas son variables; free tier no equivale a sin costo. Una cuenta con permiso de crear recursos sin límites puede sufrir gasto por error o abuso; presupuesto/alerta y cuotas de servicio ayudan, pero una alerta de billing no es necesariamente corte de gasto ni revocación. No habilitar servicios hasta revisar contrato, región, precios y límites actuales. Esta unidad usa unidades ficticias y no cotiza inversiones.

Ejemplo: compute 25, storage 10, egress 8, backup 5, logs 2 =50 unidades por período asumido. Umbral 80%=40 para alerta, 100%=50 excedido. No hay divisa ni precios reales. El script exige valores no negativos, recomienda sólo clasificación. En app de RAG, gasto de tokens, embeddings y llamadas externas puede exceder compute; cuotas por tenant/actor, rate limit, límite de tamaño, batch y retry con jitter acotado, presupuestos de herramientas. Evita retry infinito. En firma, correo y tamaño de PDF/retención causan almacenamiento/egress; estima crecimiento por tamaño medio×volumen×retención×factor copias. Ej. 1000 docs/día×5 MB=5 GB/día antes de versiones y copias; 30 días=150 GB, dos copias adicionales pueden multiplicar por 3. Es cálculo ilustrativo, no requisito real de tus clientes.

Etiqueta recursos por entorno/owner, asigna reportes, límites de aprovisionamiento y roles. Revisa alertas y deduplicación, pero no usar budget como única protección: egress, CPU, instancias inesperadas y logs crecen antes de recibir alerta. Planifica apagar/eliminar sólo recursos de fixture autorizados con retención/restore. No consultar facturación ni crear recursos cloud.

## Práctica y evidencia

- [Laboratorio 30: presupuesto](laboratorios/30-presupuesto.md) · [Código](codigo/presupuesto.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R685, R686, R687 en el [catálogo de fuentes](../../docs/referencias.md).
