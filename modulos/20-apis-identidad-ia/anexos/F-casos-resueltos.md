# Anexo F — Talleres longitudinales resueltos

[Índice](../README.md)

Los siguientes ocho casos conectan lecciones que no deben estudiarse aisladas. Trabaja con escenarios ficticios. Predice antes de revisar cada resolución. Los tiempos y costos ilustrativos no son políticas de producción.

## F1. Calcular vida de sesión, frescura y revocación

Supuestos: sesión en t=0, límite absoluto 300, idle 60; lectura autorizada t=50, rotación t=55, lectura t=100. La sesión conserva t0=0 después de rotar. En t=160 sin más actividad idle es 60; condición estricta falla. Si efectuáramos lecturas válidas cada 50 segundos, en t=300 exp absoluta falla igualmente. Autoridad de firma requiere auth_time=0 y edad <120, por tanto en t=119 aún fresca y t=120 no. Nuevo token emitido en t=118 (iat=118) no modifica auth_time si se obtuvo por refresh. Con baja de cuenta en t=110, versión de sesión anterior falla aunque ambos relojes pasen.

| t | Acción | Resultado según hipótesis |
|---:|---|---|
| 0 | Alta | Sesión válida |
| 50 | Leer | Actualiza idle |
| 55 | Rotar | ID viejo revocado, conserva alta |
| 100 | Leer con nuevo | Idle renovado |
| 119 | Firma si contexto exige frescura | Sólo si todos otros controles pasan |
| 120 | Firma auth_time 0 | Step-up pendiente |
| 160 | Leer si última actividad 100 | Vencida |

La última actividad de 100 se asume para el caso de idle; la firma de 119 es otra evaluación de política sin invocar sesión. En una aplicación real, una firma efectivamente autorizada también podría actualizar la actividad. No mezclar los dos relojes ni un evento hipotético con una mutación. Reproduce [sesiones](../09-sesiones.md) y [step-up](../10-stepup.md) y explica qué pasaría con clock skew. No inhabilitar expiraciones para evitar errores.

## F2. Diseño de concesión OAuth con tres clientes

Portal RP confidencial BFF, app móvil cliente público y conector backend de ingestión. Portal pide doc:read/doc:edit; usuario tiene lector A y concede lectura. Access token sólo doc:read y aud portal-api; RP usa ID token de aud portal-client para crear sesión local. Móvil usa Code+PKCE y redirect por perfil; no se le distribuye client_secret. Conector usa identidad de servicio y grant client credentials, scope ingest:write en su tenant, aud ingestion-api; no actúa como u1. Si el portal consume RAG, el retriever requiere credencial adecuada para rag-index y autoridad de sujeto/actor atenuada.

| Computación | Solución |
|---|---|
| Solicitudes doc:read, doc:admin | Intersecar con scopes permitidos y consentimiento/rol |
| Callback state anterior | Rechazar |
| ID token usado en RS | Rechazar por reglas de perfil |
| Token portal-api reenviado a rag-index | Denegar audiencia, obtener autoridad adecuada |
| Refresh amplía a doc:admin | Denegar, nuevo grant y política necesarios |
| Baja de usuario | Invalidar cuenta/sesión/refresh y permisos de recurso |

Usa [PKCE](../13-pkce.md), [OIDC](../15-oidc.md), [JWT](../18-jwt-validacion.md), [delegación](../29-delegacion.md). Dibuja secuencia de mensajes. Identifica quién genera cada artefacto y quién está autorizado para verificarlo. El navegador no controla tenant ni scopes, el IdP no decide ACL sobre documentos A/B.

## F3. Derivación de contraseña, cuota y capacidad del VPS

Fixture scrypt con N=16384, r=8: memoria dominante 128*16384*8=16.777.216 bytes (16 MiB). Un perfil de memoria 19 MiB en Argon2id es un ejemplo orientativo de OWASP, no equivalencia de seguridad con scrypt. Supón que proceso de aplicación y DB necesitan 512 MiB y sólo 256 MiB adicionales se reservan a verificación. El máximo aritmético 256/19≈13 operaciones sin overhead no es límite seguro; reservar margen, medir memoria/latencia/concurrencia y elegir menor concurrencia; ajustar KDF con criterios de seguridad y disponibilidad, no bajarla sin evaluación.

