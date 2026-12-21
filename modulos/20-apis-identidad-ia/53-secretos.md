# 20.53 — Custodia de claves, secretos, rotación y mínimos privilegios

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L16-jwks.md) · [Código](codigo/jwks.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Diferenciar materiales criptográficos

Una organización maneja claves TLS, privada de firma JWT, claves HMAC de webhooks, API keys, pepper, secretos OAuth, credenciales DB, llaves de almacenamiento y claves de cifrado de backups. Cada familia tiene propietario, finalidad, origen, acceso de proceso, período, rotación, revocación, recuperación, evidencias y dependencias. No reutilizar material entre protocolos: verificar JWT no necesita privada, HMAC webhooks sí compartido acotado; DB role no debe acceder al gestor entero; secreto de integración A no se comparte con B. Secretos no se versionan en Git, no se imprimen al ejecutar comando, no se incluyen en images/layers ni en variables frontend. Evita montar todos los .env en worker de parsing.

La rotación rutinaria tiene convivencia y verificación: provisionar nuevo, distribuir vía gestor, comprobar quién usa anterior, activar nuevo y retirar viejo. Revocación por compromiso es urgencia: cortar autoridad y coordinar incident response, evaluar efecto sobre tokens y claves dependientes; no mantener clave comprometida por período normal de overlap. Identificar uso y expiración sin revelar material. Si KMS firma, app solicita firma bajo permiso concreto, no exporta privada; registra key id/versión, no token. Un KMS no valida el significado de claims ni sustituye autorización del emisor: si servicio con permiso de firma arma token indebido, criptografía confirma firma pero autoridad errónea.

### Backup y recuperación

Guardar material de larga vida sólo según política, cifrado y acceso segregado, prueba restore sin secretos reales. Una clave revocada no debe volver a activarse por restaurar un estado antiguo. Versiones de configuración, claves y DB deben reconciliarse antes de recuperar. Si un gestor cae, no fallback a secreto hardcoded; define operación degradada, cache limitada y fail closed sensible. Rotar claves de servicios con overlapping acotado, probar dependencias y rollback que no reactive material comprometido. En Docker/VPS, acceso de root/administrador afecta cualquier secreto de runtime; hardening y segregación importan, no confiar en un nombre de variable.

La práctica JWKS usa claves efímeras RSA y verifica overlap y retiro. Passwords, TOTP, webhook, API keys generan material efímero en memoria, no KMS. El catálogo de referencia tiene comandos de ayuda/inventario de versión, no dumps de secretos, no invocaciones sobre tu VPS. Staging propio verifica distribución, permisos, revocación, ciclo de certificados y restore sintético, sin publicar materiales.

**Pregunta:** rotar una privada de firma JWT no cambia permisos inválidos ya emitidos si se siguen aceptando claves/tokens antiguos. Diseña expiración/revocación y verificación del RS.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L16-jwks.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R405, R406, R434 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
