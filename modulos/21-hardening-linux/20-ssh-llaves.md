# 20. Ciclo de llaves SSH, authorized_keys, CA y sesiones

[Índice](README.md) · [Anterior](19-ssh-arquitectura.md) · [Siguiente](21-ssh-config.md)

### Diseño de credenciales administrativas

Un par de llaves por humano/dispositivo o credencial hardware conforme política. Pública puede distribuirse al servidor con procedimiento autorizado, privada permanece donde se creó y se protege; no subirla al repo, copiarla a servidor, enviar por correo o meter en imagen. authorized_keys relaciona claves de acceso con cuenta y opciones aplicables; no un archivo universal de toda empresa. Propietario y permisos de home, .ssh, y authorized_keys importan bajo StrictModes/config. Referencias habituales 0700 carpeta privada y 0600 archivo de autorización; verifica dueño y ruta, no aplicar chmod -R. Un proceso SSH puede usar backend de llaves/certificados en lugar del archivo usual; revisar AuthorizedKeysFile/Command efectivo y política.

Las llaves administradas requieren inventario de ID/fingerprint pública, dueño, propósito, fecha, expiración/revisión, revocación. La fingerprint no es secreto como privada, pero puede ser metadata de acceso; proteger inventario. Evita llaves compartidas, y claves con autoridad más extensa de la necesaria. Los certificados SSH (distintos de X509) permiten autoridad de CA, principales y vigencia bajo perfil; servidor confía CA pública y evalúa principales/critical options. No implementar CA o emisión con scripts de aula, usar proceso controlado y protección de privada de CA. Key revocation lists y revocación de cuentas deben aplicarse y retest. Expirar certificado no termina automáticamente todas sesiones previas; define política de sesión y bajas (módulo 20).

### Ejemplo de operación

Admin A accede desde red de gestión con llave de dispositivo; respuesta correcta fingerprint host verificada, cuenta individual, sudo restringido. Admin B de baja: quitar pública/CA grant y VPN/proveedor, revisar sesiones activas, automatizaciones y grupos; conservar evidencia y verificar rechazo en staging. Un worker que usa SFTP acotado no necesita shell, agent forwarding o administración; perfil de servicio aislado y directorio mínimo. Options restrict/command/from según versión y diseño pueden acotar, pero no tratar forced command como sandbox completo: validar wrapper/arguments y permisos. Capas SSH, red, DAC, servicio y logs ayudan.

Laboratorio ssh_claves sólo generación y metadatos; no prueba acceso, agente, passphrases, host trust, CA o certificados. Staging de dos identidades ficticias debe comprobar login permitido y otro denegado, revocación y recuperación con consola. No conectar a servidores reales desde este curso.

**Pregunta:** si guardas una sola authorized_key válida para todos administradores, ¿puedes atribuir acción a una persona? No de forma confiable; identidad/llave individual y logs son necesarios.

## Práctica y comprobación

Realiza el [laboratorio 18](laboratorios/18-ssh_claves.md) con [código original](codigo/ssh_claves.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R472, R473, R475 en [referencias](../../docs/referencias.md).
