# 14. Evidencia de consentimiento, autorización y transacciones de firma en SaaS

**Objetivo:** diseñar un flujo de firma electrónica simple que preserve hechos verificables sin atribuir artificialmente una clave de servicio a cada firmante. Caso ficticio de portal de personas, no conexión a Firmatraza ni sistemas existentes.

## 1. Diseño de identidad e intención

Separar enrolamiento (vincular cuenta a identidad), autenticación (prueba de control de cuenta), autorización (puede actuar en tenant/recurso y rol), intención específica (acepta el documento exacto), generación de evidencia y entrega. Correo verificado o OTP demuestra control de canal bajo supuestos, no identifica infaliblemente a la persona física. MFA reduce ciertos compromisos, no prueba que el actor comprendió un documento; un administrador no debería firmar por un usuario sin representación legítima y evidencia. Enlace de invitación: token aleatorio de duración acotada, función/tenant/doc/revision/actor vinculados, almacenamiento seguro de vector de verificación, no registrar token, consumir con idempotencia y control de sesión; no enviar secretos a terceros. Una URL rebotada/reutilizada o correo reenviado no equivale a autorización.

La aplicación presenta documento desde almacenamiento inmutable de versión, hash calculado sobre bytes precisos, nombre y fecha/revisión, rol esperado y texto de manifestación. Si cambia documento antes de aceptar, rechazo de operación y nueva revisión/consentimiento del contenido. No confiar hash que browser envía sin verificar con objeto; servidor calcula/verifica y compara contexto. Transferir documento y evidencia por TLS validado (módulo 11). En operación remota exigir autenticación reciente cuando riesgo amerita; no permitir que simple clic GET idempotente de previsualizador de correo ejecute acto sensible. Reintentos de correo/webhooks no deben repetir firma ni saltar política.

## 2. Máquina de estados y transacción

```mermaid
stateDiagram-v2
 [*] --> borrador
 borrador --> congelado: fijar revisión y digest
 congelado --> enviado: invitaciones a actores
 enviado --> parcial: aceptación autorizada
 parcial --> completo: todas las requeridas
 enviado --> cancelado
 parcial --> cancelado: política y evidencia
 completo --> archivado: entrega y preservación
```

La máquina de estados explícita reduce decisiones ad hoc. Revisión congelada pertenece a tenant; actor asignado desde política y rol de recurso. En firma secuencial no autorizar siguiente hasta precedente completo; en paralelo se conservan actos individuales y se cierra una vez cumplidas firmas requeridas. Una modificación sustantiva produce nueva revision, no se sobrescribe objeto firmado. Si rechazo/cancelación se registra, no borrar evidencia de aceptación anterior. «Completo» estado de negocio; «firma válida» resultado de verificación técnica; «entregado» prueba de entrega separada. La operación de firma debe confirmar estado real, no declarar completo antes de persistir evidencia.

Esquema orientativo Postgres (no ejecutado):
- documents(tenant_id,doc_id,current_version,policy_id)
- versions(tenant_id,doc_id,version,digest,object_ref,content_length,state); PK compuesta.
- required_actors(tenant_id,doc_id,version,actor_id,role,sequence,status)
- acceptance_events(id,tenant_id,doc_id,version,actor_id,consent_version,time_claim,manifest_digest,signature_ref,validation_state)
- idempotency(tenant_id,actor_id,doc_id,version,operation,request_id,response_ref)
- outbox(event_id,kind,payload_ref,attempts,status).
 
Foreign keys y unicidad compuestas evitan referenciar documento de otro tenant; RLS y privilegios mínimos por tablas son segunda frontera, no sustituyen la comprobación de recurso/actor en aplicación. IDs de tenant derivan de sesión y relación validada, no header o query arbitrario. El código de aula no despliega base de datos. En sistema distribuido, la aplicación no mantiene lock en memoria como control global. El laboratorio Workflow usa un lock de proceso para demostrar invariantes lógicas; en Postgres se necesitan transacciones, locks por fila, restricciones UNIQUE, control de aislamiento, y semántica idempotente considerando fallos y reintentos.

Pseudoalgoritmo transaccional: autenticar actor, buscar versión por tenant/recurso y comprobar rol, bloquear/check version y digest, consultar idempotencia con clave compuesta, si existe comparar mismo contexto y retornar resultado previo; si actor ya firmó con nuevo request id, rechazar; formar manifest, solicitar sello/resultado de proveedor con correlación (evitar transacción larga sobre red; usar estado pendiente y confirmación idempotente), persistir evento y outbox atomicamente, actualizar estado solo si todas las requeridas completas. Realizar send/retry fuera de transacción mediante outbox; deduplicar por evento, registrar entrega/fallo. Si el proveedor firma y el proceso cae antes de guardar, integración debe reconciliar con ID de operación y no ejecutar firmas duplicadas inadvertidamente. No asumir exactly-once en sistemas distribuidos; diseñar at-least-once de mensajes e idempotencia.

## 3. Manifiesto de evidencia

evidencia.py genera un manifiesto de campos sintéticos: schema v, tenant, documento, revisión, actor, SHA256 de contenido, texto/versión de consentimiento, ID evento, intención literal y time_claim sintético. Se firma frame con clave de servicio Ed25519; comprobar pública esperada y contexto externo (tenant, doc, actor, revisión y digest). Un manifiesto válido de otro documento o tenant no autoriza este. La fecha fija es afirmación de aula, no tiempo confiable. No contiene prueba real de identificación, no envía correo. Distingue en interfaz «documento aceptado por actor autenticado según registro» y «evidencia sellada por servicio»; no describe que actor posee privada del servicio. Para integrar FEA, proveedor y certificado del titular con su mecanismo de control exclusivo aplicable; la evidencia de SaaS complementa, no suplanta.

Una auditoría puede exigir versión del procedimiento de autenticación, evento de presentación de documento (no registrar pantalla privada sin base), texto de aceptación, evidencia de actor asignado, verificación de entrega y validación independiente. Registro de IP/device solo si necesidad justificada y protección; IP compartida, NAT, VPN y dispositivos comunes no prueban identidad. Consentimiento de modalidad electrónica (lección 13), consentimiento/tratamiento y acto específico son conceptos distintos. Documentar si se confirma lectura o mera recepción. Entregar copia original final y evidencia de manera accesible conforme obligaciones; un QR público puede publicar datos personales si endpoint no limita acceso. Diseñar URL de consulta con autorización y respuesta mínima.

**Práctica:** [L](laboratorios/L-evidencia.md) y [M](laboratorios/M-flujo.md). Verifica que cambio de contenido, actor, tenant, revision o texto de consentimiento falle. Simula reintento concurrente (ocho llamadas misma operación, un evento) y dos actores. Explica límites del lock local y cómo reemplazarlo por transacción/constraint en implementación real.

Siguiente: [auditoría y conservación](15-auditoria-archivo.md).
