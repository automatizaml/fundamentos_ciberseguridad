# 20.28 — Backend for Frontend, sesión de navegador y Next.js

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L20-bff.md) · [Código](codigo/bff.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### BFF como frontera de tokens

Un BFF concentra intercambio OAuth y tokens en backend, entrega cookie de sesión al navegador y expone rutas limitadas de la aplicación. No debe ser proxy genérico que reenvía solicitudes o Authorization a cualquier destino. El navegador llama a rutas del BFF bajo política de origen, y BFF usa token del RS esperado, con audiencia y scopes adecuados. Si API es independiente, vuelve a verificar token y permisos; BFF no reemplaza autorización. Next.js puede tener server components, route handlers y server actions, todos requieren validación contextual. Ocultar variables en server sólo funciona si no se envían al cliente; no serializar secretos en props o respuesta.

```mermaid
flowchart LR
 B[Browser] -->|Cookie opaca y CSRF| F[BFF]
 F -->|Flujo OIDC y refresh custodiado| I[IdP]
 F -->|Access token audience específica| A[FastAPI]
 A -->|Tenant + ACL| D[(PostgreSQL)]
```

Cookie Secure HttpOnly SameSite acorde al flujo, host mínimo, expiración; sesión rotada después de auth. CSRF token asociado a sesión y origen/Fetch Metadata donde aplique, sin suponer CORS como autorización. No usar GET para mutar. BFF almacena tokens en gestor/estado cifrado protegido y con expiración, no imprime en errores. Refresh coordinado single-flight, logout revoca según contrato, controla cache no-store para privados. Frontend carga sólo proyección autorizada; JS puede ejecutar acciones si XSS, por eso CSP y protección DOM del módulo 19 siguen importando.

### Casos especiales

SPA sin backend puede usar cliente público Authorization Code con PKCE mediante biblioteca mantenida, almacenamiento de tokens acorde a amenazas y límites/revocación. BFF reduce exposición directa de token al navegador, aumenta responsabilidad de servidor, CSRF y sesión. En despliegue con subdominios distintos, site puede coincidir y origin diferir; cookies y preflight dependen de contexto. Preferir ruta same-origin del BFF cuando diseño lo permite; no wildcard. No asumir las defaults de Next.js en todas versiones: consultar guía de auth y probar render/cache.

El modelo bff.py comprueba contexto CSRF antes de actividad de sesión. No browser, cookie, Next.js, IdP ni OAuth reales. En staging autorizado prueba login/callback, atributo cookie, dos pestañas, rotación, logout, origen inesperado, cuenta revocada, cache/CDN y funciones de servidor. No conectar cuentas reales al fixture.

**Pregunta:** ¿BFF protege automáticamente de XSS? No, JS bajo origen puede realizar peticiones autenticadas. Limita exposición de token, pero acciones necesitan CSP, escape, CSRF donde aplique y autorización.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L20-bff.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R394, R413, R419 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
