# 20.44 — Device flow, aplicaciones móviles y clientes públicos

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L13-pkce.md) · [Código](codigo/pkce.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Cliente público y dispositivos

Dispositivo sin navegador cómodo ni entrada de texto apropiada puede usar Device Authorization Grant (RFC 8628) si AS lo soporta. El dispositivo obtiene device_code, user_code, verification_uri y tiempo/polling; el usuario usa su navegador para autenticarse y autorizar contexto explícito. El cliente consulta token endpoint según intervalo y errores definidos (authorization_pending, slow_down, acceso denegado, expiración). No imprimir device_code o access/refresh; user_code representa canal de interacción corto, requiere límites, expiración y verificación de qué dispositivo/cliente se autoriza. No utilizar el flujo como reemplazo universal de Authorization Code + PKCE para apps con navegador.

En app nativa normalmente usar navegador del sistema y redirect de acuerdo con perfil de aplicación y OS, no webview embebida que recopile contraseña. PKCE protege canje; HTTPS claimed redirects o app links/loopback específicos según perfil, exactitud y asociación de aplicación. Cliente público no almacena client_secret compartido con garantía; usar storage protegido del OS para tokens, revocación y actualización. No abrir redirect arbitrario por parámetros del usuario. Seguridad local del dispositivo (bloqueo, actualización, pérdida) afecta credencial; no equivale a server auth.

### Riesgos de interacción

Usuario debe ver qué dispositivo, cuenta y cliente se están autorizando; no ingresar códigos enviados por terceros fuera de flujo esperado. El servidor limita intentos de user_code, protege device_code, no presenta detalles sensibles ni acepta polling demasiado rápido. No instalar mecanismos de login en scripts genéricos que registran código/token. En automatización unattended, client credentials con servicio mínimo suele corresponder mejor si no se actúa por usuario. No simular consentimiento humano mediante un job ni compartir refresh de persona. Para CLI propio, callback local de vida corta y exacta configuración conforme SDK; este módulo no abre sockets.

La práctica PKCE verifica sólo challenge/correlación de un flujo ficticio; NO ejecuta device flow, navegador, móvil o callback loopback. Se propone tabla de aceptación: código expira, usuario deniega, polling interval respetado, otro dispositivo no se autoriza, baja y revocación, retorno/reanudación. Ejecutar sólo con IdP y dispositivos de staging propios.

**Pregunta:** ¿device flow es adecuado para un worker que nunca tiene usuario? No necesariamente. Si actúa por sí mismo, identidad de servicio y grants apropiados reducen dependencia de cuenta humana.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L13-pkce.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R400, R402, R435 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
