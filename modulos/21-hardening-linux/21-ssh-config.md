# 21. Configuración SSH cliente, precedencia y verificación nativa

[Índice](README.md) · [Anterior](20-ssh-llaves.md) · [Siguiente](22-sshd-politica.md)

### Configuración vista desde el cliente

El cliente puede tener opciones por Host y Match, configuración de usuario y global, Include y flags de CLI. OpenSSH suele usar el primer valor obtenido para muchos parámetros, por eso bloques específicos antes de defaults generales; algunas directivas acumulan valores y la semántica depende de parámetro. No asumir que el último archivo gana. ssh -G muestra configuración efectiva evaluada para host; no establece conexión. Configuración con Match exec o Include externos puede ejecutar evaluación/leer otros archivos, por ello el aula usa -F archivo temporal propio con Host fijo, sin Match exec, canonicalización off y nombre reservado .invalid; no resolver ni conectar. No use -G sobre configuración no confiable sin revisión.

Nuestro fixture Host aula define HostName host-aula.invalid, User fixture, Port 22, BatchMode yes, IdentitiesOnly yes, StrictHostKeyChecking yes, ForwardAgent no, CanonicalizeHostname no; Host * contiene ForwardAgent yes. Salida efectiva forwardagent no (primer valor específico), strict aparece true en OpenSSH 10.0p2; algunas versiones yes. BatchMode evita prompts interactivos en automatización, pero sólo cuando host/credencial ya verificadas. IdentitiesOnly limita selección de identidades configuradas, no prueba autorización del servidor. Port 22 ilustrativo; cambiar puerto reduce cierto ruido pero no es autenticación/ACL.

### Cliente de administrador

En Mac/Windows/Linux, OpenSSH cliente puede usar configuración protegida y known_hosts. Usar host key confiable exacta, confirmar renovación con proveedor, llaves protegidas, no desactivar comprobaciones StrictHostKeyChecking. No copiar private key a repositorios ni automatizar aceptación indiscriminada. Limitar forwarding y proxyjump a bastiones aprobados; un salto no concede automáticamente seguridad. Para diagnóstico de sesión real propia, verbose puede contener metadata: usar con cuidado y nunca compartir logs con secretos/rutas sensibles. En el curso sólo evaluación offline.

ssh_cliente.py ejecuta ssh -G -F ruta temporal, proyecta siete campos; se ejecutaron pruebas de host, user, port, batchmode, identitiesonly, host key y forwarding. No se observa tráfico SSH; el algoritmo de host selection se verifica en cliente local, no comportamiento de server. El código no imprime nombre real ni lee config personal.

**Pregunta:** Host aula ForwardAgent no seguido de Host * yes, ¿por qué gana no? Para esa directiva el primer valor aplicado es específico. Confirmar siempre con -G en config de confianza.

## Práctica y comprobación

Realiza el [laboratorio 19](laboratorios/19-ssh_cliente.md) con [código original](codigo/ssh_cliente.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R473, R475, R476 en [referencias](../../docs/referencias.md).
