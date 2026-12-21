# 20.07 — Recuperación de cuenta, altas, códigos y break-glass

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L07-recuperacion.md) · [Código](codigo/recuperacion.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Recuperación como autenticación alternativa

La fortaleza efectiva de identidad no supera la de sus rutas alternativas. Exigir factor resistente a phishing pero permitir reemplazarlo con correo no verificado deja una ruta débil. Distingue recuperación de contraseña, desbloqueo, reemplazo de segundo factor, y acceso de emergencia empresarial. Define quién verifica identidad, canal, aprobador, privilegio temporal y qué credenciales se invalidan. Nunca enviar contraseña anterior ni confiar en preguntas personales como único control; no revelar existencia de cuentas. Notifica cambios a canales previamente registrados cuando corresponda, sin exponer credenciales.

Un código aleatorio de 256 bits se puede almacenar como digest suponiendo CSPRNG y alta entropía; contraseña humana o código corto no comparten esa propiedad. El link de recuperación tiene riesgos de historial, correo reenviado, referrer, logs y prefetch. Vincúlalo a sujeto, operación, emisión, expiración y versión; consume una vez de manera atómica. No aceptar retorno arbitrario ni confiar en token sin estado. Un GET informativo no debe cambiar cuenta sólo por apertura; define confirmación y mutación seguras.

### Máquina de estados

Inicio → verificación de canal/riesgo → emisión acotada → comprobación vigente y no consumido → transacción que consume y reemplaza → revocación previa y notificación. Si el dictamen no pasa, no mutar. Dos peticiones concurrentes compiten por consumo; la primera válida gana. Token cancelado no reactiva cuenta de baja. Administrador A no recupera B. Correo de invitación acredita canal en condiciones, no prueba membresía corporativa.

El ejemplo recuperacion.py guarda hashes en conjunto y comprueba primer consumo, reuso y desconocido. No incluye expiración, identidad asociada ni atomicidad distribuida: enseña una propiedad, no es flujo desplegable. No imprime raw. En un IdP usa mecanismos mantenidos y registra política de alta/baja.

Break-glass exige acceso limitado, doble control para privilegios, motivo, trazabilidad, alerta, revisión posterior y caducidad. No usar cuenta compartida permanente o contraseña universal. Practicar con cuenta de fixture, sin degradar autenticación real.

**Pregunta:** si una URL de recuperación se abre automáticamente por filtro de correo, ¿puede rotar la contraseña? No; abrir no debe ser el acto de cambio. El usuario confirma y la mutación consume de forma segura.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L07-recuperacion.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R385, R390, R392 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
