# Anexo F — 32 recetas de diagnóstico y verificación

[Índice](../README.md)

Recetas para los modelos del módulo; las acciones se limitan a fixtures propios en memoria. Las últimas columnas expresan causas posibles y evidencia necesaria, no afirmaciones automáticas de vulnerabilidad.

| Síntoma | Comprobación y receta | Interpretación/decisión |
|---|---|---|
| Caso no autorizado al inicio | A: revisar aprobación auténtica, ámbito y revisión simbólicos | Detener sin redefinir permiso |
| Hora sin zona | A: comparar datetimes conscientes de zona | No asumir UTC |
| Cambio de revisión durante ensayo | A: contrastar identificación del candidato | Requerir nuevo alcance |
| Código 404 con cambio de fila | B: comparar estado antes/después | Falla de integridad aunque respuesta coincida |
| Código 404 con datos adicionales | B: comparar esquema y contenido | Falla de minimización |
| Caso sin salida | B/C: etiquetar NO_EJECUTADO | No computar pase ni falla observada |
| Cobertura inflada tras repetir prueba | C: contar ids únicos planificados | Repetición no aumenta universo |
| Todos los pases con casos bloqueados | C: distinguir A/E de A/P | No confundir tasa con cobertura |
| Error de UTF-8 | D: validar bytes antes de parseo | No reemplazar caracteres silenciosamente |
| Título equivalente en Unicode | D: comparar NFC y restricción de dominio | Separar caracteres, bytes y grafemas |
| Versión true aceptada | D/G: comprobar tipo exacto int | Booleano no es versión de negocio |
| Clave JSON duplicada | D: revisar object_pairs_hook | Eliminar ambigüedad entre parsers |
| Actor conocido pero inactivo | E/H: verificar permiso fresco | No aceptar rol previo |
| Homónimos multitenant | E/F: comprobar tenant e id | Identidad de objeto compuesta |
| Revisor también propietario | E: caso de autoaprobación denegada | Separación de funciones |
| Propietario no pertenece al ámbito | F: comparar FK compuesta de aula | Restricción del motor |
| CAS devuelve cero filas | F/G: comparar estado y versión esperados | No confirmar éxito |
| Conflicto revela objeto ajeno | G: revisar orden de autorización y versión | Contrato de minimización |
| Error después de UPDATE | H: comparar todas las filas y eventos | Rollback debe restaurar ambos |
| Transacción abierta tras excepción | H: comprobar in_transaction | Fallo de manejo de transacción |
| Evento registrado de operación revertida | H/L: contrastar unidades de confirmación | Éxito fantasma, revisar diseño |
| Clave idempotente reutilizada | I: comparar contenido y actor | Conflicto de intención o repetición legítima |
| Replay tras revocación | I: comprobar autorización actual | No reutilizar respuesta si ya no está autorizada |
| Dato cacheado tras cambio de política | J: comparar revisión, estado y permiso | Invalidación/versión de política |
| Purga elimina entrada ajena | J: verificar par tenant/id | Error de ámbito de invalidación |
| Saldo no cambia al denegar | K: comprobar invariante de consumo | Denegación no consume en este modelo |
| Evento con campo fuera de lista | L: revalidar esquema serializado | No incorporar título ni secretos |
| Copia legible pero no recupera estado | M: integridad, FK y comparación lógica | No declarar recuperación por apertura exitosa |
| Hash de evidencia diferente | N: reconducir representación y ancla | Identidad de bytes no autenticación |
| Retest con fixture distinto | O: verificar comparabilidad | NO_COMPARABLE |
| Revisión candidata no coincide | P: detener y revalidar | Evidencia del artefacto distinto insuficiente |
| Baseline inventado y regresiones pasan | R: mantener DEMOSTRACION y gate PENDIENTE | No cerrar vulnerabilidad real |

En cada receta, registrar requisito, resultado, revisión, alcance y decisión; si falla un control, investigar causa antes de alterar el oráculo. No adquirir permisos ni descargar material para forzar una prueba.
