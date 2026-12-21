# 16.10 — Repetición, idempotencia y consistencia de resultados

[Índice](README.md) · [Laboratorio I](laboratorios/I-idempotencia.md)

**Objetivo:** diferenciar operación repetida, conflicto de intención y nueva autorización.

Si una aplicación confirma una modificación pero el cliente no recibe la confirmación, puede repetir la solicitud. Controlar versiones protege frente a sobreescrituras desactualizadas, pero no siempre permite recuperar la respuesta previa. Una clave de idempotencia puede correlacionar una intención con su resultado confirmado, bajo un ámbito.

El modelo Libro utiliza la clave (tenant,actor,clave). Almacena el resumen SHA-256 de una representación JSON ordenada de los campos fijos id, acción y versión, más un resultado de aula (estado numérico, versión numérica). Distingue:

| Caso | Decisión |
|---|---|
| misma clave, mismo ámbito, misma intención | REPETIR con resultado anterior |
| misma clave y ámbito, contenido distinto | CONFLICTO |
| misma clave en otro ámbito | NUEVO, sujeto a autorización |
| operación no autorizada ahora | DENEGADO, aun si había registro |

Antes de acceder a la caché de resultados se verifica autorización actual. La operación de negocio real debe evaluar si el actor puede volver a recibir el resultado; una autorización previa no equivale a acceso permanente. La autorización booleana de este modelo se entrega desde el fixture interno y no acredita a un sujeto remoto.

## Canonicalización y colisiones

El resumen incluye todos los campos de la intención definidos por el contrato. Ordenar claves produce resultados iguales para objetos de los mismos tres campos en orden distinto. Esto no es un estándar universal de canonicalización JSON; otros lenguajes o tipos numéricos pueden serializar de manera diferente. Suponer misma función de serialización para todo el dominio es parte del ejercicio. El hash identifica contenido para comparación, no firma al autor ni autoriza una operación. Una aplicación real debe incluir método, recurso, versión del contrato y demás campos semánticos que cambien el efecto.

## Límites del diccionario

El diccionario local no sincroniza dos workers, no persiste al reiniciar, no expira registros, no limita cardinalidad y no hace atómica la creación del registro y la modificación en base de datos. En un sistema real una restricción de unicidad adecuada, una reserva/estado transaccional, política de retención y comprobación de autorizaciones deben diseñarse y probarse. Reenviar una operación cuando la transacción original aún está en curso tiene una condición diferente de repetir después de confirmar. No usar Libro como middleware de producción.

**Ejercicio:** guarda un resultado sintético y prueba el mismo contenido con orden de claves diferente, después cambia la versión. Predice el conflicto. Repite con permiso revocado; el resultado previo no se entrega. Explica qué evidencia faltaría para afirmar idempotencia con dos procesos concurrentes.

Referencias: R255, R265, R267.
