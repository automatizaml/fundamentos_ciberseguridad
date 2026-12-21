# 08. Umask, creación de archivos y directorios privados

[Índice](README.md) · [Anterior](07-acl.md) · [Siguiente](09-rutas.md)

### Qué hace y qué no hace umask

Cuando proceso solicita modo en open/mkdir, umask en contexto POSIX normal elimina bits: modo_final = solicitado & ~umask, salvo reglas de default ACL y otros factores. Regular abierto con 0666 y umask 0022 da 0644; directorio con 0777 y umask 0022 da 0755. 0077 restringe a dueño: 0600 y 0700 respectivamente. No agrega x a archivos si no fue solicitado. Umask no modifica permisos de archivos existentes, no corrige ACL/ownership o paths públicos, ni controla contenido replicado a otros sistemas. Es propiedad heredable de proceso; una shell nueva aplica su configuración, systemd UMask configura unidad. No cambiar máscara de proceso multihilo sin evaluar carreras.

Ejemplo: API crea archivo temporal con secreto; solicita 0666 bajo umask 0022, permiso 0644 es legible por más usuarios en ruta accesible. Mejor elegir API que crea 0600 desde inicio, directorio privado, umask restrictiva y minimización. Chmod posterior puede dejar ventana inicial, especialmente en directorio compartido. mkstemp crea archivo exclusivo con permisos restringidos y nombre impredecible; no inventar nombres temporales basados en PID de forma insegura.

### Evidencia

Umask_aula.py lanza hijo que establece 0077 y crea archivo 0666 con O_CREAT|O_EXCL así como directorio 0777, observa 0600/0700. La máscara de nuestro shell y proceso padre no cambia. Se limpia directorio privado al finalizar. Bash_aula.sh también usa umask 077 y operaciones con comillas, trap. Diferencias en default ACL pueden modificar comportamiento; no crear datos sensibles en ubicación ajena. En sistema real planificar cambio de UMask por servicio, pruebas de outputs que deben ser leídos por otro proceso, revisión de grupos ACL y reinicio controlado si la unidad requiere.

**Pregunta:** una aplicación guarda archivos viejos 0644; cambiar UMask a 0077 los arregla? No. Revisión de permisos existentes separada, migración mínima con backup y prueba.

## Práctica y comprobación

Realiza el [laboratorio 07](laboratorios/07-umask_aula.md) con [código original](codigo/umask_aula.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R449, R446, R448 en [referencias](../../docs/referencias.md).
