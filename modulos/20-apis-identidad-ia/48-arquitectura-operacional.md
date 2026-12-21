# 20.48 — Adopción técnica en FastAPI, Next.js, PostgreSQL, Docker y VPS

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L33-integrador.md) · [Código](codigo/integrador.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Diseño con capas y controles verificables

Elige IdP mantenido, registro de aplicaciones/confidential/public por entorno, issuer/redirect/aud exactos, scopes de funciones, keys en gestor, rotación y MFA/recuperación. BFF Next.js valida session/CSRF en route handlers y server actions, no envía tokens al browser, no cachea privado. FastAPI valida credencial mediante dependencia/middleware apropiado para evitar duplicación, además de autorización por acción/objeto; cada ruta declara contrato. RBAC/ABAC/ReBAC central con tests y versión; usar Pydantic/DTO estricto y body limit edge+app. No implementar un AS con snippets de módulo. PostgreSQL app role mínimo, políticas RLS y pool transaction-local; confirmar pruebas con rol real. Worker con identidad de servicio distinta, colas por tenant/autorización y reconciliación. Redis para sesión/refresh/cuota si diseño exige, atomicidad, TTL, persistencia y pérdida controlada; no copiar contador de memoria a producción.

Proxy/Nginx: TLS actual, ruta y upstream permitidos, no transmitir header de identidad de cliente sin validación, no cache privado, límites request body y timeouts coherentes con streaming y API. Docker: separar redes frontend/API/DB/worker, no publicar DB/Redis innecesariamente, secretos por gestor/mount controlado no .env público, mínimo privilegio, logs redactados; módulos 21–23 profundizan. VPS: parches, firewall/SSH, backup/restore de componentes, monitoreo de exp de cert y KMS, acceso administrativo MFA y mínimo. DNS/egreso conforme módulo 19. La confianza no nace de nombre de red o contenedor.

### Cronograma por entregables

| Etapa | Producto | Gate |
|---|---|---|
| Inventario | Rutas, identidades, datos, integraciones | Dueños y clasificación |
| Auth | IdP perfil, usuarios/servicios, MFA | Flujo real y recuperación |
| Sesión | BFF y revocación | Browser y baja medida |
| Authz | Matriz scopes/ACL, RLS y DTO | Dos tenants y estados |
| RAG | Filtro previo, cache, tools | Motor real y sin cruces |
| Operación | Auditoría/KMS, monitoreo, incidentes | Evidencia y rollback |

No cambiar producción primero: construir staging sintético, probar caso positivo y negativo, migración de autorizaciones por tenant, rollback si no hay compromiso y decisión humana. Si el IdP cae, sesión existente puede actuar conforme política limitada, no emitir identidad por error. Pruebas de red/DB/browsers/motores/LLM pendientes se registran explícitamente. No adaptar fixtures a credenciales reales.

**Pregunta:** el WAF puede limitar entrada, pero no sabe si Ana tiene permiso sobre documento id=7. Necesita la decisión de aplicación y DB; controles de infraestructura complementan.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L33-integrador.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R419, R418, R432, R434 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
