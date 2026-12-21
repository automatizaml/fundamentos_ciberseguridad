# Módulo 22 — Docker, contenedores, virtualización y seguridad de la cadena de suministro

[Curso](../../README.md) · [Programa](../../docs/programa.md) · [Anterior: hardening Linux](../21-hardening-linux/README.md)

**Versión 0.22 · 21 de diciembre de 2026 · disponible para revisión.** 47 lecciones, 29 laboratorios Python originales, una sonda C compilada como parte de laboratorio, 160 pruebas. Aplica los conceptos a VPS Ubuntu, Docker Compose, Firmatraza, Deepquery y Odoo mediante casos sintéticos.

No es una lista de trucos Docker: se explica qué separa realmente un contenedor del host, cómo se identifica el artefacto exacto, qué controla el daemon, cómo probar un perfil de mínimo privilegio y cómo promover una imagen verificable sin perder integridad de datos.

## Objetivos medibles

- Explicar arquitectura Engine, virtualización, OCI, capas, digests y plataforma; construir y verificar layout de datos.
- Calcular mapeos UID y recursos, separar namespaces/cgroups/capabilities/NNP/seccomp/MAC; distinguir rootless y USER.
- Diseñar redes Compose, publicación IPv4/IPv6, egress, volúmenes, secretos y controles de runtime.
- Razonar Dockerfile, multistage, BuildKit/contexto/caché, YAML efectivo, señales, health, logs y backup.
- Vincular SBOM/VEX/firma/procedencia al digest y plataforma; proponer CI/CD con permisos mínimos, revisión y promoción.
- Evaluar arquitectura de proyectos, rollback/restore y gate con evidencia local vs staging.

## Ruta pedagógica

| Bloque | Lecciones | Entregable |
|---|---|---|
| I. Arquitectura y OCI | 01–07 | Artefacto reproducible y modelo de amenazas |
| II. Kernel, identidad, runtime | 08–14 | Perfil y razonamiento de aislamiento |
| III. Redes, datos y construcción | 15–24 | Matriz de flujos, contexto y secretos |
| IV. Compose y continuidad | 25–30 | Perfil de servicio y diagnóstico |
| V. Supply chain y CI/CD | 31–42 | Cadena de evidencias y promoción |
| VI. Casos y proyecto | 43–47 | Expediente, sonda y gate |

Prerrequisitos: módulos 03, 04, 08, 10, 11, 14–21. Linux de aula sin root, Python 3.12, PyYAML 6.0.3, cryptography 50.0.0, Git 2.56.1, GCC 14.2.0 con libc estática, readelf. No instalar software automáticamente. Los modelos pueden estudiarse en otras plataformas, pero sólo Linux Debian fue verificado. No Docker Engine/Compose/BuildKit, VM nueva, red, registry, escáner, Cosign ni CI reales. Requiere entorno propio aislado y autorización para cualquier protocolo posterior. No ejecutar ejemplos contra host productivo ni montar sockets o credenciales reales.

## Lecciones (47)

