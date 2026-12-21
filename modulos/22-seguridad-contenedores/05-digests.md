# 05. Digests, config, manifest, index, diffID y reproducibilidad

[Índice](README.md) · [Anterior](04-oci.md) · [Siguiente](06-capas.md)

**Objetivo observable:** explicar el mecanismo y sus límites; sigue descriptor → read → verify; inspecciona las tres clases de blob, bytes y diff_id.

El digest SHA-256 de un blob protege su identidad de contenido: 256 bits expresados en 64 caracteres hexadecimales. La capa distribuida comprimida y el tar descomprimido tienen bytes distintos; por ello el descriptor de la capa suele apuntar al SHA del blob comprimido, mientras rootfs.diff_ids representa SHA del contenido no comprimido. Cambiar gzip mtime puede alterar el blob conservando DiffID. Cambiar propietario, permisos, orden o timestamps en el tar altera el tar y sus digests sin cambiar necesariamente los bytes de archivo de aplicación. El manifest cambia si cambia su descriptor de capa, y el índice cambia si cambia su descriptor de manifest.

| Identificador | Qué cubre | Qué no demuestra |
|---|---|---|
| tag | referencia mutable según política registry | inmutabilidad |
| manifest digest | bytes del manifest y transitivamente referencias verificadas | firma/trust |
| config digest | bytes del config | identidad del autor |
| layer digest | bytes comprimidos si formato gzip | resultado completo del rootfs |
| DiffID | bytes descomprimidos de una capa | origen o autenticidad |

Si un release aprobado usa manifest digest D y el tag stable pasa a D2, descargar por tag puede obtener otro artefacto. El gate compara el digest exacto verificado con el de despliegue; no vuelve a reconstruir desde el mismo tag para producción. El digest de un índice multiarch identifica el índice, no solo el manifest seleccionado; la evidencia debe registrar ambos y la plataforma.

En el script oci.py la función serial usa claves ordenadas y separadores fijos para fixtures; no es un formato universal de canonicalización. tar_bytes fija mtime, mode, uid/gid y orden; gzip mtime=0. Dos ejecuciones en el mismo entorno coinciden. Esto demuestra reproducibilidad local del fixture, no reproducibilidad entre versiones de Python/zlib, arquitectura, toolchain o contextos distintos. Para producción identifica herramientas, fuentes, locks, argumentos, entorno y materiales; compara los bytes del artefacto obtenido con proyecto de build independiente donde se requiera.

## Consolidación práctica

Realiza el [laboratorio 03](laboratorios/03-oci.md) con [código original](codigo/oci.py). Corrompe tamaño/digest en el objeto en memoria; la prueba test_corrupt rechaza y test_wrong_platform detecta metadata distinta. Repite build y compara bytes. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R523, R524, R526, en [referencias](../../docs/referencias.md).
