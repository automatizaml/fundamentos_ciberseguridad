# 22. sshd_config efectivo, Include, Match y autenticación

[Índice](README.md) · [Anterior](21-ssh-config.md) · [Siguiente](23-ssh-lockout.md)

### Declarado no significa efectivo

sshd lee configuración base, Include y Match; muchas opciones toman primer valor obtenido en contexto, pero semántica y directivas condicionales difieren. En Debian/Ubuntu pueden existir snippets o cloud-init que afectan política y servicio/socket. Leer archivo principal no basta. sshd -t valida sintaxis y aspectos de claves/config según entorno; sshd -T imprime valores efectivos, -C permite contexto de conexión para Match. Validación debe utilizar versión y contexto correctos, host keys y permisos. En este entorno existe sshd pero falta /run/sshd; no se creó directorio ni ejecutó servidor o -T. Modelar una política no es resultado de sshd.

| Directiva ilustrativa | Objetivo | Precaución |
|---|---|---|
| PermitRootLogin no | No login directo root | Verificar cuenta administrativa y sudo antes |
| PubkeyAuthentication yes | Auth por llave | Probar llave/host key antes de cambio |
| PasswordAuthentication no | No método password | Revisar PAM/keyboard interactive/fallback |
| PermitEmptyPasswords no | No cuentas sin password para método aplicable | No implica política de cuentas completa |
| AllowAgentForwarding no | Restringir agente remoto | Validar necesidades legítimas |
| AllowUsers/AllowGroups | Acotar cuentas autorizadas | Match/contexto, riesgo lockout |
| AuthenticationMethods | Combinación explícita de métodos | MFA compatible, no bloquear por copiar |

Este cuadro no es un snippet universal. Si la organización exige MFA por keyboard-interactive/PAM, deshabilitarlo ciegamente rompería auth; diseña flujo y recuperación. Si sólo permite publickey con política de llave aprobada, verificar también métodos alternativos. AllowTcpForwarding, GatewayPorts, PermitTunnel, X11Forwarding y subsystem SFTP según propósito. No modificar ListenAddress/Port sin revisar socket activation, IPv4/IPv6, proveedor, VPN y consola. Ubuntu puede usar ssh.socket según versión/instalación; cambiar sshd config puede no cambiar socket sin procedimiento correspondiente. Consultar documentación y estado efectivo.

### Modelo y verificación

ssh_politica.py compara fixture de cinco opciones: root no coincide, password yes revisar, publickey sí coincide, AllowAgentForwarding ausente pendiente. No parser ni auditoría real. En staging propio, valida configuración con sshd -t (según privilegios y dependencias del servicio), examina -T con -C de identidad/dirección ficticia según manual, compara contexto permitido/restringido, mantiene sesión administrativa anterior, prueba segunda sesión y elevación, luego recarga/reinicia según servicio/managers y procedimiento, sin tocar host hasta tener consola/rollback. No ejecutar cambios desde este repositorio.

**Pregunta:** si en archivo final escribiste PasswordAuthentication no, ¿puedes garantizar valor activo? No; include/Match, servicio efectivo y reload/restart determinan resultado y prueba de login confirma comportamiento.

## Práctica y comprobación

Realiza el [laboratorio 20](laboratorios/20-ssh_politica.md) con [código original](codigo/ssh_politica.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R472, R475, R477 en [referencias](../../docs/referencias.md).
