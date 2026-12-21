# 41. Despliegue por digest, canary, CAS, migraciones y rollback

[Índice](README.md) · [Anterior](40-pipeline.md) · [Siguiente](42-orquestacion.md)

**Objetivo observable:** explicar el mecanismo y sus límites; sQLite UPDATE condicionado a digest/revision en una transacción.

Un deployment controlado cambia estado desde una versión previa conocida hacia digest nuevo aprobado. Race: dos releases leen versión A y ambos intentan promover B/C. Una comparación y actualización atómica (CAS) sobre revisión evita aplicar un release con estado esperado obsoleto. El script SQLite usa única fila con digest y revisión; actualiza WHERE digest AND revision, rollback si resultado no es una fila o health=false. Una promoción B desde A rev0 produce rev1; segundo intento con A rev0 se rechaza. Es transacción local real, no coordinador de Docker, y no ejecuta healthcheck ni despliegue.

En sistemas reales, DB y orquestación no forman transacción ACID conjunta. No mantengas transacción abierta mientras haces llamadas externas no controladas; utiliza estado durable, idempotencia, reconciliación, lock/lease apropiado, fencing y rollback/compensación (módulo 20). El caso de SQLite ilustra oráculo de estado, no implementa control distribuido. Canary: pequeña fracción de tráfico ficticio a nueva release con latencia/error/negativos comparables; si no cumple criterio, detener promoción. Docker Compose no implementa por sí solo rolling/canary con garantías de orquestador; diseña proxy/control de tráfico y prueba version-specific, no asumir que deploy update_config funciona igual en todas plataformas.

DB migration: expand-contract compatible entre versiones cuando posible; agregar columnas/índices antes de depender de nuevo formato, backfill con presupuesto y retest, retirar compatibilidad sólo tras período controlado. Volver a imagen A no revierte schema/filestore. Evita rollback automático destructivo de DB; el plan considera RPO/RTO, backups y compatibilidad. Para cambio crítico, ventana con reserva de rollback y consola del VPS. Verifica actor de promoción y digest en runtime; no confiar en salida de CI solamente.

## Consolidación práctica

Realiza el [laboratorio 28](laboratorios/28-rollout.md) con [código original](codigo/rollout.py). Fallo de salud revierte, revisión obsoleta o digest fuera del fixture se rechazan. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R593, R594, R570, en [referencias](../../docs/referencias.md).
