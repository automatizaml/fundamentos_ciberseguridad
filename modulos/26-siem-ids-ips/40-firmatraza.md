# 40. Caso Firmatraza: firma y autenticación móvil

[Índice del módulo](README.md) · [Código relacionado](codigo/integrador.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de caso firmatraza: firma y autenticación móvil. **Prerrequisito:** M24-M25 y las secciones anteriores.

Flujo negocio: emisión solicitud, acceso, verificación, autorización, firma, evidencia. Audit event no sensible: request_id, tenant derivado identidad, acción/outcome, reason_code, pseudónimo opaco, referencia expediente protegida, UTC. Nunca OTP, magic-link, URL completa, RUT, correo, PDF/token. SIEM observa, no fuente única de validez firma.

Hipótesis1: denegaciones repetidas por UX móvil, binding incorrecto o actividad deliberada; correlacionar tenant+actor+flujo, no IP; revisar versión, tasa y reason. 403 no exfiltración. Hipótesis2: admin cambia política, comparar ticket y FIM configuración sin documento. Hipótesis3: inicio sin cierre puede cancelación, expiración, pérdida/transporte; no firma falsa.

Nginx sanea request_id y query; FastAPI evento estructurado; Wazuh recoge audit JSONL; manager detecta; indexer referencia mínima; analista interno. NIDS autorizado sólo metadata TLS. Distinguir prueba operacional de efecto jurídico.

Taller dos tenants a/b, denegado duplicado, permitido, conflicto. Comprobar dedup y alcance; añadir evento cierre, diseñar timeout con tolerancia UX. No cuenta ni contenido real.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a integrador.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R797 — [Wazuh 4.14 Architecture](https://documentation.wazuh.com/4.14/getting-started/architecture.html). Arquitectura clásica y puertos.
- R803 — [Wazuh 4.14 JSON decoder](https://documentation.wazuh.com/4.14/user-manual/ruleset/decoders/json-decoder.html). Decodificación JSON.
- R823 — [OpenSearch Query DSL](https://docs.opensearch.org/latest/query-dsl/). Búsqueda y filtros.
