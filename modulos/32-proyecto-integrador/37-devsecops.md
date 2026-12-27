# 37 · DevSecOps y el pipeline como sistema de control

La seguridad no se agrega al final, pero tampoco todo hallazgo debe bloquear sin criterio. Un pipeline reproduce build, prueba, análisis, empaqueta y entrega evidencia. La rama principal se protege con revisión, tests, identidades de automatización limitadas y control de cambios; separar credenciales de deploy de las de pull request. El workflow de referencia está en infra/ci, no instalado ni ejecutado en GitHub Actions.

~~~mermaid
flowchart LR
 C[Commit revisado] --> T[Tests y oráculos]
 T --> S[Análisis dependencias y secretos]
 S --> B[Build reproducible + SBOM]
 B --> A[Attestation / firma release]
 A --> G{Gate staging}
 G -->|pendiente| R[Remediar y retest]
 G -->|revisado| D[Canary autorizado]
~~~

No entregar secrets a código no confiable; runner efímero, permisos mínimos, acciones fijadas a SHA completo verificado, lock de dependencias con hashes, y artefactos enlazados a commit. Referencia de workflow usa tags como punto de partida, por eso no es release pipeline. Evitar logs con dumps del entorno, credenciales, datos personales o llaves. El objeto de prueba debe ser la misma versión que se despliega; no reconstruir en producción con tags móviles.

Práctica: ejecutar regression local, demo, ops y supply; conservar resultados y hash del manifiesto, revisar diferencia de archivos. No afirmar CICD ejecutado por existir YAML.