1. [Modelo de amenazas de contenedores y ciclo de vida](01-amenazas.md)
2. [Arquitectura Docker: cliente, daemon, containerd, runtime y kernel](02-arquitectura.md)
3. [VM, contenedor, microVM e aislamiento por hardware](03-virtualizacion.md)
4. [OCI: especificaciones de imagen, distribución y runtime](04-oci.md)
5. [Digests, config, manifest, index, diffID y reproducibilidad](05-digests.md)
6. [Capas tar, whiteouts y copy-on-write de OverlayFS](06-capas.md)
7. [Índice multiplataforma, amd64/arm64, emulación y SBOM](07-multiarch.md)
8. [Namespaces Linux: PID, mount, UTS, IPC, network, user y cgroup](08-namespaces.md)
9. [PID 1, señales, procesos secundarios y cierre ordenado](09-pid1.md)
10. [User namespaces, subuid/subgid, root y rootless](10-userns.md)
11. [Cgroups v2: controladores, jerarquía, CPU, memoria, IO y tareas](11-cgroups.md)
12. [Capabilities, bounding set, NNP y root mínimo](12-capabilities.md)
13. [Seccomp, AppArmor, SELinux y defensa en profundidad](13-seccomp-mac.md)
14. [Daemon, socket, contextos y frontera administrativa](14-daemon-rootless.md)
15. [Bridge Docker, veth, DNS, redes Compose y conectividad](15-red-bridge.md)
16. [EXPOSE, publish, binding, NAT, IPv4 e IPv6](16-publicacion.md)
17. [Docker, firewall host, iptables/nftables y egress](17-firewall.md)
18. [Capa escribible, bind mounts, volúmenes, tmpfs y datos](18-almacenamiento.md)
19. [Propietarios, datos persistentes, migración y read-only rootfs](19-volumen-uid.md)
20. [Contexto de build, .dockerignore y superficie de transferencia](20-contexto.md)
21. [Dockerfile: FROM, RUN, COPY, USER, ENTRYPOINT y CMD](21-dockerfile.md)
22. [Multistage, toolchain, imágenes mínimas y cadena de dependencias](22-multistage.md)
23. [BuildKit, DAG, caché, build args y secretos de construcción](23-buildkit.md)
24. [Secretos de runtime, Compose, configuración y rotación](24-secretos.md)
25. [Compose: modelo de servicios, proyectos, redes y volúmenes](25-compose.md)
26. [YAML, interpolación, merge y validación de configuración efectiva](26-yaml.md)
27. [Compose de mínimo privilegio: perfil runtime completo](27-compose-hardening.md)
28. [Healthcheck, depends_on, restart y disponibilidad](28-salud.md)
29. [Logs, eventos, stats, límites, OOM y diagnóstico de incidentes](29-observabilidad.md)
30. [Backup y restore de servicios contenerizados, RPO/RTO y consistencia](30-backup.md)
31. [Registry, tags, digest, referrers, autenticación y promoción](31-registry.md)
32. [SBOM: SPDX, CycloneDX, purl, grafo y comparación](32-sbom.md)
33. [Syft, Trivy, Grype y vulnerabilidad aplicable](33-scanner.md)
34. [VEX, excepciones de supply chain y gestión de deriva](34-vex.md)
35. [Firma de imágenes, Ed25519, confianza y Sigstore/Cosign](35-firmas.md)
36. [Procedencia, in-toto, SLSA y material de build](36-slsa.md)
37. [Git, tags, commits, ramas protegidas y revisiones](37-git.md)
38. [GitHub Actions: trust boundary, permisos, pin y eventos](38-github-actions.md)
39. [Runners, OIDC federado, entornos y separación de autoridad](39-runners.md)
40. [CI/CD por etapas: tests, build, SBOM, scan, firma y admisión](40-pipeline.md)
41. [Despliegue por digest, canary, CAS, migraciones y rollback](41-rollout.md)
42. [Compose, Swarm, Kubernetes y políticas de admisión](42-orquestacion.md)
43. [Caso Firmatraza: arquitectura por servicios, firma y evidencia](43-firmatraza.md)
44. [Caso Deepquery: RAG, indexador, vector store, egreso e IA](44-deepquery.md)
45. [Caso Odoo y PostgreSQL: filestore, addons, workers y despliegue](45-odoo.md)
46. [Taller de contenedor scratch: C, ELF estático y Compose restringido](46-sonda.md)
47. [Proyecto integrador: expediente de seguridad y release controlado](47-gate.md)

## Laboratorios (29)

