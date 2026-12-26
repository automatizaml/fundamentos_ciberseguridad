# Playbook operativo de respuesta en una pyme SaaS

[Índice](../README.md) · [Triage](../03-triage.md) · [Contención](../06-alcance.md) · [Comunicación](N-comunicacion-chile.md)

**Propuesta reusable para AutomatizaML, no investigación activa.** No se evaluaron ni modificaron VPS, cuentas, usuarios, aplicaciones o redes. Los tiempos son objetivos internos de ejemplo, no plazos legales. Las acciones de contención/erradicación/reapertura son decisiones de mesa (tabletop) y requieren autorización separada para ejecución.

## A. Antes de cualquier incidente

Crear inventario de servicios y dependencias con activo, owner, tenant/scope, fecha de revisión, endpoints autorizados (no secretos), respaldo/restore, observabilidad y riesgo residual. Identificar contactos técnicos, dirección, responsable de privacidad/legal, propietario de servicio, soporte proveedor y custodio. No almacenar credenciales en el plan. Preservar una copia del procedimiento y contactos fuera del sistema afectado. Definir canal alternativo seguro. Contratos de servicio y clasificación legal se revisan en preparación, no durante urgencia si puede evitarse.

Mapa conceptual:
~~~mermaid
flowchart TB
 P[Proxy y DNS] --> A[API Firmatraza / Deepquery / Odoo]
 A --> I[Identidad y ACL]
 A --> D[Base y almacenamiento]
 A --> Q[Colas y notificaciones]
 A --> S[Logs al SOC]
 S --> O[Operador y expediente]
 B[Backups separados] --> R[Ambiente de recuperación]
 D --> B
~~~

RPO/RTO de cada clase y pruebas: DB, archivos de cliente, evidencia de firma, corpus RAG, índices derivados, colas, control plane, configuración/identidad. Una copia de DB incompleta puede ser insuficiente; preservar roles y versión, respetar privacidad.

## B. Declaración, triage y cronómetro

| Etapa interna ilustrativa | Acciones de coordinación | Evidencia requerida | Stop |
|---|---|---|---|
| Inicio | Abrir CASE-ID, registrar hora detección/conocimiento y canario de salud | Alerta/ref fuente, timestamp original/UTC | No inventar hora de inicio |
| Primeros 15 min | Nombrar líder, verificar owner/activo/scope, distinguir incidente vs señal, valorar impacto/confianza/gap | Acta de triage y alcance | No recolectar fuera scope |
| Siguiente revisión, ejemplo 30 min | Formular hipótesis, identificar fuentes volátiles y responsables, decidir preservación urgente y propuesta de contención | Decisión con incertidumbre y dependencia | No bloquear sin autorización |
| Ciclo continuo | Actualizar hechos y estado, validar efecto, coordinar comunicación/continuidad | Decision log/version, nuevo plazo | Si evidencia crítica falta, no declarar resolución |
| Recuperación | Ambiente aislado, restore, pruebas negativas, aceptación y canario | Gate de recuperación y RPO/RTO | HOLD si fuga/errores/unknown críticos |

Un objetivo interno de 15 o 30 minutos no sustituye obligación externa ni implica disponibilidad 24x7. Definir quién recibe alerta de P1 fuera del horario y alternativa. No se programa automatización real ni notificaciones.

Matriz de prioridad propuesta: P1 impacto crítico creíble/confirmado, P2 alto/desconocido o confirmado no crítico, P3 credible medio/bajo, P4 débil bajo. No usar severity de Wazuh como equivalencia. Una denegación no indica fuga; ausencia de alertas durante outage no descarta. Si daño vital o extrapolación a otros servicios, escalar inmediatamente según autoridad y procedimientos oficiales, no esperar término de este checklist.

## C. Ficha de decisión