Si cuota fija permite 3 por minuto por cuenta y 30 globales, al borde dos ventanas pueden permitir 6 por cuenta en intervalo pequeño; token bucket cambia semántica, pero también necesita límite de KDF en vuelo. MFA de 6 dígitos, ventana 3 pasos: probabilidad aproximada hasta 3e-6 por intento aleatorio bajo uniformidad, por 3 intentos no más de 9e-6 bajo cota de unión. No calcular ataques ni probar contraseñas de sistemas reales. Se trata de dimensionar controles y entender por qué longitud/costo y cuota se complementan.

Repite [KDF](../04-passwords.md), [cuotas](../05-login.md), [TOTP](../06-mfa-totp.md). Anota latencia local con fixture si quieres, no uses tiempos como recomendación de producción sin benchmark representativo. Un verificador no reemplaza identidad de negocio.

## F4. Carrera de refresh, firma y aprobación

Estado de refresh familia F, token raw1 digest almacenado y usado=0. Dos consumidores R1/R2 intentan canje. En SQLite BEGIN IMMEDIATE, primero consume e inserta sucesor; segundo encuentra usado=1, revoca familia. Observación: resultados ROTADO/REUSO sin importar orden, sucesor inválido. Si inserción aborta, rollback deja usado=0. Riesgo legítimo: pérdida de respuesta y retry; coordinar cliente, no flexibilizar reuso indefinidamente.

Documento A id1 v1 y B id1 v1; u1 A editor, cuenta ver1. UPDATE condicionado a tenant, owner, estado, version de recurso e identidad. Edición correcta A→A v2; A v1 obsoleto, B id1, A firmado o u1 inactivo no actualizan. SQLite demuestra condiciones y transacción, no política RLS de PostgreSQL. Aprobación p1 para revisión doc1 args hash, versión 1; args/versión distintas no pasan. Consumo + efecto local único y rollback si INSERT falla. No confundir efecto local (fila de tarea) con envío, firma o confirmación de tercero.

Resuelve primero los estados esperados y compara demos [refresh concurrente](../49-refresh-concurrencia.md), [autoridad SQL](../50-autz-cas.md), [aprobación transaccional](../51-aprobacion-transaccion.md). En producción diseñar lock/aislamiento PostgreSQL real y outbox para side effects externos. No garantizar exactamente una vez de extremo a extremo por un test local.

## F5. RAG y caché: cálculo de candidatos permitidos

Corpus A1, A2, B1; similitudes ilustrativas .81, .79, .95; u1 A ACL={A1}, u3 A ACL={A2}, u2 B ACL={B1}. Top-k=2 global devolvería B1 y A1; filtro posterior entregaría A1 pero ya procesó B1 en frontera. En prefiltrado A1 sólo corresponde a u1. Si u1 y u3 hacen misma pregunta, cache por query sola da fuga posible. Clave con tenant+subject+ACL_version+corpus+query distingue; versión incrementada genera clave diferente. Una clave hash no cifra contenido ni elimina valores viejos. Invalidar y definir retención.

Para cita A1, revalidar antes de mostrar vista previa. Si ACL cambia mientras run está activo, revalidar antes de enviar al modelo, y antes de responder/citar cuando corresponda. No usar la cita como capacidad universal. Un usuario que pregunta por todos los sueldos en A no necesariamente puede ver ACL reservada del área RRHH A. La arquitectura impone permisos por registro/campo, no instrucción del prompt.

Ejecuta [RAG ACL](../34-rag-acl.md), [caché](../35-rag-cache.md) y [Deepquery](../47-deepquery.md). Distingue scores ilustrativos de scoring real del programa que usa palabras, no embeddings. Prueba motor de vector store propio en staging adicional, observando candidato y contexto, no sólo respuesta.

