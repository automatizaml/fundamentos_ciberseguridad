# Taller nativo opcional — sonda scratch sin descargas

**Estado: compilación estática y ejecución nativa verificadas; Docker y Compose NO EJECUTADOS.** Sólo en VM Linux propia, desechable, aislada de redes corporativas y de producción, con Docker/Compose y GCC+libc estática ya disponibles y autorización de uso del daemon. No se monta ningún archivo o socket del host, no se publican puertos, no se conecta a red, no hay credenciales ni imagen externa. No instalar el motor para este ejercicio en la máquina que presta servicios. Una ejecución contra el daemon crea recursos de Docker: ejecutar sólo con nombre de proyecto dedicado y verificar un contexto de VM previamente autorizado; si no es inequívoco, detenerse. El binario es propio, sin descarga.

## 1. Preparación

Copia únicamente los cuatro archivos del directorio a un directorio de staging privado nuevo: probe.c, Dockerfile, compose.yaml y .dockerignore. No agregar otros archivos. Compila en la arquitectura de la VM (no mezclar amd64/arm64):

~~~bash
gcc -std=c11 -O2 -Wall -Wextra -Werror -static -o probe probe.c
readelf -l probe
./probe
~~~

El ELF local no debe tener segmento INTERP. Observa sólo booleanos; nnp y root_ro dependen del entorno nativo. El código no altera el rootfs ni prueba escape. No necesita un archivo secreto o un servicio.

## 2. Preflight que se propone (sin ejecutar aquí)

Verifica con el propietario que el endpoint de Docker corresponde a la VM aislada; una variable DOCKER_HOST o DOCKER_CONTEXT puede cambiar el destino. No uses un contexto desconocido/remoto. La versión específica debe admitir las opciones de Dockerfile y Compose; si no, deja la prueba pendiente en lugar de relajar el perfil.

~~~bash
docker version
docker compose version
docker context show
docker compose -p aula22-sonda -f compose.yaml config --quiet
~~~

Revisar el YAML compuesto localmente (no exportar configuraciones de otros servicios). No usar un proyecto o etiqueta ya existente. La etiqueta aula-sonda:local es deliberadamente de taller; no se utiliza en release. Sin permitir descargas ni --pull, construir exclusivamente el fixture scratch (el builder puede depender de su configuración; si solicita red, cancelar):

~~~bash
docker compose -p aula22-sonda -f compose.yaml build sonda
docker compose -p aula22-sonda -f compose.yaml run --rm --no-deps sonda
~~~

Esperado **no observado con Docker**: uid_no_root=1, gid_no_root=1, nnp=1, root_ro=1. Resultado distinto = revisar; no añadir --privileged, no compartir red ni socket. La sonda termina inmediatamente; no hay healthcheck, tráfico ni servicios escuchando. Si el build/run no termina, usar procedimiento de parada del proyecto aprobado desde consola de VM; no usar prune ni borrar volúmenes ajenos. Limpieza: los recursos de esta VM desechable se revierten con su snapshot; si usa limpieza dirigida, revisar IDs del proyecto primero, sin afectar otros proyectos. Nunca modificar la VM productiva.

## 3. Qué demuestra y qué no

Compilación nativa y ELF estático, después en staging verificación de identidad y tres propiedades del runtime. No prueba seccomp efectivo, protección de todos montajes, memoria/CPU real, firewall, procedencia criptográfica, CVE, registry, multiarch, Apps reales o aislamiento contra un kernel comprometido. Para un examen adicional usa [protocolo de staging](../anexos/E-staging.md) y [referencias](../../../docs/referencias.md). Nunca uses la sonda como servicio productivo.
