# Soluciones razonadas

1. CLI solicita operación al daemon; runtime establece proceso/namespace/mount/cgroup en kernel. Contenedor comparte kernel, VM añade frontera invitada/hipervisor. Socket permite operaciones de alto impacto; no montar en aplicación. 10 pts.
2. Index apunta a manifest(s), manifest describe config y capas; digest sobre bytes exactos, DiffID sobre tar descomprimido. Whiteout elimina nombre en vista no bytes de blob anterior. Manifest/platform exactos deben corresponder al artefacto. 12 pts.
3. Namespace es vista, cgroup cantidad/control; UID 10001+100000=110001, límite cuota/period 1,5 CPU; rootless daemon sin root vs userns remapea y USER no-root runtime. No universal. 10 pts.
4. UID/GID dedicados, NNP, caps mínimas, perfil seccomp/MAC soportado, rootfs ro, mounts estado específicos, sin socket/host namespaces, pruebas legítimas y negativas. No deducir enforcement por YAML. 10 pts.
5. Internet proxy HTTPS; front proxy/api; datos api/db; DB sin publicación. EXPOSE metadato, ports publicación. Matriz de flujos no equivale a pertenencia; firewall host y proveedor, DNAT/forward y v4/v6. 10 pts.
6. Base mantenida digest fijado y actualización; contexto mínimo/ignore, stages builder/runtime, lock, exec form y USER; secret mounts si autorizado, no ARG/ENV; verificar composición y runtime; cache no parche. 10 pts.
7. SBOM inventario sujeto/plataforma, VEX afectación con evidencia/aprobación y expiry, firma bytes/identidad, provenance fuente/material/builder/subject. Vencimiento exacto excluido; otra imagen no usa excepción. 12 pts.
8. PR read-only sin secrets/runner protegido; revisión, pin SHA, build aislado, D verificado, OIDC restringido claims, deploy con rol separado y aprobación; promover D no rebuild. 10 pts.
9. 14h30 pérdida potencial; 60 GB a 40 MB/s=25 minutos ideal, quedan 35 de RTO. Odoo DB+filestore, Firmatraza DB+PDF/evidencia, Deepquery doc/ACL/índice consistente; restore aislado y retest. 8 pts.
10. 28/51 comprobaciones PASA_LOCAL, 23 pendientes, gate PENDIENTE; runtime/scanner/registry/CI no ejercitados. Canary, compatibilidad de datos, backup restore y aprobación; CAS protege estado local de fixture no despliegue. 8 pts.
