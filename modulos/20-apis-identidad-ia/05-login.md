# 20.05 — Login, cuotas y resistencia a enumeración

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L05-cuotas.md) · [Código](codigo/cuotas.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Secuencia defensiva

Login consume recursos y crea autoridad. Recibe identificador acotado; determina política y presupuesto; verifica autenticador primario; aplica factores adicionales; crea sesión nueva sólo si pasan todas las etapas. Controles baratos primero, KDF costosa bajo concurrencia. No hay bypass por red de oficina o header de cliente. Trata cuentas inexistentes e incorrectas con respuesta genérica, pero mide distribución temporal en pruebas sintéticas: mismo texto no prueba ausencia de enumeración.

Cuota sólo por IP afecta muchas personas tras NAT; IP cambia y una cuenta puede recibir intentos de distintas fuentes. Combina límites por cuenta, red, dispositivo y servicio, backoff, señales de riesgo, concurrencia y recuperación. No confiar en X-Forwarded-For arbitrario: proxy de confianza debe reemplazar/validar. Un bloqueo indefinido inducible por terceros causa indisponibilidad del usuario. Define cómo se comporta el servicio si cae Redis o su almacén de cuotas.

### Matemática y límites

Fixed window agrupa por intervalo temporal. Tres intentos por minuto no significa tres en cualquier ventana móvil; en borde pueden acumularse dos ventanas. Sliding window y token bucket ofrecen otra semántica. Bucket capacidad B y tasa r, desde lleno, admite hasta B+r*t unidades durante t bajo supuestos ideales. Un límite de solicitudes no limita trabajos de KDF simultáneos: separa concurrencia y memoria. TTL del contador evita crecimiento ilimitado; atomicidad de incremento/expiración se prueba en Redis real, no con pipeline por defecto.

Cuotas.py modela tres intentos por sujeto y ventana de 60. Tres true, cuarto false, B separado y siguiente ventana nueva. No hay Redis, limpieza, carreras, IP ni autenticación; es contrato de cuota. Prueba mismo actor y ventana frontera. La política real limita ruta de login, recuperación, MFA y emisión de sesión, y evita liberar autoridad por fallo de dependencias.

### Operación

Evento mínimo éxito/fallo, actor interno o referencia pseudonimizada, correlación, política, motivo tipado y origen bajo reglas de privacidad. Nunca contraseña, código, cookie o token. Señales de administradores requieren revisión prioritaria; un fallo no es incidente por sí solo. Recuperar cuenta y cambiar factor requieren controles propios. El soporte no debe omitir verificación por presión social; necesita procedimiento y doble control para privilegios altos.

**Pregunta:** ¿cuota por cuenta puede causar indisponibilidad? Sí: establece backoff temporal, protección de ruta, recuperación comprobada y política de fallo en lugar de bloqueo ilimitado.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L05-cuotas.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R385, R388, R389 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
