# 20.43 — Proyecto integrador, criterios de liberación y evidencia

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L33-integrador.md) · [Código](codigo/integrador.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Componer invariantes, no promediar seguridad

Proyecto ficticio portal documental: usuarios A/B, servicio buscador, IdP previsto, BFF, API, DB/RLS, almacén de documento, vector store, LLM y conectores. El integrador ejecuta funciones de cada módulo y clasifica PASA_LOCAL/FALLA o NO_EJECUTADO. Un resultado local de modelo explica criterio, no confirma garantía de componente real. Si 26/38 pasan, 68,4% local no significa que portal es 68,4% seguro. Un control crítico ausente puede bloquear liberación independientemente de número de otros.

Criterios ejecutados: identidad, KDF, cuotas, TOTP, recuperación, firma challenge modelo, sesión, step-up modelo, PKCE, código, JWT, ID token perfil, key lifecycle, refresh SQLite, API key, política objeto, delegación, webhook, RAG ACL/cache, tools, aprobación y ASGI. Adicionalmente, tres controles reales SQLite: concurrencia refresh, autorización en UPDATE condicional y aprobación/efecto transaccional. Los doce pendientes incluyen IdP, browser BFF, WebAuthn real, MFA provisioning, sender binding, Redis concurrencia, PostgreSQL RLS, vector store, LLM, MCP/egreso, KMS y observabilidad staging.

### Gate por evidencia

Cada requisito debe tener id, escenario positivo, caso negativo, oráculo, revisión de código, entorno/versiones, tipo de evidencia, resultado, responsable y retest. Clasificar obligatoriedad según amenazas y criticidad. Ejemplo: aislamiento de tenant no se cierra por prueba de API si vector store real recibe query sin filtro. En staging propio e aislado, dos tenants con documentos sintéticos; emitir credencial por IdP real, login/refresh/step-up, buscar y citar, reemplazar permisos, baja, token anterior rechazado, registrar trazas sin datos. Simular fallo de dependencias en entorno controlado, no deshabilitar controles de producción. Probar recuperación y rotación antes de anunciar release.

### Adopción escalonada

Fase 1 inventario de identidades y rutas; 2 IdP/profile; 3 autorización por objeto/campo/tenant; 4 ciclo de sesión/refresh/revocación; 5 RAG y tools; 6 auditoría, cuotas y verificación. No migrar todo de una vez sin rollback. Plan de despliegue, prechecks, canary interno autorizado y observación de errores/latencia y revocación. Release requiere revisión independiente, owner, riesgo residual, rollback y respuesta incidente. Integrar módulos 17–19 para DevSecOps, DB y navegador.

El código integrador llama demos y criterios explícitos, devuelve 26 PASA_LOCAL y 12 NO_EJECUTADO en entorno probado. Gate PENDIENTE. No utiliza data ni servidores del titular y no sustituye auditoría real.

**Pregunta:** un control "NO_EJECUTADO" no es fallo confirmado ni aprobado. Es ausencia de evidencia; el gate de aceptación no se cierra sin ella si obligatoria.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L33-integrador.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R380, R417, R434 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