1. [Virtualizacion](laboratorios/01-virtualizacion.md) · [código](codigo/virtualizacion.py)
2. [Runtime](laboratorios/02-runtime.md) · [código](codigo/runtime.py)
3. [Oci](laboratorios/03-oci.md) · [código](codigo/oci.py)
4. [Capas](laboratorios/04-capas.md) · [código](codigo/capas.py)
5. [Plataforma](laboratorios/05-plataforma.md) · [código](codigo/plataforma.py)
6. [Namespaces](laboratorios/06-namespaces.md) · [código](codigo/namespaces.py)
7. [Sonda](laboratorios/07-sonda.md) · [código](codigo/sonda.py)
8. [Uidmap](laboratorios/08-uidmap.md) · [código](codigo/uidmap.py)
9. [Cgroup](laboratorios/09-cgroup.md) · [código](codigo/cgroup.py)
10. [Workflow](laboratorios/10-workflow.md) · [código](codigo/workflow.py)
11. [Red](laboratorios/11-red.md) · [código](codigo/red.py)
12. [Puertos](laboratorios/12-puertos.md) · [código](codigo/puertos.py)
13. [Egreso](laboratorios/13-egreso.md) · [código](codigo/egreso.py)
14. [Volumen](laboratorios/14-volumen.md) · [código](codigo/volumen.py)
15. [Contexto](laboratorios/15-contexto.md) · [código](codigo/contexto.py)
16. [Dockerfile](laboratorios/16-dockerfile.md) · [código](codigo/dockerfile.py)
17. [Cache](laboratorios/17-cache.md) · [código](codigo/cache.py)
18. [Secretos](laboratorios/18-secretos.md) · [código](codigo/secretos.py)
19. [Compose modelo](laboratorios/19-compose_modelo.md) · [código](codigo/compose_modelo.py)
20. [Health](laboratorios/20-health.md) · [código](codigo/health.py)
21. [Telemetria](laboratorios/21-telemetria.md) · [código](codigo/telemetria.py)
22. [Backup](laboratorios/22-backup.md) · [código](codigo/backup.py)
23. [Procedencia](laboratorios/23-procedencia.md) · [código](codigo/procedencia.py)
24. [Sbom](laboratorios/24-sbom.md) · [código](codigo/sbom.py)
25. [Vex](laboratorios/25-vex.md) · [código](codigo/vex.py)
26. [Firma](laboratorios/26-firma.md) · [código](codigo/firma.py)
27. [Git aula](laboratorios/27-git_aula.md) · [código](codigo/git_aula.py)
28. [Rollout](laboratorios/28-rollout.md) · [código](codigo/rollout.py)
29. [Gate](laboratorios/29-gate.md) · [código](codigo/gate.py)

## Taller nativo y anexos

- [Sonda C scratch/Compose](referencia/README.md): preparación de contexto local sin descargas; C compilado y ejecutado nativamente; build y runtime Docker pendientes.
- [A. 59 comandos de programas/filtros/regresión ejecutados](anexos/A-comandos-ejecutados.md)
- [B. 160 comandos de regresión individual ejecutados](anexos/B-regresion.md)
- [C. 131 consultas Docker/Linux/supply chain no ejecutadas](anexos/C-consultas.md)
- [D. 68 recetas de diagnóstico](anexos/D-recetas.md)
- [E. 48 verificaciones propuestas para staging (pendientes)](anexos/E-staging.md)
- [F. 8 talleres transversales](anexos/F-talleres.md)
- [G. Patrones CI/CD y análisis de artefactos](anexos/G-pipeline.md)
- [18 plantillas CSV](plantillas/README.md), [glosario](glosario.md), [evaluación](evaluacion.md), [soluciones](soluciones.md).
- [Registro técnico](registro-pruebas.md) · [resultados](fixtures/resultados-locales.json) · [referencias primarias](../../docs/referencias.md).

## Ejecutar regresión

Desde el directorio del módulo, Linux compatible y usuario sin privilegios:

~~~bash
python3 -B -m unittest discover -s tests -v
python3 -B codigo/oci.py
python3 -B codigo/firma.py
python3 -B codigo/sonda.py
python3 -B codigo/gate.py
~~~

**160 métodos aprobados, 219 comandos ejecutados** (incluye los mismos métodos ejecutados individualmente). 100 subcasos de una matriz, no sumados a métodos. OCI Image Layout propio de datos no ejecutable, gzip/tar/SHA256, lectura de proc propio, parsing YAML, Ed25519, Git aislado, transacción SQLite rollback y compilación C ELF estática reales, modelos restantes. Ningún daemon, contenedor, sandbox, registry, SBOM scanner, Sigstore, runner, VM o aplicación real. Gate 28/51 PASA_LOCAL y 23 NO_EJECUTADO; **PENDIENTE**. No constituye certificación OCI/SLSA ni hardening del VPS.

**Siguiente unidad:** [módulo 23 — Cloud/VPS, IAM, secretos y responsabilidad compartida](../23-seguridad-cloud/README.md).
