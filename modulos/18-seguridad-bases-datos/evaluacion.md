# Evaluación — 100 puntos

[Índice](README.md) · [Soluciones](soluciones.md)

Resolver con datos de aula, sin conectar ninguna base existente. Para las preguntas nativas, si no dispones de PostgreSQL 17 local, entregar plan y resultados esperados, marcados NO_EJECUTADO. No ejecutar consultas sobre tus servidores de trabajo sin plan de revisión separado. Conserva denominador y estado de los controles.

| Dimensión | Puntos | Evidencia solicitada |
|---|---:|---|
| Motor, parámetros y SQL dinámico | 15 | Separar sintaxis/valores, caso apostrofado, LIKE literal, allowlist y plan estimado |
| Modelo e identidad | 10 | PK/FK compuesta, tabla de autoridad y matriz A/B |
| Roles, RLS y contexto | 20 | Owner vs runtime, USING/WITH CHECK, FORCE, ACL, OR/AND, GUC vs rol dedicado, casos de pool |
| Integridad, concurrencia y transacciones | 15 | Rollback, único evento, CAS, manejo de conflictos, constraints |
| ORM, vistas y funciones | 10 | DTO, riesgo de owner/definer, SELECT columnas, SQLAlchemy/Odoo |
| TLS, HBA, secretos, auditoría y disponibilidad | 10 | Contrato efectivo, logs mínimos, timeouts y métricas |
| Respaldo, migraciones, cifrado | 10 | Restore lógico vs PITR, RPO/RTO, rollback, protección de copias |
| RAG, BI y proyecto integrador | 10 | Ámbito antes de ranking/agregación, estado 10/15, plan de pendientes |

Obtener 70 puntos es pauta didáctica de logro; no certificación profesional. En el bloque RLS se evalúa explicación y diseño incluso sin servidor, pero para acreditar ejecución PostgreSQL se necesitan sus tres marcadores de éxito y oráculos. No se concede crédito técnico a evidencias inventadas.

Entrega las once plantillas adaptadas a un SaaS ficticio, salidas de laboratorio, conclusión sobre restricciones y pendientes. Una política que impide todo acceso no satisface el requisito: demostrar tanto acceso legítimo como denegaciones.
