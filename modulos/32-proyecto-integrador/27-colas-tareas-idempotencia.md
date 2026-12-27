# 27 · Workers, outbox, tareas diferidas e idempotencia

Un SaaS real manda correos, indexa documentos, transforma PDF y entrega notificaciones de forma asincrónica. Si se graba versión y se envía un mensaje externo sin atomicidad, un fallo entre pasos puede dejar evento sin enviar o envío duplicado. Patrón outbox: almacenar evento junto a cambio de negocio en transacción, worker reclama con lease y reintenta, consumidor deduplica por evento/actor/tenant; no prometer exactamente una vez en redes distribuidas.

~~~mermaid
flowchart LR
 A[Transacción: doc + outbox] --> O[(Outbox)]
 O --> W[Worker con lease]
 W --> C{Resultado}
 C -->|OK| D[Marcar entregado]
 C -->|transitorio| R[Reintento acotado]
 C -->|permanente| M[Cola revisión]
~~~

El mensaje no debe cargar secreto/OTP ni documento completo si basta referencia; worker debe reautorizar y comprobar vigencia/versión antes de entregar o indexar. Contexto tenant enviado por evento requiere validación de origen e identidad de servicio; un worker global compromete dominios de seguridad si procesa referencias no comprobadas.

En LAB32 no se implementa broker, envío ni tarea de red. La intención de firma demuestra idempotencia transaccional. Extensión de staging: outbox UNIQUE(tenant,event_id), estados, lease con caducidad, retry con jitter, dead-letter protegida, métricas edad de cola, prueba de caída después de envío/antes de ack. Delivery de copia y cumplimiento laboral requieren particular revisión. Redis no debe ser almacenamiento único de registros probatorios; separar caché de cola durable y DB autoritativa.