## F6. Agente, herramientas y presupuesto

Usuario A solicita resumen de contrato. Autoridad rag:read con doc1. Modelo propone consultar_documento doc1 (permitido lectura), consultar_documento doc2 (denegado ACL), firmar doc1 (herramienta no expuesta), consultar_documento doc1 con campo tenant B (schema inválido). No ejecutar herramientas en aula. Para revisión de borrador, humano aprueba exactamente doc1 y versión v1, exp60, acción revisión. Si propuesta cambia argumentos o documento v2, nueva aprobación; si se revoca principal, no ejecutar aunque hash coincida.

Run presupuesto tres pasos, 1024 bytes, 10 créditos. Reserva 100/3, quedan 2/924/7; reserva 1000/3 denegada sin modificar; valores negativos false. En producción contar reintentos, timeout total, tokens/retrieval y concurrencia. Si modelo insiste, terminar; no ampliar cuota por texto de modelo. Si una herramienta requiere egreso, destino preaprovisionado y audiencia adecuada, control del módulo 19. No inyectar secreto de API key al prompt.

Ejecuta [tools](../37-tool-policy.md), [aprobación](../38-aprobacion.md), [presupuesto](../40-do-w.md). Diseña tabla de tool/action/resource/scope/impacto/aprobador y coloca PEP fuera del LLM. Señala qué se puede automatizar sin acto irreversible.

## F7. Revocación y SLA de baja

Baja t=100. JWT exp=300 sin estado online: última aceptación teórica antes de 300. Cache de permiso refrescada t=99 TTL 30: ventana hasta t=129 si no hay invalidación. Worker autorizado al encolar t=99 y ejecuta t=219 sin revalidación: fallo de diseño, no se justifica por cola. No sumar 200+29+119; evalúa cada ruta, interacción y máximo. Objetivo ejemplo de SLA <= 15s de baja exige estrategia concreta de estado/invalidación y pruebas, no se implementa en aula.

Plan: incremento de versión, invalidar sesiones+refresh, retirar keys personales si aplicable, revalidación de cuenta por request sensible, cache versión/invalidación, revalidación en cola y antes de recuperar/servir citas, resolución de trabajos inciertos, logs de decisión y efectos. Al restaurar backup, revisar lista vigente de revocaciones. Medir t0 a último acceso permitido en staging con dos tenants y tareas ficticias; revisar p95 y máximo, no borrar historia de evidencia.

Ejecuta [JML](../32-provision.md), [revocación](../45-revocacion.md) y ASGI, verifica caso baja de A. Prueba real de distribución queda pendiente.

## F8. Decisión build vs integrar proveedor de identidad

Una PyME con FastAPI/Next.js podría construir login básico, pero IdP completo necesita política de contraseñas, MFA/passkeys, recuperación, emisión, metadata, OIDC/PKCE, refresh/logout, rotación, reauth, auditoría, patching y soporte. El costo no es sólo desarrollo initial; incluye incidentes, actualizaciones, recuperación y política por tenant. Integrar IdP mantenido reduce código criptográfico/protocolario propio, pero no elimina autorización SaaS, RLS, control de objetos, sesión RP, cache y RAG. Comparar opciones autoalojada o gestionada por requisitos de privacidad, residencia, operación, presupuesto y capacidad del equipo; confirmar datos/términos reales de proveedor antes de elegir. No se recomiendan proveedores particulares ni se conectan cuentas.

Rubrica: soporte de perfil OAuth/OIDC, MFA resistente a phishing, recuperación, revocación/SCIM, multiempresa, exportación/migración, auditoría sin secretos, alta disponibilidad, backup y restore, seguridad del despliegue y capacidad operativa. Pilotear un tenant de staging con identidades ficticias; no migrar producción sin inventario, plan reversible y validación.

Resultado esperado: decisión arquitectónica razonada, no código de IdP improvisado. Mantener responsabilidad de negocio en FastAPI y DB, y autoridad externa del LLM.
