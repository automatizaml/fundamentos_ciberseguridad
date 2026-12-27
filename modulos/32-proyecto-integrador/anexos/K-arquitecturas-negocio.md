# Tres casos de negocio y backlog de implementación

## Caso A · Firma y gestor documental
Un portal de contratos necesita evidencia y entrega, no sólo almacenamiento. Documento tiene tenant, origen, versión objeto/hash, categoría, acceso y retención; invitación liga actor/propósito, challenge de canal, sesión y expiración; intención liga versión y vista; evento y outbox; copia final se entrega con estado verificable. Contratos laborales requieren análisis DT de autorización previa, alternativa papel, copia final a correo personal y acceso fiscalizador según criterios; no asumir que OTP o magic link garantizan identidad o FEA. Lote debe congelar manifiesto y comprobar poder por documento. Backlog de seguridad: acceso de trabajador/gestor/fiscalizador, control objeto y versión; PDF cuarentena; reanudación móvil segura; OTP/link no logueado ni consumido por visita; entrega idempotente; restore de DB/objeto; dossier y validación legal. LAB32 sólo prueba intención y control de versión en texto, no firmas reales.

## Caso B · RAG documental y agentes
Mapear fuente, OCR, chunk, vector, query, respuesta, cache, traza, proveedor y backup. Filtro por tenant, ACL, finalidad y versión antes de recuperar y antes de modelo. Un vector puede vincular datos personales, no equivale a anonimato. Agente no ejecuta herramientas en virtud del contenido; contrato por tool y autorización de cada llamada, confirmación de efectos y outbox. Backlog: índice aislado, invalidación de ACL, revocación y derivados, pruebas negativas, trazabilidad de citas, proveedor/transferencia, evaluación de impacto cuando proceda. LAB32 usa búsqueda lexical; no vector store ni IA real.

## Caso C · Nómina y ERP/BI
Los activos no son sólo nómina: cálculos, reglas, versiones, asientos, centro/empresa, datos personales/salud, copias y extractos. Autorización por empresa/rol/función, segregación de funciones y exportación, historial consistente. Pruebas sintéticas de conciliación tras restore por periodo, totales y documentos; no cargar base real. ETL al data mart con credenciales limitadas, agregación, RLS dependiente del motor y exportación controlada, evaluación de reidentificación por diferencias. Backlog: versión ERP/DB, backup/PITR nativo con filestore, ACL y roles, indexación sin datos innecesarios, retención por categoría y BIA de día de pago.

## Decisión de arquitectura común
| Requisito | Control | Evidencia |
|---|---|---|
| empresa A no ve B | identidad, filtro, RLS, índice/objetos | casos negativos y positivos por ruta |
| bytes no cambian silenciosamente | AEAD, versionado, CAS, manifiesto | cambio de versión bloquea acto previo |
| operación recuperable | snapshots, ledger, llaves y rehechos | restore aislado, reconciliación y prueba función |
| registro explicable | auditoría mínima y ancla independiente | cadena, retención y acceso |
| legalidad | inventario, base, contratos, derechos, revisión | dossier fechado, pendientes |

Aplicar matriz de fuentes del módulo 31 y riesgos/SLO del 30. Estos casos no evalúan ninguna plataforma real.
