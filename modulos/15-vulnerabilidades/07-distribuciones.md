# 15.07 — Linux: parches de seguridad, backport y runtime

[Volver al módulo](README.md) · [Laboratorio E](laboratorios/E-debian.md)

**Objetivos.** Interpretar revisiones Debian/Ubuntu, distinguir corrección upstream de distribución y comprobar precedencia sin depender de comparadores genéricos.

Las distribuciones estables pueden incorporar una corrección de seguridad a una versión upstream antigua. Lo que cambia puede ser la revisión de distribución sin que cambie la versión principal visible por un banner. Un proveedor mantiene la rama y adapta el cambio para su ABI/API; esto evita introducir actualizaciones funcionales grandes en una versión estable. Un aviso de upstream que marca versiones anteriores a X no basta para declarar vulnerable un paquete distribucional con parche retroportado. Es necesario el aviso oficial para la release, arquitectura, paquete fuente y binario concretos.

Debian y Ubuntu utilizan un orden del tipo `[epoch:]upstream[-revisión]`. El epoch tiene prioridad numérica, luego se comparan las partes upstream y revisión por reglas de dpkg, alternando partes no numéricas y numéricas. Tilde ordena antes del final de la cadena; revisiones de mantenimiento se evalúan con la gramática del sistema. No se deben comparar solo los primeros tres números.

Ejemplo ficticio: el proveedor de distro anuncia que `1.2-1ubuntu2` incorpora un backport. En el comparador de dpkg, `1.2-1ubuntu1` precede a `1.2-1ubuntu2`. El prefijo upstream es 1.2 en ambos. El cambio de revisión es una señal de versión; solo el aviso autentificado y aplicable permite relacionarla con la corrección. La revisión no demuestra por sí sola que un componente esté reparado. Una fuente de seguridad distribucional establece cuáles son las versiones corregidas y disponibilidad del soporte.

## Instalada no significa cargada

Una actualización de paquete puede reemplazar el archivo binario o biblioteca en disco; un proceso existente puede continuar usando páginas mapeadas de la edición anterior hasta reinicio/reload adecuado. Para el kernel, instalar un paquete no implica que el kernel activo sea el recién instalado; mecanismos de parche vivo tienen semántica propia y cobertura específica. Verificar por evidencias autorizadas el artefacto en ejecución, versión de app/build y fecha. Mantener diferencias entre fuente, paquete binario, digest de imagen, instancia y proceso. No ejecutar reinicios o actualizaciones en producción por copiar un tutorial.

Dentro de Docker, instalar una corrección en host no reconstruye las bibliotecas de las imágenes ni sustituye contenedores existentes. Deben revisarse capas base, dependencias instaladas durante el build, imagen por digest, política de despliegue y runtime. Una imagen reconstruida con el mismo tag puede tener un nuevo digest; la evidencia debe registrar ambos antes y después, y confirmar que el servicio utiliza el nuevo artefacto. También se debe comprobar si existe una réplica antigua activa, bajo inventario autorizado.

## Comparación reproducible

El programa [debian.py](codigo/debian.py) usa el binario dpkg en modo de comparación, no consulta ni modifica la base de paquetes. Los seis pares ficticios son constantes internas, y el resultado se limita a -1, 0, 1 o None si no hay binario. Las consultas `dpkg --compare-versions` devuelven 0 cuando relación verdadera, 1 cuando falsa y otro código ante errores. No confundir retorno 1 con fallo de aplicación. Los casos incluyen epoch, prerelease tilde, versión igual y revisiones Debian/Ubuntu.

Ejercicio: explica por qué `1:1.0-1` tiene mayor precedencia que `2.0-1` para dpkg. Explica por qué el mismo dato no puede alimentar el comparador SemVer del módulo. Diseña una ficha con versión fuente oficial, versión binaria, release distro, arquitectura, evidencia del runtime, aviso/fecha y responsable. No utilizar inventarios reales en el curso.

Referencias R234, R236 y R237.
