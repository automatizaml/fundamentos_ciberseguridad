# O. Plan de recuperación de SaaS y ERP en staging

No se accedió a productos de Luciano ni se modificaron servidores. Los nombres identifican ejemplos de arquitectura derivados de módulos anteriores. Autorizar cada ensayo y usar datos ficticios. El caso integrador local no acredita recuperación productiva.

## Matriz de dependencias
| Sistema | Autoridad de datos | Derivados, configuración e identidad | Negativo obligatorio |
|---|---|---|---|
| Firmatraza | DB transaccional, PDF/objeto original, evidencia, historial de versión | SMTP/OTP, IAM, claves según política, colas, reverso proxy | tenant B no obtiene PDF A; ningún envío, firma, OTP o callback real |
| Deepquery | Corpus y ACL, versiones, metadatos, configuración | Vector store Qdrant reconstruible si corpus completo y versión embeddings conocida, índice, caché, agentes | consulta B no entrega fragmentos A; no egreso a modelo, agente ni webhook externo |
| Odoo | PostgreSQL + filestore de la misma generación | módulos, versión, roles, multiempresa, cron, correo | adjuntos y empresa de otro scope no visibles; no reenvío de correo ni integración |
| Softland | backups nativos por compañía, estructura de período | logins, configuración, jobs y conectores, dependencias del fabricante | usuario de prueba de compañía A no consulta B; no exportar/transferir nómina |

## Secuencia de recuperación
1. Declarar alcance, congelar evidencia original bajo responsable, documentar punto de restauración candidato y autorización. Separar cuenta/proyecto/red/storage del entorno fuente. Si hay dudas sobre integridad del plano de control, no usar sus credenciales ni snapshot como única autoridad.
2. Provisionar destino limpio desde fuentes verificadas, pin de versiones, identidad independiente y control de egreso por defecto. No reutilizar tokens de producción. Mantener DNS/ingress productivo sin tocar. Establecer registros de cambios.
3. Elegir conjunto coherente de artefactos; verificar catálogo, hash, versión, LSN/WAL y secretos de recuperación sólo mediante responsable. Restaurar DB en nueva instancia, objetos/filestore en ruta nueva; contrastar referencias y manifiesto. Inconsistencia -> HOLD. Ejecutar base de datos sin app conectada.
4. Desactivar procesos secundarios antes de conectar app: SMTP a sink de aula, jobs/pago/firma/agentes deshabilitados, credenciales descartables, sin tránsito público. Configurar logging minimizado y acceso segregado.
5. Reconciliar por tenant, IDs, hashes, estado, totales por período, número de objetos y referencias; comprobar negativos (auth sin sesión, sesión revocada, tenant cruzado, rol insuficiente, objetos no esperados). Para Deepquery medir alcance de corpus y versión del índice; regenerar si no es verificable y no confiar en un índice viejo post-cambio ACL.
6. Validar API funcional de aula, métricas, detecciones, respaldos posteriores. Ensayar caída controlada de una dependencia ficticia; rollback documentado a destino de aula anterior. Verificar ningún efecto externo. Contabilizar RTO desde interrupción hasta aceptación y RPO desde último dato verificado, por conjunto de datos. 
7. Owner y seguridad revisan expediente con evidencias y brechas. No cambiar DNS ni habilitar producción como parte del curso. En situación real se exige plan de reintroducción y escalamiento, ventanas y aceptación explícita, monitoreo y criterios de retorno. 

## Ejemplo RPO conjunto
DB recuperada a las 10:00 y objetos de PDF a 09:50. No declarar RPO 10:00 sin determinar referencias cruzadas. Si documento d2 figura firmado a 09:58 y falta objeto correspondiente, el punto recuperado para negocio puede ser anterior o UNKNOWN. Conciliar IDs, versión y hashes; si origen de confianza permite reposición autorizada, retest. No regenerar una evidencia de firma ni declarar validez jurídica a partir de un PDF recién generado. En Deepquery un índice recuperado a 10:05 puede contener un fragmento cuya ACL fue revocada 10:00; no usar como autoridad.

## Criterios
RPO/RTO con objetivo, medición, incertidumbre y owner; integridad, función, aislamiento, autenticación, observabilidad, rollback y aprobación; todos necesarios. Si alguno falta, HOLD. Un candidato listo para revisión no es un despliegue. Guardar plan con tiempos, resultados, limitaciones y artefactos minimizados.
