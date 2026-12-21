# 19.07 — Cookies, sesión, SameSite, Secure, HttpOnly y atributos

[Índice](README.md) · [Laboratorio 07](laboratorios/L07-cookies.md) · [Código](codigo/cookies.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

Una sesión web suele representarse por un identificador que el navegador conserva y reenvía automáticamente conforme a reglas de cookies. El servidor relaciona la credencial con una sesión activa, identidad y estado; almacenar sólo un texto en cookie no autentica por sí mismo. En el modelo de credenciales ambientales, una solicitud iniciada desde otro sitio puede incluir cookie dependiendo de política y contexto; esto explica por qué una operación con efecto requiere confirmar intención, no sólo existencia de sesión.

Secure limita envío por canales considerados seguros; HttpOnly impide acceso directo desde ciertas APIs JavaScript, pero un script que ejecuta dentro del origen aún puede realizar solicitudes con sesión y leer datos permitidos por aplicación. SameSite limita envío en escenarios cross-site, dependiendo del atributo y tipo de navegación. Strict es restrictivo, Lax permite ciertos casos de navegación superior y métodos seguros; None permite contexto cross-site sujeto a requerimientos como Secure y política del navegador. No confiar en defaults históricos o excepciones temporales del navegador. Domain amplía alcance a subdominios; sin Domain se crea una cookie host-only. Path limita envío, no es una frontera de seguridad completa frente a scripts del mismo origen. Max-Age/Expires gestionan expiración del cliente; el servidor debe revocar sesión y validar vigencia independientemente.

El prefijo __Host- exige restricciones de soporte navegador: Secure, Path=/ y sin Domain. Ayuda a reducir ambigüedad de alcance, no autentica ni sustituye rotación. Separar cookies de sesión, preferencias y antifalsificación. Si se usan tokens bearer accesibles a JS, el modelo de amenaza cambia; la ausencia de cookie en un endpoint no elimina riesgos XSS o autorización, y el almacenamiento de token tiene sus propios límites. La arquitectura de autenticación, OAuth y sesiones se profundiza en módulo 20.

El programa cookies.py compara una declaración de aula con __Host-sesion, Secure, HttpOnly, SameSite=Lax, Path=/, Domain ausente y duración máxima sintética de 900 segundos. La elección de Lax es para este diseño, no obligación universal; ajustar según navegación de login/consentimiento y threat model. No emite cookie, ni simula almacenamiento o envío de navegador. Especificar además rotación tras login/cambio de privilegios, cierre de sesión, caducidad server-side y protección ante reutilización. Las credenciales reales nunca se imprimen en logs.

Para un SaaS con frontends en subdominios, es importante evaluar si compartir cookies de dominio crea autoridad adicional no deseada. Una arquitectura BFF puede mantener una sesión host-only del frontend y comunicar al backend mediante identidad de servicio, pero exige controles de proxy y autorización de cada recurso. La sesión no se deriva de Host ni de tenant proporcionado por cliente.

**Prueba conceptual:** identifica tres casos de SameSite, un riesgo que HttpOnly no mitiga y un requisito de revocación. Prueba modelo alterando secure, domain, path o duración. No se declara autenticación o cookie real verificada.

## Referencias

R328, R337, R338; consultar [fuentes primarias](../../docs/referencias.md).
