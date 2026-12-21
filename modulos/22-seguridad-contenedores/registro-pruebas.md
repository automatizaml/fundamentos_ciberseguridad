# Registro técnico — 21-12-2026

## Entorno y herramientas

Linux Debian 13.7, kernel 6.18.64 x86_64; CPython 3.12.16, PyYAML 6.0.3, cryptography 50.0.0, SQLite 3.55.0, Git 2.56.1 y GCC 14.2.0. Usuario sin root y sin Docker/Podman/Compose/Buildx/BuildKit/containerd/runc, Syft, Trivy ni Cosign disponibles. No había archivo cgroup.controllers en /sys/fs/cgroup. No se intentaron instalar ni crear namespaces, cgroups, VM o contenedores. No se usa socket, red, CI, sistema real o secretos.

## Resultados observados

- [Regresión](fixtures/regresion.txt): 160 métodos OK, sin saltos. 100 subcasos de matriz Red (5×5×4) no sumados como métodos.
- [Manifiesto](fixtures/comandos-verificados.json): 219 entradas exitosas (29 demos + 29 filtros + suite completa + 160 comandos individuales de mismos métodos, no adicionales).
- [Resultados](fixtures/resultados-locales.json): salidas textuales de demo verificadas, sin secretos.
- OCI Image Layout propio con tres blobs, índice, manifest, config y capa gzip (un archivo de texto no ejecutable). Dos builds coinciden en este entorno; SHA de descriptor, tamaño/mediaType, diff_id del tar, plataforma y blobs se verifican en parser acotado. Se prueba modificación/digest, cuota, tamaño y metadata erróneas, no una validación completa OCI. Layout temporal eliminado.
- Modelo de aplicación de whiteout sobre tar real propio en memoria, no extracción ni OverlayFS. Los bytes de marcador ficticio permanecen en capa previa. Mapa UID, cgroup, runtime, red y puertos son modelos.
- Links de namespaces y uid_map de proc propio. No se crean namespaces. PyYAML real con loader SafeLoader cerrado acotado, rechazo de claves repetidas, tags/anclas/alias e interpolación; no Compose CLI.
- Cuatro propiedades de firma Ed25519 local y negativos con otro digest/identity/key y cambio de contenido; clave efímera no impresa. Modelo de subject/builder/commit no implementa Cosign ni SLSA.
- Git real repo temporal trabajo limpio, 2 commits con identidad fija ficticia y sin configuración global, remoto ni hooks, borrado al cerrar. SQLite real en memoria con CAS sobre digest/revisión, rollback y rechazo stale; no orchestration.
- GCC real compila sonda C propia, flags -std=c11 -O2 -Wall -Wextra -Werror -static; readelf sin INTERP y ejecución nativa como usuario no-root con cuatro booleanos del proceso; no ejecución Docker. No se guardó ELF. Dockerfile y compose para taller opcional VM, no probados por motor.
- Restore de tar propio cerrado, dos archivos de fixture, hashes, rechazo de miembro faltante/corrupto/enlace/sobrescritura; no base de datos real. No extracción arbitraria.
- Integrador: 28 PASA_LOCAL (mezcla modelos/mecanismos), 23 NO_EJECUTADO, total 51, gate PENDIENTE.

## Limitaciones

No hay evidencia de motor OCI ni de enforcement de Docker (userns/rootless, cgroups, seccomp/AppArmor, mounts, redes/firewall, ports), Compose, BuildKit, secret runtime, registro/multiarch pull, SBOM scanner, Trivy, Cosign/Sigstore, CI, restore real de DB ni canario. El anexo C tiene 131 referencias de consulta, E 48 criterios propuestos; D/F/G son recetas/talleres/patrones, no resultados de ejecución. La sonda es ejecutada nativamente, no demuestra aislamiento. La imagen OCI de datos no puede iniciar servicio. No afirmar seguridad de proyectos reales ni conformidad CIS, OCI, SPDX/CycloneDX, SLSA o capacidad de detección. No atribuir compatibilidad Ubuntu/macOS/Windows no probada. El usuario puede preparar staging siguiendo la guía y comparar contra versiones efectivas antes de cualquier cambio productivo.
