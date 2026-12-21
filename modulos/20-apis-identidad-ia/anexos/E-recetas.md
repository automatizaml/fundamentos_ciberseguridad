# Anexo E — 75 recetas de diagnóstico defensivo

[Índice](../README.md)

Sólo copias y staging autorizados. Primero reproducir caso artificial y revisar versión/configuración de confianza; luego corregir control y repetir negativo/positivo y verificar efectos. No desactivar controles, copiar tokens ni usar destinos ajenos.

| N.º / síntoma | Área | Comprobación | Evidencia de salida |
|---|---|---|---|
| 1. Login no funciona | Auth | Identificar proveedor/cliente y etapa exacta; cotejar callback y reloj de staging | Flujo legítimo y negativa visibles |
| 2. Usuario no existe | Auth | Revisar vínculo issuer/sub y alta, sin revelar existencia al cliente | Cuenta local explícita |
| 3. KDF consume RAM | Contraseña | Benchmark fixture con límite de concurrencia, perf/latencia y memoria | Costo sostenible sin reducir perfil a ciegas |
| 4. Perfil KDF cambiado | Contraseña | Rehash tras verificación correcta y transacción | Nuevo perfil versionado |
| 5. Errores distintos de login | Auth | Comparar respuestas y distribución temporal en fixtures | Sin diferencia innecesaria |
| 6. Muchos fallos | Cuotas | Separar cuenta/red/servicio y latencia; evitar bloqueo indefinido | Presupuesto y recuperación medidos |
| 7. TOTP no entra | MFA | Revisar paso, reloj y alta; no aceptar ventana infinita | Ventana acotada |
| 8. TOTP repetido | MFA | Comprobar consumo atómico por factor | Segundo uso rechazado |
| 9. Factor perdido | MFA | Aplicar recuperación verificada y revocar antiguo | Nuevo factor bajo política |
| 10. Origen passkey falla | WebAuthn | Comparar RP ID, origin y configuración de navegador | Ceremonia propia correcta |
| 11. Firma passkey válida pero no acceso | Authz | Comprobar cuenta/tenant/rol después de auth | Permiso de recurso independiente |
| 12. Counter de passkey cambió | WebAuthn | Revisar tipo sincronizado y política de señales | Decisión conforme al autenticador |
| 13. Cambio password no baja sesiones | Sesión | Revisar estado de sesión y refresh bajo política | Revocación comprobada |
| 14. Idle no expira | Sesión | Rastrear actividad y frontera exacta, no extender por fallos | Exp al límite |
| 15. Rotación reinicia absoluto | Sesión | Separar t0 de ID nuevo | t0 preservado si no reauth |
| 16. Cookie no llega | BFF | Revisar atributos y contexto de sitio/origen | Ámbito correcto |
| 17. Cookie demasiado amplia | BFF | Revisar dominio/path/host y subdominios | Credencial no viaja innecesariamente |
| 18. PATCH sin CSRF | BFF | Token ligado a sesión y origen; probar estado | No mutación |
| 19. State inesperado | OAuth | Verificar transacción y múltiples pestañas | Callback no correlacionado denegado |
| 20. PKCE no coincide | OAuth | Confirmar verifier de misma transacción y S256 | Canje propio correcto |
| 21. Redirect distinto | OAuth | Comparar registro exacto y retorno | Sin destino no registrado |
| 22. Issuer mezclado | OAuth | Ligar AS a transacción y metadata | Code no se envía a otro AS |
| 23. Code repetido | OAuth | Comprobar consumo transaccional | No segundo token |
| 24. ID token en API | OIDC | Separar aud/typ y reglas de evaluación | Rechazo en RS |
| 25. Nonce ausente o distinto | OIDC | Verificar transacción y claims | No sesión creada |
| 26. Auth_time viejo | Step-up | Separar iat y auth_time; solicitar nueva autenticación | Acto sólo fresco |
| 27. aud errónea | JWT | Verificar perfil/API esperada | 401 sin efecto |
| 28. kid desconocido | JWT | JWKS confiable, refresh controlado y fail policy | No nueva clave arbitraria |
| 29. Firma inválida | JWT | Revisar key/alg configurados, no desactivar verificación | Credencial no válida |
| 30. exp/nbf incoherente | JWT | Reloj, NumericDate y duración | Fronteras comprobadas |
| 31. Rol firmado obsoleto | Authz | Estado actual y versión local | No autoridad por claim viejo |
| 32. Rotación pierde clientes | JWKS | Overlap, publicación previa, relojes y cache | Nuevo/antiguo durante ventana |
| 33. Clave revocada aceptada | JWKS | Invalidación de cache y revocación | Retiro efectivo |
| 34. Introspección no disponible | Token | Política de cache TTL y fail closed para sensible | No active por error |
| 35. Refresh reuso | Refresh | Single flight, familia/cliente, evento y estado | Familia revocada conforme política |
| 36. Refresh timeout | Refresh | Reconciliar respuesta perdida, sin reintento ciego | Reauth o contrato seguro |
| 37. Dos refresh simultáneos | Refresh | Prueba CAS/lock con conexiones independientes | Un ganador y cláusula reuso |
| 38. Refresh excede TTL familia | Refresh | Verificar exp absoluta conservada | Sin renovación ilimitada |
| 39. Access sigue tras baja | Revocación | Medir JWT, cache, sesiones y jobs | SLA observado |
| 40. Mismo key en todos servicios | Secretos | Inventario finalidades y segmentar | Credencial por workload |
| 41. Key en frontend | API key | Retirar y revisar alcance, canal BFF | No secreto público |
| 42. Key de A usada en B | API key | Vínculo tenant/permiso/exp | Rechazo |
| 43. Servicio con rol humano | M2M | Distinguir client credentials y delegación | Actor separado |
| 44. Audience de downstream | Delegación | Atención a token de recurso específico | No forwarding universal |
| 45. Scopes excesivos | OAuth | Intersección cliente/consentimiento/rol | Atenuación |
| 46. DPoP/mTLS no vincula | Sender | Revisar perfil, proof/clave y canal real | No aceptar otro poseedor |
| 47. GET muta documento | HTTP | Rediseñar acción y contrato CSRF | Lectura segura |
| 48. Body enorme | API | Límites edge/app/streaming | 413 antes de efecto |
| 49. JSON ambiguo | DTO | Schema, claves duplicadas y tipos | 422 sin cambio |
| 50. Body tenant | Authz | Derivar tenant del principal | Sin transferencia de autoridad |
| 51. Rol editor otro cliente | ACL | Predicado tenant+acción+relación | No bytes B |
| 52. Documento firmado editable | Estado | Transición explícita y versión | No sobreescritura |
| 53. Race de versión | DB | UPDATE condicional y control de aislamiento | Una transición conforme |
| 54. RLS no funciona | PostgreSQL | Rol app/pool y política vigente en staging | Dos tenants aislados |
| 55. Idempotencia cruza cuenta | API | Namespace actor/tenant y revalidación | No resultado ajeno |
| 56. Webhook falla MAC | Integración | Canonicalización oficial, tiempo y key activa | Firma fixture válida |
| 57. Webhook repetido | Integración | Ledger único y transacción | No efecto duplicado |
| 58. Evento de baja antiguo | Provision | Versionar/ordenar y reconciliar | No reactivar desde evento viejo |
| 59. Usuario movido de rol | Provision | Versionar y revisar cachés/keys | Anterior denegado |
| 60. Consulta RAG global | RAG | Filtrar en motor antes de contexto | Sólo chunks permitidos |
| 61. RAG pierde resultados | RAG | Distinguir prefilter y ANN recall dentro de ACL | No compensar quitando filtro |
| 62. Cita ajena | RAG | Reautorizar lookup y versión | No acceso por cita |
| 63. Cache mezcla sujeto | RAG | Clave autoridad/versión/corpus e invalidación | No respuesta cruzada |
| 64. Memoria tras baja | RAG | Revalidar conversación y checkpoints | Contexto anterior inaccesible |
| 65. Tool desconocida | Agente | Allowlist y schema fuera de LLM | No ejecución |
| 66. Tool propone doc ajeno | Agente | Autoridad contextual y permiso objeto | No bytes ni efectos |
| 67. Cambio de argumentos aprobados | Agente | Hash, versión y nueva aprobación | Rechazo |
| 68. Doble aceptación | Agente | Consumo y efecto transaccionales | Un efecto |
| 69. Agente excede presupuesto | Agente | Reserva previa de pasos/bytes/créditos | Detener antes de costo |
| 70. MCP destino no registrado | Conector | Registry, egress y metadata confiable | Ninguna conexión arbitraria |
| 71. Conector pide permiso nuevo | Conector | Revisión de tool/version y mínimo scope | Sin grant implícito |
| 72. Token aparece en logs | Auditoría | Redactar headers/query y retirar credencial | Sin raw y evento trazable |
| 73. Status éxito pero sin commit | Auditoría | Distinguir decisión de policy y efecto | Evento commit coherente |
| 74. Observabilidad no conecta | Gate | Registrar alcance y NO_EJECUTADO | No declarar postura real |
| 75. Modelo reporta gate local | Gate | Clasificar modelo/biblioteca/motor/staging | Pendientes explícitos |
