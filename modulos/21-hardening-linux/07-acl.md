# 07. ACL POSIX, máscara efectiva, herencia y grupos

[Índice](README.md) · [Anterior](06-dac.md) · [Siguiente](08-umask.md)

### Por qué modo básico puede ser insuficiente

ACL de acceso agrega entradas para usuario nombrado y grupo nombrado, además de dueño, grupo propietario, mask y other. La máscara limita permisos efectivos de las clases nombradas y grupo (no dueño ni other). Si una entrada user:analista:rw- existe pero mask:r--, acceso efectivo r--. Un cambio chmod puede ajustar máscara/entradas de ACL, por eso leer reporte efectivo (p. ej. getfacl) y no asumir que conceder rw aislado funciona. Default ACL en directorio influye en ACL que heredan objetos nuevos; no garantiza permisos de objetos ya existentes. No existe ACL por función de negocio: sólo objetos filesystem, complementa aplicación.

Orden simplificado: si dueño se usan sus bits; si usuario nombrado coincide, su entrada & mask; si hay grupos coincidentes, unión de entradas pertinentes & mask; si ninguna clase coincidente, other. En caso de usuario nombrado con 0, no fallback a grupo u other. Modelo acl.py usa union de group_bits, no interpreta ACL de kernel ni default. El campo group_bits lista sólo coincidencias; vacío representa ninguna coincidencia. Si coincidencia grupo permisos 0 se representa lista [0] (truthy). Prueba dueño write, nombrado read, write denegado por mask, unión de grupos restringida, ajeno sin read.

### Ejemplo para datos

Dueño API rw, grupo de auditoría r y nombrado worker rw sólo en output. El secreto JWT no se comparte a worker. Si default ACL de carpeta es más amplia que política prevista, archivos nuevos pueden heredar acceso excesivo. Prueba archivos creados por servicios reales y vista efectiva, incluyendo directorios y backup. Un montaje o FS sin soporte ACL, o contenedor con mapeo UID, cambia interpretación. Evita copiar setfacl recursivo sin plan; en staging autorizado guardar ACL previa de zona de prueba y restauración ensayada, no usar comandos de producción. Módulo no tiene getfacl/setfacl disponible; no se ejecutó ACL real.

**Pregunta:** ¿la máscara ACL reduce owner? No; restringe clases de grupo y usuarios nombrados conforme al algoritmo. Por eso compara efectivo del actor concreto, no sólo string de ACL.

## Práctica y comprobación

Realiza el [laboratorio 06](laboratorios/06-acl.md) con [código original](codigo/acl.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R448, R446, R447 en [referencias](../../docs/referencias.md).
