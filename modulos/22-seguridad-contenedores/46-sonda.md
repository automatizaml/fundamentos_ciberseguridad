# 46. Taller de contenedor scratch: C, ELF estático y Compose restringido

[Índice](README.md) · [Anterior](45-odoo.md) · [Siguiente](47-gate.md)

**Objetivo observable:** explicar el mecanismo y sus límites; gCC -static del C fijo, readelf verifica ausencia de INTERP y ejecución de cuatro booleanos.

El directorio referencia contiene probe.c, Dockerfile, compose.yaml y .dockerignore. La sonda C propia llama geteuid/getegid, prctl PR_GET_NO_NEW_PRIVS y statvfs sobre raíz, y devuelve booleanos. No crea archivos, no abre sockets ni imprime IDs. Compilación GCC con -static y readelf -l confirmaron que el ELF no tiene INTERP; el programa se ejecutó como usuario ordinario en host de aula y devolvió estructura válida. La compilación estática incorpora código de runtime/libc, por lo que no significa ausencia de dependencias ni SBOM vacío. El resultado de root_ro/NNP nativo depende del entorno, no se exige true fuera de contenedor.

FROM scratch, COPY --chown=0:0 --chmod=0555, USER 10001:10001 y ENTRYPOINT exec describen imagen mínima. Compose limita CPU 0,25, 32 MiB memoria y 16 pids como presupuesto de sonda (NO tamaño recomendado para servicio real), rootfs read_only, cap_drop ALL, NNP y network_mode none; no mount, no publicación, no credenciales. Pull policy never y build sin red previstos; si el builder solicita descarga por configuración propia, cancelar. El taller no se ejecutó en Docker porque no hay motor disponible. La guía exige VM propia, snapshot y proyecto exclusivo, y advierte que no se debe modificar el daemon de producción.

Oráculos esperados dentro de contenedor compatible: UID/GID no-root=1, NNP=1, root_ro=1. La sonda no comprueba enforcement de cuotas, perfil efectivo seccomp, MAC, conectividad ni aislamiento del namespace. Para validar perfil completo, protocolo E requiere evidencia adicional. No ejecutar el binario con privilegios, ni introducir archivos o red; no bajar imágenes de terceros. La ventaja pedagógica reside en poder seguir los bytes de código a binario y Dockerfile sin dependencia remota y separar prueba nativa de contenedor.

## Consolidación práctica

Realiza el [laboratorio 07](laboratorios/07-sonda.md) con [código original](codigo/sonda.py). Retener resultado no-root/observaciones; no hay Docker. Para runtime, seguir guía sólo VM aislada; sin relax de restricciones. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R556, R546, R597, en [referencias](../../docs/referencias.md).
