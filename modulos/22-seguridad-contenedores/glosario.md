# Glosario

| Término | Significado |
|---|---|
| OCI | Open Container Initiative, contratos de imagen/runtime/distribución |
| daemon | Servicio que administra objetos Docker |
| containerd | Runtime de alto nivel de ciclo de vida |
| runc | Runtime OCI Linux |
| manifest | Objeto que liga config/capas por descriptores |
| index | Descriptores de manifests, frecuentemente multiplataforma |
| mediaType | Identificador de formato de contenido |
| digest | Hash de bytes exactos con algoritmo |
| DiffID | Digest de capa descomprimida |
| tag | Referencia nominal normalmente mutable |
| whiteout | Marcador de eliminación lógica de capa |
| OverlayFS | Vista combinada lower/upper con copy-on-write |
| namespace | Vista específica de recurso kernel |
| cgroup | Control y contabilidad de recursos |
| rootless | Daemon y contenedores ejecutados sin root host |
| userns-remap | Mapeo de identidad interior/exterior |
| NNP | NoNewPrivileges |
| seccomp | Filtro de syscalls |
| MAC | Control obligatorio basado en política |
| bind mount | Montaje de ruta host al contenedor |
| volume | Almacenamiento gestionado separado de capa de contenedor |
| tmpfs | Filesystem temporal en memoria según kernel |
| Bridge | Red virtual con forwarding local |
| publish | Publicación host de puerto contenedor |
| context | Entrada de build o endpoint CLI, según uso |
| BuildKit | Motor de construcción con grafo/caché |
| stage | Etapa de Dockerfile multistage |
| SBOM | Inventario de componentes de software |
| purl | Package URL para identidad de paquete |
| VEX | Declaración de afectación de vulnerabilidad |
| Sigstore | Ecosistema de firma y transparencia |
| Cosign | Herramienta de firma/verificación |
| DSSE | Envelope firmado de datos según protocolo |
| SLSA | Marco de seguridad de cadena de suministro |
| provenance | Procedencia de artefacto/inputs/builder |
| in-toto | Framework/especificación de attestations |
| OIDC | OpenID Connect, federación de identidad |
| runner | Ejecutor de job CI |
| canary | Liberación acotada y medible |
| CAS | Compare-and-swap condicionado a estado |
| RPO | Objetivo de punto de recuperación |
| RTO | Objetivo de tiempo de recuperación |
| gate | Puerta de decisión basada en evidencia y riesgo |
