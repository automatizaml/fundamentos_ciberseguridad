# Lección 31 — Replicación síncrona/asíncrona, quorum, lag y fencing

[Índice](README.md) · [Anterior](30-zonas.md) · [Siguiente](32-dr.md)

Replicación envía cambios de datos a otra instancia. Síncrona puede esperar confirmación de réplica conforme a configuración, reduciendo pérdida de ciertos commits pero agregando latencia y dependencia; asíncrona permite que primaria confirme antes de réplica, menor latencia pero lag y potencial RPO mayor. No confundir replicación con backup: borrados, corrupción lógica y errores de app pueden propagarse. Snapshots/versiones/PITR independientes permiten retomar punto anterior según procedimiento. En PostgreSQL distingue replication lag en WAL/tiempo y LSN, no usar una sola métrica como garantía exacta de pérdida.

Split-brain: dos primarias aceptan escrituras simultáneas sin coordinación. Quorum y fencing limitan autoridad de escritor; mecanismo específico de DB/cluster es necesario. Una elección de réplica no prueba que primaria antigua dejó escribir. El fixture elige sólo healthy, lag<=rpo, fenced=True y verified=True, minimiza lag; r1 lag20 sin fence se rechaza, r2 lag25 elegible para RPO30, ninguna para RPO10. Unidad es simbólica (usar segundos/minutos consistentemente). No implementa consenso, lease distribuido ni modifica DB/DNS. Si ningún candidato, activar rollback/restore según plan, no forzar failover.

Para Firmatraza y Odoo, la transacción DB puede referenciar archivo objeto o filestore; replicar sólo DB no asegura coherencia. Diseña checkpoint de estado y control de escritura, reconciliación de hash/evento, recuperación de colas idempotentes, evitar notificaciones duplicadas. Para RAG, index replication independiente de metadata ACL puede producir inconsistencia; versiona pipeline y bloquea acceso hasta reconstruir/validar. La pérdida de disponibilidad por fencing puede ser preferible a corrupción; define criterio owner.

## Práctica y evidencia

- [Laboratorio 27: failover](laboratorios/27-failover.md) · [Código](codigo/failover.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R675, R676, R677 en el [catálogo de fuentes](../../docs/referencias.md).
