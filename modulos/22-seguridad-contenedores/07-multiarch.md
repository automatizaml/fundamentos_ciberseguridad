# 07. Índice multiplataforma, amd64/arm64, emulación y SBOM

[Índice](README.md) · [Anterior](06-capas.md) · [Siguiente](08-namespaces.md)

**Objetivo observable:** explicar el mecanismo y sus límites; compara metadatos os/architecture/variant y digest seleccionado.

Apple Silicon usa normalmente arquitectura arm64; muchos VPS x86_64 son amd64. La imagen se selecciona según sistema operativo, arquitectura y en algunos casos variante/otras características. Un índice OCI reúne manifests distintos; sus config y capas pueden diferir incluso si el tag es idéntico. Una aplicación Python pura puede ser portable, pero un wheel con extensión C, un ejecutable ELF o dependencia del sistema no tiene necesariamente ABI compatible. El kernel del contenedor Linux corresponde a la plataforma del runtime, no al OS del equipo que ejecuta el CLI.

~~~text
index X
  linux/amd64 -> manifest A -> config/layers A
  linux/arm64 -> manifest B -> config/layers B
~~~

El selector de la práctica exige una sola coincidencia exacta del fixture, incluida variante; rechaza ausencia y ambigüedad. No reproduce las reglas completas del resolver del motor. La firma de índice puede vincular transitivamente los hijos mediante digests; la política debe decidir si exige también attestations y SBOM por manifest/plataforma. Una SBOM de amd64 no demuestra que el hijo arm64 contenga los mismos paquetes. Para un release de Deepquery y sus dependencias nativas, solicita build/test para cada arquitectura soportada y comprueba que se promovió el índice y los children aprobados. La emulación QEMU puede ayudar en builds pero rendimiento y compatibilidad necesitan pruebas; no reemplaza necesariamente ejecución nativa.

Si Docker informa exec format error, primero verifica la arquitectura del manifest seleccionado y del ELF/VM. No asumas que es vulnerabilidad ni cambies el entrypoint a ejecución privilegiada. La sonda C del módulo se compila en la arquitectura del entorno; no se ejecuta en Docker aquí. Evita confiar en tags multiplataforma mutables, y documenta si el release usa manifest digest específico o índice digest más plataforma.

## Consolidación práctica

Realiza el [laboratorio 05](laboratorios/05-plataforma.md) con [código original](codigo/plataforma.py). El test de variante ausente y coincidencias duplicadas exige fallo en selección exacta. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R523, R526, R529, en [referencias](../../docs/referencias.md).
