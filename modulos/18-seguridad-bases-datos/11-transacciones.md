# 18.11 — ACID, WAL, estados de negocio, atomicidad y transacciones

[Índice](README.md) · [Laboratorio K](laboratorios/K-transacciones.md) · [Código](codigo/transacciones.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio K.

Persistir una firma lógica implica cambiar el estado, asociarlo a una versión y registrar evidencia. Si se escribe estado y evento mediante dos commits, una caída intermedia puede dejar un documento marcado firmado sin evidencia o un evento de firma que no corresponde a su estado. La transacción agrupa cambios atómicos; la integridad es fruto de reglas y transiciones específicas, el aislamiento define visibilidad frente a operaciones concurrentes y durabilidad depende del motor y configuración de persistencia.

En PostgreSQL, WAL permite registrar cambios para recuperación; las páginas pueden escribirse después conforme a su protocolo de durabilidad. COMMIT no equivale siempre a persistencia física en todas las réplicas: synchronous_commit y replicación definen compromisos diferentes; no relajar configuraciones de durabilidad sin analizar pérdida tolerada. ACID tampoco incluye un correo externo o subida a object storage por el simple hecho de que se invocan dentro del BEGIN. Para efectos externos usar patrones como outbox transaccional, consumidor idempotente, reintento y conciliación; no declarar exactly-once si sólo existe retry.

En el programa, UPDATE fija estado firmado y aumenta versión sólo si coincide tenant, id, versión esperada y estado borrador. rowcount debe ser exactamente uno. Cero filas puede representar recurso ausente, fuera del ámbito, versión obsoleta o estado incompatible; mapear sin filtrar existencia ajena. A continuación INSERT de evento en la misma transacción; si falla, rollback preserva el estado anterior. En PostgreSQL, RETURNING permite obtener datos de la fila actualizada sin una lectura separada; usar parámetros y no devolver más columnas de lo necesario.

```mermaid
flowchart TD
 A[Autorizar operación] --> B[BEGIN]
 B --> C[UPDATE con tenant id versión estado]
 C --> D{Una fila}
 D -->|No| E[ROLLBACK y respuesta acotada]
 D -->|Sí| F[Registrar evidencia]
 F --> G{Sin error}
 G -->|Sí| H[COMMIT]
 G -->|No| E
```

Tener cuidado con transacciones anidadas: BEGIN no crea una transacción aislada dentro de otra en PostgreSQL; SAVEPOINT permite recuperar una parte si corresponde. Tras error, la transacción puede quedar abortada hasta rollback o recuperación a savepoint. Nunca devolver una conexión así al pool. Evitar llamadas externas largas dentro de una transacción porque conservan locks y snapshots. No mantener transacciones abiertas mientras el usuario firma en su navegador.

El código ejecuta un fallo de aula después de UPDATE y antes de evento; se observa rollback real SQLite. Una firma posterior tiene un evento; reintentar la misma versión no aplica. Esto no firma criptográficamente documentos ni comprueba concurrencia PostgreSQL; prueba la invariancia de estado/evidencia.

## Referencias

R308, R309, R310; consultar [fuentes primarias y versiones](../../docs/referencias.md).
