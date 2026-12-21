# 05. Permisos POSIX octales, tipo, propietario y grupo

[Índice](README.md) · [Anterior](04-usuarios.md) · [Siguiente](06-dac.md)

### Interpretar los bits

Modo inode incluye tipo y permisos. Los nueve bits básicos r/w/x se agrupan en user, group, other. Cada tríada tiene r=4, w=2, x=1. 0640 significa dueño 6 (leer/escribir), grupo 4 (leer), otros 0. 0750 dueño rwx, grupo r-x y others sin permisos. El cero inicial en notación octal no es parte del permiso semántico. stat.S_IMODE elimina bits de tipo. ls -l representa tipo y bits, no toda ACL/LSM. Que un archivo sea propiedad de root no significa seguro si un directorio padre permite reemplazarlo.

| Octal | r/w/x | Uso ilustrativo |
|---|---|---|
| 0600 | rw------- | secreto de cuenta propia, con ruta protegida |
| 0640 | rw-r----- | config legible por grupo autorizado |
| 0700 | rwx------ | directorio privado |
| 0750 | rwxr-x--- | directorio compartido con grupo restringido |
| 0644 | rw-r--r-- | contenido no secreto, escritura dueño |
| 0777 | rwxrwxrwx | demasiado amplio para secreto/config; no usar como solución de error |

Archivo: r lee bytes, w modifica bytes, x permite ejecución según formato y otros controles. Directorio: r permite listar nombres, x buscar/travesía, w crear/eliminar/renombrar entradas sujeto a x y otras reglas; no coincide con permisos de archivos hijos. Un directorio sin x puede impedir acceso incluso si archivo 0644. Para borrar un archivo, permisos de directorio y sticky y no necesariamente w del archivo importan. Evita chmod -R indiscriminado: mezcla archivos, dirs y bits especiales, rompe aplicación o expone datos. Cambiar ownership puede alterar bits SUID/SGID y obligaciones. Trabaja sobre rutas específicas y evidencia antes/después.

### Práctica

Modos.py crea archivo de cinco bytes en TemporaryDirectory propio, aplica 0640 y después 0600, consulta stat real y verifica UID efectivo dueño. Ningún archivo externo. No ejecuta prueba de acceso de otro usuario. En un VPS real, seleccionar modo según identidad (API, worker y backup), ruta y ACL; no asignar root o 777 para resolver error. Comprueba con acceso legítimo real de servicio y denegado de otro principal en staging. Una prueba chmod válida local sólo demuestra metadatos de fixture.

**Pregunta:** un archivo 0600 en un dir escribible por otro usuario puede ser reemplazado vía nombre. Controlar directorio y abrir de manera segura además del modo.

## Práctica y comprobación

Realiza el [laboratorio 04](laboratorios/04-modos.md) con [código original](codigo/modos.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R446, R447, R448 en [referencias](../../docs/referencias.md).
