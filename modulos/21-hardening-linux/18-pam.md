# 18. PAM, NSS, política de autenticación y bloqueo de acceso

[Índice](README.md) · [Anterior](17-sysctl.md) · [Siguiente](19-ssh-arquitectura.md)

### Pluggable Authentication Modules como cadena

PAM permite que aplicaciones soliciten funciones de autenticación, account management, password y session según servicio. La pila y control flags deciden resultado y efectos, no sólo módulo de contraseña. NSS resuelve cuentas/grupos; PAM verifica y gestiona sesión/cuenta. En distribución, configuraciones comunes pueden ser incluidas por SSH, sudo, login u otros servicios; editar una regla compartida impacta muchas rutas. No editar PAM remotamente sin consola de rescate, copia y pruebas. Un error sintáctico o política demasiado estricta puede impedir login incluso a administradores legítimos.

Control required: fallo se registra pero pila puede seguir; al final falla si condición required fallida. requisite: fallo retorna según semántica inmediatamente. sufficient: éxito puede retornar si no existe required previo fallido, fallo normalmente no fuerza fallo por sí solo; optional y sintaxis avanzada requieren especificación. El modelo pam_modelo.py sólo implementa un subconjunto conceptual booleano de required/requisite/sufficient, no el algoritmo completo de PAM con return codes, substack, include o módulos reales. Resultado válido con dos required true; required false seguido de sufficient true falla; requisite false falla. No instala módulos.

Contraseña Linux y MFA: políticas de longitud, almacenamiento, calidad, tasa y factor dependen del uso de cuenta; no trasladar directamente parámetros de API del módulo 20 a PAM sin documentación de distro. SSH puede usar public key, PAM account/session y keyboard interactive; PasswordAuthentication no no significa que cualquier método basado en credencial de conocimiento queda deshabilitado, revisar KeyboardInteractiveAuthentication, UsePAM, AuthenticationMethods y configuración efectiva. Bloquear contraseña local no revoca llaves ni sesión existente. No cambiar root/sudo/PAM sin segunda ruta administrativa.

### Diagnóstico seguro

Si login legítimo falla, identificar etapa: conexión red, handshake, host key, método de auth, authorized_keys/permisos, cuenta, PAM account, shell/session, sudo y servicio. No probar contraseñas masivas, buscar en logs de propia sesión y configuración efectiva con redacción, consola disponible. En VM staging verifica inicio legítimo y rechazo del caso declarado, recuperación y expiración. Diferencia errores de autenticación y permisos posteriores, no desactivar PAM o MFA a ciegas. Si una integración necesita factor, plan de recuperación y cuenta de emergencia auditada.

**Pregunta:** ¿un required previo fallido es compensado por sufficient exitoso? En el modelo y semántica usual no; verifica configuración exacta y documentación.

## Práctica y comprobación

Realiza el [laboratorio 17](laboratorios/17-pam_modelo.md) con [código original](codigo/pam_modelo.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R470, R445, R471 en [referencias](../../docs/referencias.md).
