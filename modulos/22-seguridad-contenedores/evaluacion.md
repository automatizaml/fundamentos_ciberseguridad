# Evaluación — 100 puntos

Resolver antes de revisar soluciones. Solo escenarios ficticios. El módulo no requiere daemon ni despliegue.

| Nº | Pregunta | Puntos |
|---:|---|---:|
| 1 | Distingue cliente/daemon/runtime/kernel, contenedor/VM y frontera de socket. | 10 |
| 2 | Dibuja OCI layout, digest comprimido/DiffID, index y capas; explica whiteout y plataforma. | 12 |
| 3 | Explica namespaces/userns/rootless, calcula UID 10001 en rango y límites 150000/100000. | 10 |
| 4 | Diseña perfil no-root con NNP, cap_drop, seccomp, MAC, mount y criterios efectivos. | 10 |
| 5 | Diseña red proxy/API/DB de dos familias; explica publish, bridge/ACL y firewall. | 10 |
| 6 | Diseña Dockerfile/build/contexto/cache/secretos y Compose sin escritura de código. | 10 |
| 7 | Diferencia SBOM, VEX, firma y provenance, valida subject y expiración. | 12 |
| 8 | Diseña pipeline GitHub Actions/runner/OIDC de mínimo privilegio y promoción por digest. | 10 |
| 9 | Calcula RPO/RTO del taller 7 y explica backup consistente Odoo/Firma/RAG. | 8 |
| 10 | Interpreta pruebas locales y pendientes, expediente y plan rollback/canario. | 8 |

Aprobación propuesta: 75/100 y ningún fallo crítico de diseño (daemon público o montado sin necesidad, credencial real, acceso DB publicitado no previsto, deploy sin autorización o restore no ensayado presentado como válido). [Soluciones](soluciones.md).
