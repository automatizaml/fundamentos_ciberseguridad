# 10. Escritura segura, rename, fsync y bloqueo

[Índice](README.md) · [Anterior](09-rutas.md) · [Siguiente](11-bash-seguro.md)

### Diferenciar atomicidad y durabilidad

Una config no debería quedar a medias si disco falla o proceso cae. Escribir en temporario privado del mismo FS, validar contenido, flush y fsync de archivo, reemplazar con rename/replace, fsync de directorio cuando se requiere persistencia de entrada. Rename dentro de mismo montaje puede ser atómico respecto a observación de nombre; no garantiza que bytes estén durables tras pérdida de energía sin fsync y depende de filesystem/dispositivo. Entre filesystems puede fallar EXDEV; no suplir con copia que rompe atomicidad sin plan. Permisos/owner/ACL del temporal pueden diferir del destino, hay que preservarlos según contrato, no asumir os.replace hereda metadata de archivo anterior.

El programa reemplazo.py escribe nuevo estado a temporal de d, sincroniza, si aborto retorna false y elimina temporal, estado anterior intacto. Si aprobado, os.replace y fsync directorio, contenido nuevo/hash y temporales cero. No simula power loss; verifica llamadas reales y estado observable. No apunta a /etc ni config del servidor. Para cambios SSH/systemd el flujo incluye validar sintaxis, backup seguro, vista de configuración efectiva, recarga autorizada, segunda sesión válida y rollback, no sólo rename. Las herramientas propias de cada subsistema pueden imponer locks y gestión de archivos.

### Locks

flock es bloqueo asesor: cooperantes deben usarlo; no evita que otro proceso ignore el convenio, no es acceso obligatorio ni funciona igual en todos FS distribuidos. Bloquear archivo fijo y mantener fd abierto mientras operación; no eliminar/sustituir lock file de modo que otros adquieran inode distinto. Bloqueo.py abre dos descriptores independientes del mismo archivo temporal, LOCK_EX en primero, LOCK_NB segundo retorna BlockingIOError; al liberar, segundo gana. Kernel real, mismo proceso con descriptores diferentes; no prueba hosts, NFS ni proceso concurrente distribuido. En job mantenimiento, lock evita tareas superpuestas; transacción/ledger para efectos idempotentes del módulo 20.

**Pregunta:** si copia de archivo se guardó y validó hash, ¿hay restore comprobado? No, además requiere restaurar y probar servicio/estado con metadata, consistencia y dependencias.

## Práctica y comprobación

Realiza el [laboratorio 09](laboratorios/09-reemplazo.md) con [código original](codigo/reemplazo.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R452, R453, R454 en [referencias](../../docs/referencias.md).
