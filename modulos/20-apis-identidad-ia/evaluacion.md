# Evaluación del módulo 20 — 100 puntos

[Índice](README.md) · [Soluciones](soluciones.md) · [Talleres](anexos/F-casos-resueltos.md)

Resolver sin datos reales ni servicios externos. Pondera explicación de mecanismo, frontera, prueba positiva y negativa, y limitación. No se aprueba una afirmación de seguridad productiva por un test de modelo.

## Parte A — Teoría aplicada (40 puntos, 8 × 5)

1. Dibuja identidades, actor, clientes, AS, RP, RS y permisos de tenant de un portal de firma y un worker. Explica por qué autenticación no sustituye autorización.
2. Explica salt, KDF, pepper, cuota y MFA. Calcula memoria dominante de scrypt N=16384,r=8; diferencia costo de un factor TOTP frente a passkey. Describe riesgos de recuperación.
3. Dibuja Authorization Code + PKCE + OIDC, identificando state, verifier, challenge, nonce, code, access token, ID token y refresh. Especifica quién verifica cada elemento.
4. Diseña validación access JWT (issuer, audience, alg, kid, firma, claims, tiempos, perfil). Compara opaco, introspección, JWT y sender-constraining.
5. Calcula sesiones t0=0 absoluto 300, idle60, lectura t50, rotación t55, última lectura t100, reauth requerida para firma edad<120. Resuelve t119,120,160,300 y baja t110.
6. Diseña RBAC/ABAC/ReBAC para lector A, editor A, firmante A, admin B y worker. Diferencia RLS, permiso funcional y DTO.
7. Diseña RAG prefilter con A1,A2,B1, ACL por sujeto, citas/cache revocadas, generación y tool policy. Explica por qué autorización no depende de prompt.
8. Diseña alta, movimiento, baja y revocación de sesiones/refresh/keys/ACL/jobs; SLA, auditoría mínima y gate de staging.

## Parte B — Laboratorios (40 puntos, 8 × 5)

9. Ejecuta KDF/TOTP/passkey modelo y recuperación; explica qué es cripto real y qué ceremonia no se ejecutó.
10. Ejecuta PKCE, canje, JWT, ID token y JWKS; añade negativo sintético de audience o expiración. No imprimir valores.
11. Ejecuta sesiones y step-up; prueba límite absoluto tras rotación y baja; registra versión.
12. Ejecuta refresh y concurrencia; identifica estado usado, sucesor y familia, más rollback. Repite sólo temporal de aula.
13. Ejecuta política, autoridad SQLite y ASGI; demuestra no cambio a B y documento firmado, y lectura/edición permitida.
14. Ejecuta API keys, delegación e introspección; prueba scope/tenant/exp y efecto de revocación.
15. Ejecuta rag_acl/cache, tools y budgets; comprueba candidatos permitidos, consulta idéntica con versión distinta y herramienta no permitida.
16. Ejecuta aprobación SQLite, webhook e idempotencia; demuestra consumo único y rollback; documenta que side effect externo no se probó.

## Parte C — Caso integrador (20 puntos)

17. Firmatraza (8): matriz de identidad/rol/acción/estado/version, BFF/IdP, firma vinculada al documento, prevención de reuso, baja y evento commit, más cinco oráculos de staging.
18. Deepquery (8): diagrama de ingestion/corpus/index, filtro previo, memoria, delegación, tool/egreso, presupuesto y aprobación; cinco verificaciones reales pendientes.
19. Gate (4): ejecuta integrador y registra 26/38 PASA_LOCAL y 12 NO_EJECUTADO, con revisión, tipo de evidencia, responsable y próximo paso.

## Criterios

Para cada 5 pts: 2 mecanismo, 1 explicación frontera, 1 evidencia o cálculo correcto (donde práctico ejecutar), 1 límite/remediación. Casos C: 3 arquitectura, 3 invariantes/casos, 2 realismo por cada proyecto; gate 2 evidencia, 2 límites. Aprobación editorial y nivel de dominio no son certificación. Con >=90 domina diferencias y verifica; 75–89 sólido con brechas; 60–74 repasar; <60 recomenzar bloques. Test negativo que modifica datos ajenos invalida el caso.
