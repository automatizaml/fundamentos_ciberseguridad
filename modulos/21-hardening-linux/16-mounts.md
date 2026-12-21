# 16. Montajes, fstab, nodev, nosuid, noexec y almacenamiento

[Índice](README.md) · [Anterior](15-rlimits.md) · [Siguiente](17-sysctl.md)

### Montaje como límite de vista y operaciones

Mount une filesystem o vista a un punto. /etc/fstab describe persistencia declarativa, findmnt muestra estado visible; un mount actual puede diferir, namespaces pueden variar. Opciones ro/rw, nodev (interpretación de device nodes), nosuid (semántica de setid/file caps según kernel), noexec (ejecución directa) reducen determinadas operaciones. Noexec no convierte datos en inocuos ni impide todos intérpretes o funciones, no sustituye aislamiento de parser o política. Un bind mount y remount tienen semánticas dependientes de kernel y herramientas; no modificar montajes del host sin consola y prueba. Un punto montado sobre dir oculta contenido previo, que puede reaparecer si desmonta; cuidado con backups/servicios que escriben a ruta cuando mount cae.

Montajes separados para datos, temporal, backups y logs pueden separar capacidad, cuota y políticas; no garantizan integridad si misma autoridad puede acceder. Asegurar mount de data antes de iniciar servicio (RequiresMountsFor en systemd donde procede) y detectar ruta en FS esperado. Cifrado en reposo protege ciertos casos de disco, no datos en RAM o proceso con llave. Un backup en mismo disco no cubre pérdida de máquina. Revisar cifrado/keys/restore y disponibilidad.

El modelo montajes.py compara opciones declaradas: temporal exige nodev,nosuid,noexec y datos sólo nodev/nosuid según perfil ilustrativo. Faltante REVISAR, no monta ni lee estado real. /tmp noexec puede romper apps legítimas; valida necesidad, tests y alternativa privada antes de cambio. En staging propio inspecciona mount específico con findmnt (filtrar target/source según política), estado activo y restore; revisar unidad de montaje/fstab antes de reboot controlado. No copiar fstab de otro host; UUID/names dependientes. Mantener consola de rescate y backup.

**Pregunta:** si /srv/data no está montado y app inicia igual, puede escribir al FS raíz y llenarlo. El gate debe comprobar mount esperado y comportamiento fail-safe, no sólo ruta existente.

## Práctica y comprobación

Realiza el [laboratorio 15](laboratorios/15-montajes.md) con [código original](codigo/montajes.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R464, R465, R466 en [referencias](../../docs/referencias.md).
