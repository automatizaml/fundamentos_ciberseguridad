# 04. UID, GID, cuentas de servicio y ciclo de vida

[Índice](README.md) · [Anterior](03-inventario.md) · [Siguiente](05-modos.md)

### Identidad OS vs identidad de negocio

El usuario PostgreSQL, usuario de API y cuenta Linux son capas diferentes. Un usuario de aplicación no necesita login SSH; el servidor ejecuta procesos bajo cuenta de servicio. Las cuentas de servicio son principales OS con autoridad de archivos, procesos y sockets; deben tener dueño y finalidad, sin sesión interactiva salvo necesidad explícita. No compartir cuenta root para todos los administradores; cada humano tiene identidad individual y elevación auditada. Para worker y API, cuentas separadas reducen lectura de secretos. UID/GID son números; nombres resueltos por NSS pueden provenir de archivos, directorio u otras fuentes. Cambiar nombre no cambia ownership numérico; mover datos entre hosts requiere revisar mapping.

passwd, group, shadow, nsswitch y PAM tienen roles distintos: identidades/grupos, verificador de contraseña protegido, resolución y política de autenticación. No leer ni copiar /etc/shadow como práctica, ni exportar /etc/passwd real para repositorio. Un campo shell no interactivo es defensa de un tipo de acceso, no revoca automáticamente tokens, llaves en otros sistemas, cron, jobs o acceso por otra interfaz. Bloquear contraseña tampoco implica invalidar key SSH. La baja se diseña como proceso, con inventario de credenciales y revocación coordinada.

### JML de administrador

Alta con nominación, mínimo rol y segundo canal de verificación de llave. Movimiento ajusta grupos y sudo, verifica sesión y permisos vigentes. Baja: retirar acceso SSH/VPN/IdP, memberships, credenciales, ownership de tareas, tokens de servicio asociados y acceso al proveedor cloud, conservar evidencia. Grupos suplementarios se suelen determinar al crear sesión; modificación de grupo no modifica de inmediato credenciales de procesos anteriores. Reautenticar o terminar sesiones conforme procedimiento autorizado y comprobar. No borrar cuenta de servicio si jobs, ownership o restore dependen de UID; planificar nueva autoridad.

El modelo cuentas.py no lee base de OS: identifica LOGIN_INTERACTIVO, SIN_DUENO y BAJA_INCOMPLETA en cuenta ficticia. No permite afirmar que shell nologin está aplicada. En VM propia, verifica cuenta, grupos y proceso usando consultas autorizadas del mínimo alcance, prueba login no permitido mediante suite controlada y tarea legítima bajo identidad correcta.

**Pregunta:** si un programador deja empresa, borrar su usuario web no revoca su acceso SSH o panel VPS. Inventario de identidades por capa y responsable de baja.

## Práctica y comprobación

Realiza el [laboratorio 03](laboratorios/03-cuentas.md) con [código original](codigo/cuentas.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R440, R444, R445 en [referencias](../../docs/referencias.md).
