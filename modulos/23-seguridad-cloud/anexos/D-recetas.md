# Anexo D — 71 recetas diagnósticas

[Índice](../README.md). La receta es una secuencia de razonamiento, no orden de modificar infraestructura. Primero evidencia local, después staging autorizado; en producción requiere evaluación de impacto y cambio aprobado.

| N.º | Síntoma/escenario | Experimento local | Decisión propuesta | Evidencia de cierre (no observada salvo prueba local) |
|---:|---|---|---|---|
| 1 | Backup sin responsable | [Código responsabilidad](../codigo/responsabilidad.py) | Completar RACI y restaurador distinto de escritor | Acta y prueba restore |
| 2 | VM sin owner | [Código inventario](../codigo/inventario.py) | Asignar dueño y plazo; no borrar recurso desconocido | Inventario reconciliado |
| 3 | Dependencia ausente | [Código inventario](../codigo/inventario.py) | Distinguir inventario incompleto de recurso eliminado | Grafo con ID y fecha |
| 4 | Entorno cruzado | [Código inventario](../codigo/inventario.py) | Aislar dev de prod y revisar identidades | Evidencia de rechazo |
| 5 | Cambio sin aprobación | [Código guardrails](../codigo/guardrails.py) | Bloquear promoción, revisar propósito y alcance | Ticket firmado |
| 6 | Cambio que desactiva auditoría | [Código guardrails](../codigo/guardrails.py) | Denegar incluso a operador normal; escalar por ruta separada | Regla y prueba sin impacto |
| 7 | Permiso inesperado | [Código iam](../codigo/iam.py) | Comparar acción, recurso, principal, condición, boundary | Matriz antes/después |
| 8 | Deny inesperado | [Código iam](../codigo/iam.py) | Revisar denegación explícita, límites, sesión, política recurso | Explicación del permiso efectivo |
| 9 | Acceso entre tenants | [Código iam](../codigo/iam.py) | Ejecutar caso negativo del fixture y revisar capa aplicación | Rechazo de tenant incorrecto |
| 10 | Credencial longeva | [Código delegacion](../codigo/delegacion.py) | Reducir TTL y probar renovación y expiración | Reloj y casos negativos |
| 11 | Delegación excesiva | [Código delegacion](../codigo/delegacion.py) | Restringir acciones y recursos alcanzables | Sesión de aula limitada |
| 12 | Issuer no confiable | [Código federacion](../codigo/federacion.py) | Verificar emisor, clave y algoritmo permitidos | Firma y rechazo issuer |
| 13 | Audience incorrecto | [Código federacion](../codigo/federacion.py) | Vincular credencial a receptor esperado | Caso negativo audiencia |
| 14 | Subject amplio | [Código federacion](../codigo/federacion.py) | Restringir workload, repo/entorno autorizado | Rechazo identidad no prevista |
| 15 | MFA ausente | [Código acceso_admin](../codigo/acceso_admin.py) | Elevar mediante mecanismo institucional con verificación fuerte | Solicitud sin datos secretos |
| 16 | JIT expirado | [Código acceso_admin](../codigo/acceso_admin.py) | Revocar concesión y verificar expiración efectiva | Evento de expiración |
| 17 | Break-glass | [Código acceso_admin](../codigo/acceso_admin.py) | Custodia dual, prueba supervisada y revisión posterior | Acta recuperación |
| 18 | CIDR superpuesto | [Código cidr](../codigo/cidr.py) | Rediseñar rangos antes de peering/VPN | Cálculo sin intersección |
| 19 | IPv6 omitido | [Código cidr](../codigo/cidr.py) | Revisar prefijos y políticas v4/v6 independientemente | Matriz dual stack |
| 20 | Ruta más específica | [Código rutas](../codigo/rutas.py) | Identificar longest prefix y destino | Tabla y decisión |
| 21 | DB con default route | [Código rutas](../codigo/rutas.py) | Distinguir ruta de internet de IP pública y regla | Matriz camino real pendiente |
| 22 | NAT mal interpretado | [Código rutas](../codigo/rutas.py) | Revisar dirección y conexiones salientes e inversas | Prueba de ida y retorno controlada |
| 23 | ACL rompe retorno | [Código firewall](../codigo/firewall.py) | Considerar puertos efímeros y sentido de regla stateless | Matriz retorno |
| 24 | SG demasiado abierto | [Código firewall](../codigo/firewall.py) | Limitar origen a rol/red que requiere servicio | Caso positivo y negativo |
| 25 | Regla de emergencia pendiente | [Código firewall](../codigo/firewall.py) | Definir owner, expiración y retest | Ticket y reversión |
| 26 | DB accesible desde exterior | [Código flujos](../codigo/flujos.py) | Cerrar intención en matriz; verificar admin separado | Negativo de exposición |
| 27 | Cruce innecesario entorno | [Código flujos](../codigo/flujos.py) | Eliminar dependencia y probar ruta requerida | Comparación deseado-observado |
| 28 | Salida sin TLS | [Código egreso](../codigo/egreso.py) | Rechazar intención y revisar validación nombre/cadena | Handshake staging pendiente |
| 29 | Endpoint privado con DNS público | [Código egreso](../codigo/egreso.py) | Comprobar resolución privada en red autorizada | Respuesta DNS y destino |
| 30 | Egreso de parser | [Código egreso](../codigo/egreso.py) | Restringir destinos y bloquear resolución no autorizada | Negativo fixture |
| 31 | Workload pide metadata | [Código metadatos](../codigo/metadatos.py) | Separar agente autorizado de aplicación normal | Matriz y política host |
| 32 | Rol de instancia excesivo | [Código metadatos](../codigo/metadatos.py) | Limitar credenciales y operaciones permitidas | Política efectiva |
| 33 | Objeto cruza tenant | [Código objetos](../codigo/objetos.py) | Derivar namespace de identidad confiable | Caso negativo |
| 34 | Bucket público | [Código objetos](../codigo/objetos.py) | Revisar política, ACL y configuración efectiva | Prueba anónima autorizada pendiente |
| 35 | Prefijo confundido con frontera | [Código objetos](../codigo/objetos.py) | Validar autorización de objeto y clave | Matriz GET/PUT |
| 36 | URL vencida | [Código enlace](../codigo/enlace.py) | Rechazar expiración, revisar TTL y clock skew | Caso negativo |
| 37 | URL para método diferente | [Código enlace](../codigo/enlace.py) | Vincular a operación/objeto | Rechazo de cambio |
| 38 | Tag de AEAD alterado | [Código envelope](../codigo/envelope.py) | Rechazar sin consumir texto plano | InvalidTag |
| 39 | AAD tenant erróneo | [Código envelope](../codigo/envelope.py) | Vincular contexto a identidad confiable | Rechazo b sobre objeto a |
| 40 | Rotación KEK | [Código envelope](../codigo/envelope.py) | Rewrap y verificar ciphertext estable | Prueba local y restauración |
| 41 | Clave inaccesible | [Código llaves](../codigo/llaves.py) | Revisar uso separado de administración | Matriz de permisos |
| 42 | Clave candidata a borrado | [Código llaves](../codigo/llaves.py) | Inventariar dependencias, copias y política de recuperación | Plan reversible autorizado |
| 43 | Rotación con consumidor atrasado | [Código rotacion](../codigo/rotacion.py) | Mantener ventana dual y hacer healthchecks antes de revocar | Estados y aprobación |
| 44 | Secreto filtrado | [Código rotacion](../codigo/rotacion.py) | Contener, rotar dependencias, revisar logs sin valores | Evidencia de revocación |
| 45 | Retención vencida con hold | [Código retencion](../codigo/retencion.py) | Mantener bloqueo por hold | Decisión negativa |
| 46 | Backup borrable por escritor | [Código retencion](../codigo/retencion.py) | Separar autoridad de retención y backup | Matriz de roles |
| 47 | Residencia de réplica desconocida | [Código datos](../codigo/datos.py) | Inventariar primario, copia, logs y soporte | Registro ubicación y contrato |
| 48 | Datos reales en aula | [Código datos](../codigo/datos.py) | Detener y reemplazar por sintéticos | Inventario sin datos personales |
| 49 | Cadena de logs truncada | [Código audit](../codigo/audit.py) | Comparar checkpoint independiente y secuencia | Rechazo truncamiento |
| 50 | Logs sin eventos de datos | [Código audit](../codigo/audit.py) | Corroborar eventos previstos y configuración | Evento de aula correlacionado |
| 51 | CSPM sin evidencia | [Código postura](../codigo/postura.py) | Marcar no observado, no aprobado | Inventario con timestamp |
| 52 | Hallazgo obsoleto | [Código postura](../codigo/postura.py) | Revalidar estado tras remediación | Evidencia nueva |
| 53 | Plan crea DB pública | [Código plan](../codigo/plan.py) | Bloquear antes de aplicar; revisar diff | Fixture rechazado |
| 54 | Plan incluye desconocidos | [Código plan](../codigo/plan.py) | Denegar condición requerida no observable | Motivo y revisión |
| 55 | State concurrente | [Código state](../codigo/state.py) | Usar CAS/locking y esperar; no sobrescribir | Rechazo stale |
| 56 | State contiene datos | [Código state](../codigo/state.py) | Restringir acceso y no publicar | Política y logs |
| 57 | Drift público | [Código drift](../codigo/drift.py) | Comparar intención; no sobreescribir sin evaluar | Diff y ticket |
| 58 | Drift autorizado | [Código drift](../codigo/drift.py) | Actualizar intención por revisión y retest | Commit y evidencia |
| 59 | SLO agotado | [Código disponibilidad](../codigo/disponibilidad.py) | Medir error budget y priorizar estabilización | Cálculo con ventana |
| 60 | Fallo compartido | [Código disponibilidad](../codigo/disponibilidad.py) | Identificar dependencia común y medir independencia | Árbol dependencias |
| 61 | Replica atrasada | [Código failover](../codigo/failover.py) | Comparar lag y RPO antes de elegir | Selección y pérdidas estimadas |
| 62 | Fencing ausente | [Código failover](../codigo/failover.py) | Bloquear promoción hasta autoridad única | No failover |
| 63 | RTO excedido | [Código continuidad](../codigo/continuidad.py) | Medir tiempos por fase y cuello de botella | Cronología de ensayo |
| 64 | Copia fuera de RPO | [Código continuidad](../codigo/continuidad.py) | Ajustar frecuencia y confirmar restore | Punto recuperable medido |
| 65 | DB/archivo incoherentes | [Código restore](../codigo/restore.py) | Verificar manifest y DB restaurada | Hash y consulta |
| 66 | Snapshot sin prueba | [Código restore](../codigo/restore.py) | Restaurar aislado y validar lógica | Acta y resultado |
| 67 | Costo por egreso inesperado | [Código presupuesto](../codigo/presupuesto.py) | Contrastar tráfico, clase y previsión; investigar anomalía | Modelo unidades y alerta |
| 68 | Cuota agotada | [Código presupuesto](../codigo/presupuesto.py) | Evaluar headroom y dependencia; no confundir presupuesto con límite | Prueba controlada |
| 69 | Incidente credencial | [Código incidente](../codigo/incidente.py) | Contener autoridad y preservar evidencia | Timeline y recuperación |
| 70 | Cierre prematuro | [Código incidente](../codigo/incidente.py) | Exigir normalidad, revocación y retest | Gate pendiente |
| 71 | Gate parcial | [Código gate](../codigo/gate.py) | Separar local y staging, rechazar release si crítico pendiente | 57 estados trazables |
