# 20.09 — Sesiones opacas, rotación y expiración

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L09-sesion.md) · [Código](codigo/sesion.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Estado y cookie

Cookie puede transportar ID de sesión opaco. Navegador la envía según atributos; servidor busca estado, identidad vigente y permisos. Guarda vínculo a cuenta, instante de auth, métodos, tenant, versión y expiraciones. Una sesión autocontenida firmada necesita también estrategia de revocación. ID debe generarse por CSPRNG (ejemplo 256 bits), no correo ni timestamp; hash al reposo puede reducir exposición del raw. Secure HTTPS, HttpOnly si no requiere JavaScript, SameSite adecuado, ámbito mínimo de host, prefijo __Host- cuando aplica. Atributos no sustituyen CSRF ni autorización. XSS aún puede inducir peticiones.

Define t0=creación/autenticación, tlast=última actividad válida, Ta=absoluto, Ti=inactividad. Válida si now<t0+Ta y now<tlast+Ti, cuenta activa y versión coincide. En instante exacto de expiración se deniega. Actividad autorizada puede actualizar tlast, solicitud rechazada no debe prolongar sesión. Duraciones dependen de riesgo y garantía; no copiar valores de aula. En modelo Ta=300, Ti=60; rotación de ID en 55 conserva t0. Si cada rotación reinicia t0 sin reauth, la sesión puede vivir indefinidamente. Reautenticación completa puede crear sesión nueva; rotar login y cambios de privilegio.

### Sistemas distribuidos

Redis/base: TTL, versión, política de dispositivos, atomicidad y coherencia entre réplicas. Renovación necesita decisión sobre solicitudes paralelas con ID anterior, gracia mínima explícita o rechazo/reintento. Logout revoca estado y borra cookie, además de refresh según arquitectura. Logout RP no garantiza cerrar sesión del IdP u otros RP. Para mutación sensible, fallo de almacén se trata según política segura: no crear autoridad por defecto.

Sesion.py usa diccionario y reloj controlado; es secuencial. Prueba antiguo tras rotar, idle, expiración absoluta incluso tras renovar, baja y versión. No Redis, cookie real ni autenticación. Staging debe verificar loss de nodo, revocación/caché y persistencia.

**Pregunta:** borrar cookie en JS no prueba logout: el ID puede seguir válido en servidor. Comprueba que el anterior se rechaza y otros dispositivos siguen la política de cierre.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L09-sesion.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R394, R385 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
