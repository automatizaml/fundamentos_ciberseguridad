# 04. OCI: especificaciones de imagen, distribución y runtime

[Índice](README.md) · [Anterior](03-virtualizacion.md) · [Siguiente](05-digests.md)

**Objetivo observable:** explicar el mecanismo y sus límites; sigue descriptor → read → verify; inspecciona las tres clases de blob, bytes y diff_id.

OCI separa tres contratos. Image Specification describe formato de imágenes, capas, configuración, índice y layout. Distribution Specification describe intercambio de artefactos con un registro mediante API y contenido direccionado por digest. Runtime Specification describe configuración y ciclo de vida de un bundle al ejecutar, incluyendo root filesystem, process y restricciones de plataforma. Una imagen almacenada no es un contenedor activo ni un config.json de runtime.

~~~text
OCI Image Layout
  oci-layout                  versión del layout
  index.json                  índice de descriptores
  blobs/sha256/<digest>       manifest JSON
  blobs/sha256/<digest>       config JSON
  blobs/sha256/<digest>       capa tar+gzip
~~~

Un descriptor indica media type, digest y tamaño de un objeto. El manifiesto vincula config y capas ordenadas; el config image contiene por ejemplo arquitectura, OS, usuario por defecto, entorno, comando y rootfs.diff_ids. El índice reúne uno o más descriptores de manifiesto y puede describir plataformas. La especificación del layout tiene un archivo oci-layout cuya versión no equivale a la versión de Docker. Verifica bytes exactos antes de interpretarlos: al reserializar JSON con otra indentación su SHA-256 puede cambiar aunque los datos semánticos sean iguales.

El laboratorio construye un objeto minimalista de datos (intencionadamente no ejecutable), gzip determinista, manifest y config mediante código Python, luego escribe en directorio temporal con nombres derivados de digests de blobs propios. Valida tamaños, media types, SHA-256 y diff_id. No usa un motor OCI ni valida la totalidad del estándar. Una imagen de datos bien formada no significa que su command exista o que sea segura. Esta distinción permite aprender interoperabilidad sin descargar o ejecutar imágenes.

## Consolidación práctica

Realiza el [laboratorio 03](laboratorios/03-oci.md) con [código original](codigo/oci.py). Corrompe tamaño/digest en el objeto en memoria; la prueba test_corrupt rechaza y test_wrong_platform detecta metadata distinta. Repite build y compara bytes. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R519, R523, R524, R525, en [referencias](../../docs/referencias.md).
