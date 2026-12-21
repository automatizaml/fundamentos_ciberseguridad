# 20.06 — MFA, HOTP y TOTP: mecanismo y ventanas de tiempo

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L06-totp.md) · [Código](codigo/totp.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Factores y garantías

MFA combina factores independientes: conocimiento, posesión e inherencia (biometría asociada a autenticador). Dos preguntas de conocimiento no son dos factores. TOTP puede transmitirse al sitio equivocado; no es automáticamente resistente a phishing. Credenciales asimétricas vinculadas a origen/RP abordan otra clase de riesgo. AAL NIST no se acredita por marcar MFA: exige conjunto de requisitos aplicables. Para acciones sensibles distinguir método, frescura, recuperación y tipo de autenticador.

HOTP calcula HMAC sobre contador de ocho bytes big endian; truncado dinámico toma 31 bits y reduce módulo 10^d. TOTP utiliza contador floor((UnixTime−T0)/X), típicamente X=30 segundos, T0=0. Verificador y autenticador deben tener relojes coherentes. RFC 6238 admite SHA-1, SHA-256 y SHA-512 según perfil; el laboratorio HMAC-SHA1 corresponde al perfil compatible, no recomienda SHA-1 para nuevas firmas. Código de seis dígitos tiene un millón de posibilidades (~19,93 bits si uniforme). Aceptar tres pasos implica probabilidad orientativa de hasta 3/1.000.000 por intento aleatorio antes de otros controles; requiere cuota, uso único y factor/vínculo correcto.

### Estados del factor

Alta pendiente → semilla vinculada → primer código verificado → habilitado → uso bajo ventana/cuota → reemplazo o baja. La semilla es secreto; no se registran QR/URI. Cambio de teléfono no autoriza automáticamente factor nuevo. Guarda último paso aceptado o equivalente para prevenir reuso, atómicamente entre réplicas. Si aceptas paso futuro por desfase, puedes invalidar el anterior; documentar política.

Totp.py usa semilla efímera, HMAC real, ventana ±1 y último paso; nunca imprime códigos. El vector público RFC 6238 para SHA1 en tiempo 59 tiene ocho dígitos 94287082; el test reduce a seis 287082. La comprobación no certifica reloj distribuido, factor primario, alta ni recuperación. Implementación productiva debe usar IdP/biblioteca mantenida, reloj y consumo atómico.

**Pregunta:** TOTP correcto no autoriza firma. Verifica un factor, y la acción comprueba identidad, frescura, alcance, relación y consentimiento documentado.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L06-totp.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R385, R390, R391 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
