# Soluciones razonadas — Módulo 20

[Índice](README.md) · [Evaluación](evaluacion.md)

Son soluciones de referencia, no arquitectura única. Otras propuestas son válidas si conservan invariantes y tipos de evidencia.

## A

1. Persona u1 (sujeto), BFF RP/client, AS/OP emite token, FastAPI RS verifica aud/scope/tenant/rol/objeto, worker actor acotado por sujeto/tenant, DB rol/RLS. La firma depende además de identidad fresca, versión/hash y acto. IdP no conoce ACL de negocio.
2. Salt aleatorio por registro, KDF memoria/tiempo, pepper separado si se utiliza, cuota en ruta/cuenta/servicio y concurrencia. 128*16384*8=16 MiB aproximados más overhead; aula no recomendación. TOTP es HMAC/ventana y no resistente a phishing por sí; passkey usa asimétrica ligada a RP/origen bajo perfil. Recuperación no debe degradar garantía.
3. Cliente genera state/nonce/verifier; challenge S256 al AS; code retorno; state/issuer/redirect correlacionados; canje code/verifier y autenticación cliente confidencial; AS verifica challenge y consume; RP valida ID token nonce/issuer/aud/tiempos; RS access token para API; refresh sólo al AS. No ROPC ni implicit como defaults.
4. Perfil RS256 de aula: tamaño, header/alg/typ/kid local, firma con clave de confianza, iss/aud, exp/nbf/iat/coherencia, sub/tenant/scope/ver e identidad vigente. Opaco introspección autorizada online/caché; JWT local exige perfiles y revocación; sender-binding prueba adicional de clave y request según mTLS/DPoP, no permiso objeto.
5. Rotar conserva t0 (si no reauth). Caso firma edad 119 pasa frescura, 120 no, si todos demás controles correctos. Idle en 160 si última actividad 100 expira; absoluto límite 300. Baja 110 invalida versión aun si fresco. No confundir iat con auth_time.
6. Lector A con relación lee A; editor A dueño edita borrador con scope, no firmado; firmante acto/vínculo; admin B no A; worker tarea acotada. RLS defensa de filas según rol real, API función/estado/ACL y DTO propiedades/proyección. No asumir RLS en vector store.
7. Filtrar A1/A2/B1 primero por ACL+tenant+version, rankear permitidos, revalidar cita; cache por autoridad/corpus/versión, invalidación. Tool propuesta datos; PEP comprueba catálogo/esquema/recurso, presupuesto y aprobación. No modelo como PDP.
8. JML mapea vínculo confiable y versión, baja corta cuentas, sesiones/refresh/keys aplicables y jobs/caché. SLA t0 a último acceso en cada ruta. Auditar decisión y efecto, actor/sujeto/tenant, correlación, versión sin secretos. Gate por evidencia, no promedio.

## B

9. Scrypt real, sales distintas, frase correcta true, incorrecta false; TOTP HMAC real y reuso false; ECDSA desafío local firma válida/origen distinto falso/replay falso; recuperación usa digest y consumo secuencial. No WebAuthn ceremony, IdP, autenticación humana, KDF de producción.
10. Vector público S256, verifier correcto, otro falso/state replay. Código canjea una vez. JWT con otra aud/issuer/firmante/tiempo no válido; ID token nonce correcto, access no ID; JWKS overlap y retiro. Biblioteca criptográfica real, no metadata/IdP/TLS. No mostrar raw.
11. ID antiguo revocado tras rotación; nuevo válido, idle posterior no, absoluto preservado, versión/activo bloquean. Step-up edad y versión. Modelo local no cookies, Redis o browser.
12. Cliente incorrecto no consume, primer canje ROTADO, reuso REUSO revoca familia, sucesor INVALIDO. Trigger aborta inserción y usado=0 tras rollback. Dos hilos/dos conexiones aseguran multiconjunto observado, no orden; no motor distribuido ni IdP. Coordinar reintentos.
13. Matriz 24 subcasos: u1 A1 leer/editar A3 leer, u2 B2 leer, u3 ACL A1/A3 leer, bot ninguno. SQL UPDATE A1 v2, B1 y A2 firmado intactos, baja/versión denegada. ASGI 16 estados 401,401,200,404,404,404,404,422,413,200,200,200,403,200,200,401; antes intacto A/B, después Informe A y Contrato B; RAG a1/b1, no-store. No DB del ASGI ni RLS.
14. API key A doc:read válida, no B, no edit ni revocada; delegación scope rag:read, exp menor y actor retriever; introspección active sólo RS autor/autenticado, aud/exp/rev. No grants OAuth reales.
15. A/u1 a1, B/u2 b1, A/u3 a2; versión distinta vacío. Cache cambia tenant/actor/version. Herramienta doc permitido, otro denegado, campo adicional esquema, firmar desconocida. Reserva antes de ejecutar, saldo 2/924/7; no LLM/vector real.
16. Aprobación cambio de args/versión/permiso false, buen consumo true, repetición false, un efecto; trigger rollback usado=0. Webhook MAC body modificado/repetido/exp false; idempotencia retorna repetido sin segundo efecto y conflicto body distinto. No red, firma de proveedor ni side effect externo.

## C

17. Separar creador/firmante/revisor/admin/worker, estados BORRADOR/ENVIADO/FIRMADO, confirmación de hash/version y step-up, autoridad de actor/vínculo; BFF con sesión, IdP y tokens backend, FastAPI permisos/DTO, DB RLS/lock, documento privado, outbox, auditoría commit y revocación. Cinco oráculos: A/B, estado firmado, cambio versión, reuso firma, baja/step-up. No se acredita firma legal por autenticación.
18. Ingestión auth y cuarentena, chunks id/tenant/ACL/versión, retrieve prefiltrado, RAG context mínimo, cache autoritativa, cita reautorizada, herramientas atenuadas con aprobación y presupuesto. Cinco pruebas: candidatos antes de modelo, citas otro tenant, cache revocada, tool fuera de scope, aprobación args/versión/efecto. LLM, motor vector y MCP quedan pendientes de staging.
19. 26 PASA_LOCAL de 38, 12 NO_EJECUTADO, gate PENDIENTE. Registrar revisión, entorno, tests, evidencia local y responsables; fijar IdP, browser, WebAuthn, MFA provisioning, sender-binding, Redis, PG/RLS, vector, LLM, MCP, KMS y observabilidad. No desplegar API fixture.
