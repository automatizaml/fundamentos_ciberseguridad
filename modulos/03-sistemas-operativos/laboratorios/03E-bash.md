# 03-E — Bitácora mínima con Bash

[Índice](../README.md) · [Teoría](../08-operacion-defensiva.md) · [Código](../codigo/diagnostico.sh) · [Catálogo Linux](../anexos/A-comandos-linux.md)

**Tiempo:** 45–60 min. **Alcance:** GNU/Linux, Bash y coreutils. No necesita sudo. Crea directorio temporal propio, no cambia servicios ni el entorno de la shell padre.

```bash
bash -n codigo/diagnostico.sh
bash codigo/diagnostico.sh
```

Salida observada:
```text
Modo archivo: 600
Modo directorio: 700
Bytes: 19
SHA-256: c497df0609817ecb73f17a242e5f39b47940b6507df527de6ce5b1d04f0cfc2e
PID de esta shell: 2
```

El PID cambia. El texto es 'registro de prueba' más LF. set -euo pipefail solicita tratamiento de determinados estados de error, variables no definidas y fallos en pipelines (tiene excepciones contextuales; no sustituye comprobar errores). umask 077 quita permisos de grupo y resto en creaciones sin ACL predeterminada relevante. mktemp -d crea nombre único. Las comillas evitan división de palabras y expansión de patrones al pasar rutas. stat GNU muestra bits, wc cuenta bytes, sha256sum calcula huella. trap limpia un nombre conocido y rmdir exige carpeta vacía; no limpia en todos los tipos de terminación abrupta.

## Experimento

Siguiendo el anexo Linux, crea otro directorio de prueba. Cambia un carácter en TU archivo, computa el hash antes y después y compara; el hash debe cambiar. Explica por qué un valor igual no demuestra quién autorizó el archivo. Si stat -c no existe en macOS/BSD, emplea Python del laboratorio 03-B o consulta la variante de la plataforma; no asumas que el script GNU es portable.

## Desafío

En una copia del script, agrega una salida de hora UTC y una comprobación explícita de que los bytes esperados son 19. Escribe una prueba con un texto de distinta longitud y demuestra que el retorno no exitoso se interpreta como error de validación, no como compromiso del host. No amplíes el script para leer directorios arbitrarios.

**Evidencia:** salida, versión Bash, comparación de hashes, explicación de permisos y limpieza. Si la limpieza falla, identifica solo el temporal propio, revisa contenido y no uses rm recursivo.
