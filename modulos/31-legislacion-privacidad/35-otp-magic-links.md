# 35 · OTP, enlaces mágicos y experiencia de firma móvil

Un OTP enviado al mismo email que recibió el enlace inicial prueba, bajo supuestos, acceso a ese canal y una acción adicional. No constituye automáticamente un segundo factor independiente; si el email está comprometido ambos mecanismos pueden fallar. La introducción de código agrega señal de interacción, no identidad civil garantizada. RUT por sí solo tampoco es secreto.

**Diseño conceptual para el problema móvil:** el estado del flujo permanece en servidor; usar referencia opaca de propósito único y duración definida, permitir retomar tras consultar email, vincular prueba de acceso con solicitud/documento y usuario previsto, separar verificación de email y acto explícito de firmar. No depender solo de pestaña abierta ni guardar secretos en URL/logs. Asegurar reanudación segura con sesión renovada; validar expiración, consumo único y cambio de versión. No exigir mismo dispositivo por defecto si ello impide acceso legítimo: decidir según riesgo y evidencia; señales de dispositivo son falibles y datos adicionales.

Un magic link puede abrir en otro navegador o ser visitado por filtro de correo; no firmar por GET ni mera visita. Mostrar documento y solicitar acto afirmativo protegido contra CSRF, aplicar rate limits y demás controles de módulos anteriores. La alternativa de OTP y enlace debe evaluarse jurídicamente para tipo de documento, y laboral según DT.

**Dato importante:** ORD 521 de 05-11-2026 DT reconoce en el flujo descrito la introducción en portal de OTP enviado a correo como mecanismo dentro de definición de firma electrónica; no certifica cumplimiento del sistema completo. No extrapolarlo a cualquier magic link. Fuente [R941](referencia/fuentes.md#r941).

[L29](laboratorios/L29-desafio.md) modela solo validación de referencias sintéticas; no genera ni envía OTP, no implementa autenticación real. Revisar [módulo 20](../20-apis-identidad-ia/README.md).