Completar en cada cambio: case_id, scope actual, evidencia/limitaciones, hipótesis, efecto objetivo (reducir qué), alternativas menos disruptivas, dependencias/usuarios/tenants, consecuencia si falla, autoridad nominativa, caducidad, criterio de éxito, criterio de reversión, fecha revisión. Si falta información o se excede scope, detener y obtener decisión específica. Mantener estado propuesta/approved/dry-run/resultado observado separado. No ejecutar desde bitácora. El lab aprobacion.py y acciones.py muestran separación de roles/CAS; no sustituyen autorización real.

Tres ejemplos de tabletop:

| Situación | Propuesta candidata | Riesgo/autoridad | Validación |
|---|---|---|---|
| Falla autorización en una función SaaS | restringir función/tenant según control granular autorizado | no cortar otros tenants ni todos flujos, efecto contractual | negativos tenant y servicio no afectado |
| Posible cambio de configuración host | preservar evidencia; revisar reconstrucción limpia o versión aprobada | host podría no ser confiable, pérdida datos/servicio | baseline confiable, policies, health y owner |
| Backup reciente no verificable | restaurar copia previa a ambiente aislado | pérdida legítima desde punto previo, costo y alcance | restauración, reconciliación y acta RPO/RTO |

No activar quarantine, borrar archivos, kill procesos, firewall, revocar tokens, restaurar original, DNS cutover ni suspender cuentas como "prueba". Si el incidente real obliga actuar de emergencia, autoridad aplicable decide y registra; no seguir comandos de este curso contra producción.

## D. Evidencia suficiente y cadena

Para cada hipótesis, qué dato la refuta y quién puede exportarlo legítimamente. Priorizar evidencia de alto valor y volatilidad con riesgo controlado. Original o export nativo bajo custodio, copia de trabajo verificada, hash y adquisición, scope, herramienta y versiones. Si host no confiable, decidir exportación independiente/servicio proveedor por personal autorizado. No leer memoria/credenciales ni recopilar datos cliente. Logs del SIEM son observaciones, no originales necesariamente. Si falta source, registrar hueco, estimar impacto y tomar decisión con incertidumbre. Si log contiene datos privados, no usarlo en repositorio o canal chat; custodio autoriza mínimo. Guía K detalla flujo.

## E. Contención, erradicación y restauración (tabletop)

Planificar contención proporcional y duración. No cambiar globalmente para corregir un tenant sin análisis. Si necesidad urgente, definir punto alternativo de acceso a la infraestructura, dependencias, sesión administrativa segura y aprobación. Después de acción autorizada, comprobar efecto y ausencia de degradación inesperada, registrar rollback si procede. Evidencia puede cambiar; guardar decisiones y tiempos. Erradicación requiere corregir condición causal y validar prueba, no sólo reiniciar. Si ambiente no confiable, evaluar reconstrucción limpia a partir de artefactos conocidos; restaurar datos después de corregir vulnerabilidad, no ejecutar archivo no confiable.

Recuperación aislada: inventario y capas; validación de artefactos, consistencia, DB/files, tenant/auth, sistema de monitorización, operación y propietario. Si se restaura punto anterior, reconciliar datos posteriores por flujo aprobado; no reenviar OTP, pagos, firmas o correos por replay. Guardar plan de corte y rollback, no ejecutar aquí. Guardar fecha/hora de restore final y de aceptación de función; RPO/RTO observados y objetivo, no sólo duración copia.

## F. Comunicación, revisión y cierre

Comunicado inicial factual: hora de conocimiento, servicio afectado, impacto observado y posible (separados), acciones realizadas/propuestas, desconocidos, próxima actualización y owner. No exponer clientes ni secretos; no afirmar ausencia de fuga sin evidencia. Jurídico/privacidad evalúan deberes ANCI/contratos/regulador, no enviar reporte de aula. Tras recuperación, vigilancia reforzada por ventana acordada; si señal reaparece, reabrir con nuevas evidencias. Cierre: condiciones satisfechas, impacto residual, custodia/retención, acciones correctivas, responsables/fecha/retets, aprobación de dueño. Informe independiente de culpa personal. La guía es para formar un procedimiento verificable, no sustituye asesoría ni equipo de respuesta.
