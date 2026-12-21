# 18.12 — MVCC, aislamiento, bloqueo, control optimista y reintentos

[Índice](README.md) · [Laboratorio L](laboratorios/L-concurrencia.md) · [Código](codigo/concurrencia.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio L.

MVCC permite que consultas observen versiones de filas conforme a snapshots. PostgreSQL mantiene versiones antiguas para transacciones que todavía las necesitan y VACUUM recupera espacio reutilizable cuando corresponde. Una transacción muy larga retiene el horizonte de visibilidad, puede impedir limpieza y agravar bloat. El motor utiliza locks además de MVCC; un UPDATE puede esperar por otra modificación incluso si las lecturas no bloquean al escritor de la misma manera.

| Nivel PostgreSQL | Observación típica |
|---|---|
| READ COMMITTED | Cada sentencia obtiene un snapshot; valores pueden cambiar entre sentencias |
| REPEATABLE READ | Snapshot estable de transacción; ciertas escrituras concurrentes pueden abortar; no equivale a serializable |
| SERIALIZABLE | Detecta anomalías incompatibles con ejecución serial; algunas transacciones deben reintentarse |
| READ UNCOMMITTED | Se implementa como READ COMMITTED |

La lectura de una versión y actualización posterior sin condición puede perder cambios. Control optimista: UPDATE WHERE version=esperada, incrementando versión. Dos procesos leen 7; primero escribe 8; segundo, al intentar actualizar versión 7, no obtiene fila (o debe gestionar error de serialización según aislamiento); debe recargar y decidir de nuevo, no sobrescribir. Alternativa pesimista: SELECT FOR UPDATE en transacción breve para proteger una decisión dependiente de la fila; puede bloquear y crear deadlocks. Adquirir locks en orden estable, usar lock_timeout y statement_timeout apropiados. SKIP LOCKED es útil para cola con múltiples consumidores si se diseña idempotencia; no es una vista consistente general, puede omitir filas bloqueadas. No usar como mecanismo de autorización.

Una anomalía más sutil es write skew: dos transacciones cambian filas diferentes tras observar que una restricción agregada se cumple, pero en conjunto la rompen. Una PK no protege esa regla; diseñar constraint adecuado, locking de entidad común o transacción serializable con retry completo. Tras SQLSTATE 40001 o 40P01 (deadlock), rollback y reintentar la unidad completa con número acotado, jitter y revalidación; no reintentar sólo la sentencia dentro de la transacción abortada. Los efectos externos deben ser idempotentes.

El laboratorio usa dos conexiones SQLite a archivo temporal propio, en orden determinista: ambas leen 1, A aplica CAS, B intenta versión obsoleta y afecta 0; versión final 2. No crea hilos ni simula todos los niveles PG; sí demuestra conflicto optimista real con dos conexiones. El plan de integración PostgreSQL debe añadir dos sesiones aisladas, casos de bloqueo, deadlock/serialización, cancelación, verificación de filas/eventos y límites de espera. No provocar contención sobre bases reales.

**Reflexiona:** una firma y una revocación pueden competir. ¿Qué datos deben leerse y actualizarse juntos? ¿Qué pasa si una revocación ocurre después de enviar correo? ¿Qué operación es idempotente?

## Referencias

R308, R309, R310; consultar [fuentes primarias y versiones](../../docs/referencias.md).
