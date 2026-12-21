# 09. Resolución de rutas, symlinks, fd y TOCTOU

[Índice](README.md) · [Anterior](08-umask.md) · [Siguiente](10-atomicidad.md)

### Del nombre al inode

Linux resuelve paths desde / o directorio actual/dirfd, cada componente tiene permisos y puede ser enlace. Una comprobación path.exists y posterior apertura no garantiza que nombre siga refiriendo mismo objeto; entre verificación y uso alguien con autoridad de escritura sobre directorio puede modificar entrada. Esto es TOCTOU. La prevención comienza controlando ownership/permisos de directorios y evitando rutas construidas desde input no confiable (módulo 19). Usar descriptor de directorio confiable y apertura relativa, API de kernel apropiada, flags y verificación del objeto abierto; no confiar en normalización string como autorización.

O_NOFOLLOW impide seguir symlink del componente final cuando abierto de forma aplicable; no restringe por sí solo componentes anteriores. O_DIRECTORY exige directorio, O_NONBLOCK evita ciertas operaciones bloqueantes en tipos especiales pero no es aprobación del tipo, fstat verifica tipo del fd ya abierto. En Linux openat2 puede ofrecer restricciones RESOLVE específicas si kernel/librería soportan; requieren diseño de mounts, symlinks y autorización. No implementar sandbox propio sólo con una comparación de prefijo. El descriptor debe permanecer en contexto seguro y cerrarse.

### Ejercicio real

Rutas_seguras.py crea directorio privado, archivo regular dato.txt, symlink alias.txt a dato.txt (ambos propios), subdirectorio. Permite sólo tres nombres exactos; abre base como dirfd y archivo con O_NOFOLLOW, verifica regular y acota 64 bytes. Resultado "fixture" para dato, None para alias/directorio y nombre fuera de lista. No se sigue un enlace externo ni se toca archivo real. No usa openat2 ni prueba bind mounts o concurrente manipulación; base proviene de TemporaryDirectory propia confiable. La función es fixture, no servicio de lectura general. En producción preferir claves internas, storage privado y API de almacenamiento que garantice scope.

**Pregunta:** ¿O_NOFOLLOW basta para una ruta arbitraria con varios componentes? No, se aplica al componente final en open tradicional; debe controlar directorios anteriores o usar mecanismo de resolución restringido apropiado y autorización.

## Práctica y comprobación

Realiza el [laboratorio 08](laboratorios/08-rutas_seguras.md) con [código original](codigo/rutas_seguras.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R450, R447, R451 en [referencias](../../docs/referencias.md).
