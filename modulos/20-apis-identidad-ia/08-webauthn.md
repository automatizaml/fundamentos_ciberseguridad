# 20.08 — WebAuthn y passkeys: challenge, firma, origen y RP ID

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L08-passkey_modelo.md) · [Código](codigo/passkey_modelo.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Ceremonias

Passkey representa credencial WebAuthn administrada por autenticador. En registro el RP emite challenge aleatorio específico, RP ID, opciones de usuario y políticas de verificación. Navegador y autenticador generan clave apropiada. Privada permanece bajo control del autenticador o mecanismos de sincronización; RP conserva ID de credencial, pública, usuario asociado y metadatos. RP ID se relaciona con dominio válido y no incluye puerto; origen es esquema, host y puerto. No son intercambiables.

En autenticación, RP emite challenge nuevo. El autenticador produce authenticatorData (hash del RP ID, flags UP/UV, contador y extensiones aplicables). Firma authenticatorData concatenado con hash de clientDataJSON. El RP verifica challenge y tipo de ceremonia, origen, hash RP esperado, flags requeridos, credencial, firma/algoritmo y política de contador/backup; challenge expira y se consume. Credenciales sincronizadas pueden tener contador no creciente; evaluar según perfil, no bloquear automáticamente sin entenderlo. Attestation depende de riesgo y política, no es requisito universal.

| Elemento | Comprobación |
|---|---|
| challenge | Aleatorio, único, ligado a contexto |
| origin | Origen confiable exacto |
| RP ID | Hash del RP ID configurado |
| UP / UV | Presencia / verificación cuando requeridas |
| credential ID | Vínculo con cuenta y registro |
| firma | Clave pública almacenada y algoritmo permitido |
| estado | Baja, consumo y política de contador |

### Resistencia a phishing y límites

No transmite contraseña reusable y está ligado a origen/RP; una firma producida para otro contexto no debe validar. Biometría local no implica que el RP almacene huellas. Passkeys sincronizadas vs vinculadas a dispositivo tienen diferencias de disponibilidad y garantía. La recuperación debe preservar el nivel exigido; una API mal autorizada sigue expuesta aunque tenga passkeys.

El código ECDSA usa mensaje JSON propio y challenge efímero, firma real y comprobación de vínculo. No construye authenticatorData, CBOR/COSE, clientDataJSON real ni attestation, **no es implementación WebAuthn**. No usa navegador/autenticador. En producción emplear biblioteca/IdP mantenido, validar políticas de origen, HTTPS, registro múltiple y recuperación. Probar navegador propio y autenticador real en staging. No simular presencia humana para cuenta de servicio.

**Pregunta:** la pública permite verificar sin conocer privada. Pero identidad deriva del registro confiable y acción de política, no de llave aislada.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L08-passkey_modelo.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R385, R393 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
