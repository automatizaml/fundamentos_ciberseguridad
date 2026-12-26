# 37. Proteger SIEM: RBAC, DLS, TLS y multitenant

[Índice del módulo](README.md) · [Código relacionado](codigo/acceso.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de proteger siem: rbac, dls, tls y multitenant. **Prerrequisito:** M24-M25 y las secciones anteriores.

SIEM concentra riesgo. Operador, analista, auditor y agente escritor necesitan permisos diferentes. Agente escribe clase de eventos, no lee índices/create rules. Dashboard tenant (espacio objetos visuales) no necesariamente restricción de documentos. OpenSearch Security DLS/FLS depende versión/config; revisar roles superpuestos que amplíen acceso. Filtro UI insuficiente.

Capas: identidad de fuente, binding tenant, índices/esquema, permisos índice/documento, backend autorizado, filtro, proyección, auditoría. Pyme SaaS: SIEM interno sin clientes directos inicialmente; portal exige aislamiento desde API o cluster/índices según riesgo. No mismo usuario admin para agente/UI. TLS CA/nombre y renovación; no desactivar validación.

Modelo visible exige requested en principal.tenants y proyecta campos; no autenticación, RLS o DLS real. a solicita b→PermissionError; a consulta a sin filas b/secret. Plataforma: roles aula, probar búsqueda/agregación/export/dashboard/API con dos usuarios; permiso adicional no debe romper aislamiento. Revisión independiente.

Bitácora acceso a evidencia: identidad, motivo, ventana, resultado; auditar cambios de roles. No publicar configuración productiva.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a acceso.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R797 — [Wazuh 4.14 Architecture](https://documentation.wazuh.com/4.14/getting-started/architecture.html). Arquitectura clásica y puertos.
- R822 — [OpenSearch document-level security](https://docs.opensearch.org/latest/security/access-control/document-level-security/). Permisos de documentos.
- R823 — [OpenSearch Query DSL](https://docs.opensearch.org/latest/query-dsl/). Búsqueda y filtros.
