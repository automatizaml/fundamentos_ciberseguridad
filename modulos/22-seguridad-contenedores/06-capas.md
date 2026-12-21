# 06. Capas tar, whiteouts y copy-on-write de OverlayFS

[Índice](README.md) · [Anterior](05-digests.md) · [Siguiente](07-multiarch.md)

**Objetivo observable:** explicar el mecanismo y sus límites; traza el diccionario de estado, adiciones y whiteout; observa por separado bytes de la capa anterior y vista combinada.

Una imagen tiene una secuencia ordenada de cambios de filesystem; el rootfs final se reconstruye aplicándolos. En los formatos de capas OCI existen whiteouts que representan eliminación de nombres de capas anteriores, así como mecanismos de opacidad de directorios. El laboratorio implementa sólo dos archivos y un whiteout simple de un nombre cerrado. No extrae tar, no crea enlaces, no implementa opacidad ni rutas arbitrarias. Muestra que la vista final puede dejar de contener base.txt mientras la capa anterior todavía contiene los bytes del marcador público de aula.

~~~text
L0: base.txt="marcador"   estado.txt="v1"
L1: .wh.base.txt          estado.txt="v2"
vista:                    estado.txt="v2"
blob L0 permanece en almacenamiento de capas
~~~

Por qué importa: borrar un archivo en una instrucción RUN posterior no asegura que su contenido desaparezca de la imagen distribuida o de cachés de build. No copies credenciales a un contexto ni las incorpores a una capa. Un marcador público de prueba permite verificar el mecanismo sin secretos. No intentes buscar credenciales en imágenes ajenas.

OverlayFS puede combinar lowerdirs de solo lectura con upperdir de escritura y workdir para presentar un merged filesystem. Al modificar un archivo de lower normalmente se hace copy-up según mecanismo y opciones; el contenedor puede tener capa escribible propia. Un volumen externo tiene semántica diferente y no se registra como nueva capa de imagen. A medida que se crean/retiran contenedores, blobs compartidos y capas retenidas pueden tener referencia múltiple; eliminar un tag no garantiza recuperar espacio inmediatamente. Nunca borres directorios del almacenamiento interno del daemon, ni ejecutes prune masivo para arreglar un error de capacidad. Identifica el objeto, su referencia y política de retención.

En instalación Docker reciente el image store puede usar containerd snapshots en lugar del driver overlay2 clásico según edición/configuración. Confirma implementación efectiva antes de diagnosticar; no deduzcas ruta del almacenamiento a partir de tutoriales antiguos.

## Consolidación práctica

Realiza el [laboratorio 04](laboratorios/04-capas.md) con [código original](codigo/capas.py). Cambia el valor de estado de fixture; un whiteout no vacío o miembro de más de 128 bytes se rechaza. No extraigas tar. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R523, R527, R528, en [referencias](../../docs/referencias.md).
