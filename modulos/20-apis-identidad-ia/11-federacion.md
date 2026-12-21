# 20.11 — Federación, SSO, cuenta local y vínculos

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L11-identidad_federada.md) · [Código](codigo/identidad_federada.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Vínculos estables

Federar significa confiar en declaraciones de un proveedor sobre autenticación/sujeto en condiciones pactadas. El RP vincula a cuenta local mediante (iss, sub), no sub aislado o email mutable. Dos emisores pueden asignar el mismo sub. email_verified sólo representa comprobación de dirección según proveedor, no membresía ni rol. Autovincular por correo es peligroso si se recicla.

En integración empresarial define quién registra proveedor por tenant, issuer permitido, cliente, redirect, roles/grupos, política de autenticación y baja. No aceptar issuer del cuerpo/token para descargar claves. Discovery inicia desde metadata confiable; URI y claves bajo política SSRF, TLS y coincidencia de issuer. Cada tenant limita mapeo a roles propios; un grupo admin externo no concede administración global.

### Ciclo de aprovisionamiento

JIT puede crear cuenta en primer login si membresía comprobada; SCIM y sincronización administran altas, cambios y bajas. ID token vigente no demuestra que empleo/cliente siga activo si la baja no propagó. El IdP controla autenticación, el SaaS relaciones y recursos locales. Si se usa SAML empresarial, validar firma, destinatario, issuer, audiencia, vigencia y correlación con biblioteca mantenida; no parsear manualmente XML de aserciones. OIDC no es cualquier JWT.

Identidad_federada.py contiene emisores ficticios con sub p-1 que apuntan a u1 A y u2 B; cruce y baja fallan. No conectores o IdP reales. Migrar proveedor es operación delicada: propietario organiza tabla de vínculos, comprobaciones de no duplicación, rollback, identidad de negocio estable de documentos y auditoría. No autovincular por un correo. Revocar acceso no elimina evidencia histórica; política de conservación se estudia posteriormente.

**Pregunta:** si una persona trabaja para dos empresas con mismo correo, roles de A y B pueden diferir. Emite o resuelve contexto por tenant, sujeto global no confiere autoridad global.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L11-identidad_federada.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R378, R397, R398 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
