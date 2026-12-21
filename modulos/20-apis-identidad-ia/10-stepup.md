# 20.10 — Step-up, auth_time y autenticación fresca para firma

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L10-stepup.md) · [Código](codigo/stepup.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Frescura de identidad frente a vigencia

Un token válido durante cinco minutos puede representar autenticación original de horas. iat es fecha de emisión de token; auth_time es instante de autenticación. Refresh no implica reauth humana. Permite lectura ordinaria, exige método y frescura apropiados para firma, exportación de nómina, alta de API key, cambio de cuenta bancaria o factor. No basta etiqueta MFA, define método, riesgo, tiempo, acción y estado.

Firma requiere vincular acto a documento, hash/versión, identidad, finalidad y plazo. Autenticación confirma control de credencial; consentimiento es flujo propio. Documento cambia entre vista y confirmación: volver a presentar y aceptar nuevos bytes, transacción. Módulo 12 estudia firma/evidencia; MFA no certifica conformidad jurídica.

| Acción | Contexto ilustrativo | Efecto |
|---|---|---|
| Listar | Sesión vigente y alcance | Lectura |
| Editar | Objeto, estado y versión | Borrador |
| Firmar | Auth reciente, factor exigido, confirmación bytes | Transición única |
| Exportar | Permiso explícito, límites/finalidad | Egreso |
| Cambiar factor | Reautenticación y aviso | Revocación previa |

El fixture exige edad <120 y etiqueta resistente_phishing para firmar. Etiqueta proviene de contexto ficticio, no input. No significa AAL ni acr/amr real. En OIDC, mapear acr/amr conforme al acuerdo y documentación del proveedor. RFC 9470 contempla challenge de autenticación insuficiente según arquitectura; usar protocolos soportados, no inventar ajuste. Si el recurso rechaza, cliente inicia step-up; tras nueva credencial repite acto y API comprueba documento/version. No conservar una solicitud de alto impacto autorizada indefinidamente.

### Evidencia

En auth_time=0, 119 pasa, 120 no. Token exp 300 no cambia frontera. Si baja en 50, versión anterior no coincide. Registra decisión de step-up y acción por separado; no registrar token. Aprobación posterior no amplía scopes. El código no integra IdP, authenticator ni firma productiva.

**Pregunta:** un refresh a los 119 no reinicia auth_time. ¿Por qué? Porque entrega credencial API bajo concesión vigente, no demuestra nueva autenticación humana.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L10-stepup.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R385, R395, R396 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
