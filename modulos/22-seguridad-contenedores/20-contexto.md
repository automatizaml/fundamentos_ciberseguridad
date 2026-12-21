# 20. Contexto de build, .dockerignore y superficie de transferencia

[Índice](README.md) · [Anterior](19-volumen-uid.md) · [Siguiente](21-dockerfile.md)

**Objetivo observable:** explicar el mecanismo y sus límites; calcula manifiesto por dos nombres exactos, revisa tamaño y archivo regular no symlink.

El contexto es el conjunto de recursos que el builder puede usar en instrucciones como COPY/ADD. Puede ser un directorio, tar o fuente remota según CLI. Un build que usa como contexto todo el home podría transferir material mucho más allá de la app; .dockerignore reduce lo enviado conforme a reglas de coincidencia y precedencia. No trates .dockerignore como vault: confía en una estructura de directorios minimalista, revisa exactamente archivo/contexto y usa credenciales por canales de secreto, no contexto. Los contextos remotos y builders remotos agregan confianza en red y permisos del operador.

Ejemplo seguro de sonda: directorio de fixture con Dockerfile, probe estático y fuentes; .dockerignore excluye todo y reintroduce sólo Dockerfile y probe. Para Python, crea contexto acotado a app, lock y archivos de build necesarios; excluye caches y fixtures no requeridos. No uses COPY . . sin comprender alcance. Si excluyes un lock necesario y el build instala dependencias distintas, la reproducibilidad se rompe. El laboratorio contexto.py usa una allowlist cerrada de dos nombres y hashes, rechaza symlink, tamaño excesivo y ausencia. No es un parser de dockerignore ni protección contra rutas concurrentes; sólo trabaja en directorio privado de fixture.

Audita el contexto como input material del build. Registra hash, origen commit, Dockerfile y lock. Compara artefactos que cambian por un archivo de configuración; evita que el build dependa de estado local sin commit. En CI, no mezcles checkout de PR no confiable con credenciales privilegiadas; build context es código y cualquier script de build puede ejecutar operaciones en runner conforme a sus permisos. No ejecutes Dockerfile ajeno no revisado.

## Consolidación práctica

Realiza el [laboratorio 15](laboratorios/15-contexto.md) con [código original](codigo/contexto.py). Muestra rechazo de un symlink dentro del fixture y exclusión de archivo público de prueba; no usar contextos reales. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R553, R554, R555, en [referencias](../../docs/referencias.md).
