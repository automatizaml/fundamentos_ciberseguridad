# Anexo D — 43 verificaciones de staging no ejecutadas

[Índice](../README.md)

Este protocolo no es una guía para evaluar destinos arbitrarios. Requiere IdP, browser, DB, red y servicios de staging **propios y aislados**, cuentas/documentos ficticios, plan autorizado, registro de versiones y rollback. No usar credencial real ni modificar controles de producción. Las pruebas negativas se realizan por fixtures/suite controlada en aplicación propia, sin ataques ni carga masiva. Cada resultado debe registrar status/estado, evidencia redactada, alcance y revisión.

| N.º | Control | Procedimiento de aceptación | Oráculo |
|---:|---|---|---|
| 1 | Inventario | Comparar lista de rutas y clientes con política registrada | Sin rutas huérfanas; versión y responsable |
| 2 | Issuer | Confirmar issuer configurado/metadata | Coincidencia exacta sin URL arbitraria |
| 3 | Callback | Flujo legítimo de IdP en navegador fixture | State/nonce/transacción correlacionados |
| 4 | PKCE | Caso de test controlado de verifier erróneo | Canje rechazado, ningún token nuevo |
| 5 | Code | Caso de canje repetido de fixture | Sin segunda concesión |
| 6 | Redirect | Caso registrado de redirect inválido | Sin redirección fuera de registro |
| 7 | Type | ID token vs access token en API de staging | Rechazo tipo ajeno, sin efecto |
| 8 | Audience | Perfil token de otro RS en prueba propia | Rechazo sin lookup de recurso |
| 9 | Reloj | Exp, nbf y tolerancia con reloj de prueba | Fronteras según contrato |
| 10 | JWKS | Overlap nuevo/viejo y retiro | Aceptación/control en las fases correctas |
| 11 | JWKS failure | Indisponibilidad simulada de dependencia | Fail policy, sin aceptar token inválido |
| 12 | MFA | Alta y factor válido fixture | Método, auth_time y versión observados |
| 13 | TOTP | Repetición de código propio dentro de ventana | Reuso denegado y cuota |
| 14 | Passkey | Ceremonias registro/auth con navegador y autenticador propio | Verificación de challenge, RP ID, origen, UP/UV |
| 15 | Recuperación | Reemplazo de factor caso sintético | Identidad, notificación y revocación comprobadas |
| 16 | Cookie | DevTools atributos de cookie sin valor | Secure/HttpOnly/SameSite/ámbito según contrato |
| 17 | BFF | Inspección de respuesta y navegador | No access/refresh token en UI/storage/logs |
| 18 | CSRF | Caso controlado de mutación sin intención | Sin cambio; no sólo consola |
| 19 | Sesión | Rotación, idle y absoluto bajo clock test | ID anterior rechazado y exp |
| 20 | Logout | Logout RP y proveedor según perfil | Estado servidor y cookies, no sólo UI |
| 21 | Refresh CAS | Dos consumidores con fixture | Un ganador y política de reuso |
| 22 | Baja | Revocar cuenta A del staging | SLA medido también en trabajos |
| 23 | Servicio | Identidad workload y audiencia | No autoridad humana simulada |
| 24 | Sender | mTLS/DPoP real con SDK/IdP propio | Vínculo y contexto de proof verificados |
| 25 | API key | Alta, revocación y usuario de otra empresa | Scope mínimo y no cruce |
| 26 | RBAC | Matriz de roles y acciones | Permisos de función explícitos |
| 27 | ACL | Mismo ID lógico A/B | No bytes/metadatos ajenos |
| 28 | DTO | Propiedad tenant/estado fuera de contrato | Rechazo sin mutación |
| 29 | RLS | Rol aplicación + pool real | Tenant y política consistente |
| 30 | KMS | Separación de finalidad, rotación y retiro | Sin privadas en repositorio ni logs |
| 31 | Idempotencia | Respuesta perdida y reintento controlado | Un efecto, conflicto body distinto |
| 32 | Webhook | Firma de evento sintético y replay | Registro/efecto único, sin cuerpo en log |
| 33 | RAG index | Dos tenants con documentos similares | Candidatos autorizados ANTES del LLM |
| 34 | Citas | Recurso revocado o de otro tenant | No acceso por ID de cita |
| 35 | Cache | Misma consulta, sujetos/versiones distintas | No reutilización ajena |
| 36 | LLM | Propuesta de fixture fuera de herramienta | PEP deniega, no efecto |
| 37 | Approval | Cambio de argumentos/versión/exp | Rechazo y único efecto |
| 38 | MCP | Servidor propio preaprobado y metadata | Audience/tenant/egreso correctos |
| 39 | Budget | Pasos, tiempo y créditos bajo fixture | Corte antes de límite |
| 40 | Logs | Revisar evento authz y commit | Sin bearer/password/código/prompt real |
| 41 | Redis | Fallo/atomicidad emulado en instancia aula | No autoridad por error ni reuso |
| 42 | Restore | Restauración de datos y estado ficticios | No reactivar cuenta/key revocada |
| 43 | Canary | Versión exacta staging y rollback | Controles críticos aprobados por responsable |
