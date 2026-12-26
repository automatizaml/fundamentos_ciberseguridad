# 15. Agentes: inscripción, grupos y ciclo de vida

[Índice del módulo](README.md) · [Código relacionado](codigo/salud.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de agentes: inscripción, grupos y ciclo de vida. **Prerrequisito:** M24-M25 y las secciones anteriores.

Agente es actor identificado, host inventariado y canal autenticado. Active no basta: verificar versión, origen, config efectiva, último evento, canario. Clonar VM con agente inscrito puede duplicar identidad; contemplar procedimiento oficial de reinscripción en entorno controlado. ID no es tenant ni prueba que todo evento pertenece a workload.

Inscripción requiere nombre de aula, owner, versión compatible, endpoint manager, CA/cert y procedimiento de onboarding por rama, red, grupo. No compartir claves de agente ni tokens en Git. Retirado deja de tener acceso, inventario histórico no borra evidencia. Epoch de regeneración evita colisión de IDs.

Grupos aplican perfiles por rol Linux, gateway, contenedor. Grupo no es separación tenant de almacenamiento. Validar cambio en un agente y revisar config efectiva, copia y rollback. No activar FIM de toda raíz ni active response. Taller guía enrolamiento en VM aislada, no producción.

Heartbeat reciente con logs ausentes indica posible fallo localfile, permisos o parsing. El modelo diferencia UNKNOWN, BLIND, DEGRADED, CLOCK_REVIEW y HEARTBEAT_OK. Heartbeat healthy no prueba todas las fuentes.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a salud.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R797 — [Wazuh 4.14 Architecture](https://documentation.wazuh.com/4.14/getting-started/architecture.html). Arquitectura clásica y puertos.
- R800 — [Wazuh current architecture](https://documentation.wazuh.com/current/getting-started/architecture.html). Rama current 5.x consultada; diferencias con 4.x.
- R806 — [Wazuh 4.14 agent grouping](https://documentation.wazuh.com/4.14/user-manual/agent/agent-management/grouping-agents.html). Configuración por grupos.

- R826 — [Wazuh 4.14 enrollment](https://documentation.wazuh.com/4.14/user-manual/agent/agent-enrollment/index.html).
