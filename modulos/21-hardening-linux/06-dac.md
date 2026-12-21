# 06. Decisión DAC, permisos de directorio y casos negativos

[Índice](README.md) · [Anterior](05-modos.md) · [Siguiente](07-acl.md)

### Algoritmo conceptual sin ACL ni capacidades

Discretionary Access Control asigna propiedad y bits básicos. Para un acceso solicitado, si UID efectivo corresponde a propietario, se usa tríada user; si no y GID/grupos corresponden, group; si no, other. No se elige la tríada más permisiva; un dueño sin r no utiliza other r como fallback. El bit solicitado debe estar en clase aplicable, y resolución de path requiere búsqueda de directorios anteriores. Esto es una simplificación: kernel usa fsuid/fsgid donde aplica, ACL, root/capabilities, LSM, mount, tipo de syscall y flags cambian decisión. No generaliza root.

Ejemplo mode 0640, owner 10 group 20. UID 10 con groups {20}: write pasa por owner. UID 11 grupo 20: read pasa, write falla. UID 12 grupo 30: no read. Si mode 0046 y owner UID10, owner bits 0 no tiene read aunque otros/grupo puedan. El modelo calcula bit shift por clase y máscara. La suite contrasta 4 modos × 3 contextos × 3 operaciones = 36 subcasos, además de casos aislados. No cambia UID ni crea cuentas.

### Directorio y objeto

La resolución de nombre es recorrido de componentes. Permiso x en cada directorio es búsqueda; no necesariamente listar todos los nombres. r sin x puede listar nombres pero no abrir objetos. Para mutar contenido se requiere w al archivo y contexto; para renombrar/eliminar entrada son permisos de padre. Sticky en directorios compartidos restringe eliminación/rename según propiedad y privilegio. SGID directorio puede seleccionar grupo heredado y default ACL puede definir permisos; umask se combina con reglas del filesystem. Un archivo abierto permite operaciones mediante fd aunque se cambie nombre; revocación de path no equivale a cerrar fd activo.

### Diseño por tarea

En SaaS, /srv/app-config de servicio debe permitir recorrido a dueño/roles de lectura, pero no escritura del worker; /srv/app-data sólo identidad autorizada, output separado. El usuario de backup necesita lectura conforme alcance, no permisos de escritura indiscriminados ni secreto de firma. Define matriz usuario/grupo/ruta/operación, comprueba permisos de padre, ACL/default ACL y mount. Si denies, no aplicar chmod 777; localizar cuál condición impide acceso y corregir mínimo.

**Pregunta:** ¿un usuario del grupo con 0640 puede borrar archivo? Depende del directorio padre y sticky/ACL/otras reglas, no del bit w del archivo por sí solo.

## Práctica y comprobación

Realiza el [laboratorio 05](laboratorios/05-dac.md) con [código original](codigo/dac.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R440, R446, R447 en [referencias](../../docs/referencias.md).
