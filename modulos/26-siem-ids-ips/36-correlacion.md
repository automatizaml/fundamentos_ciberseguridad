# 36. Correlación host, red y aplicación: causalidad

[Índice del módulo](README.md) · [Código relacionado](codigo/correlacion.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de correlación host, red y aplicación: causalidad. **Prerrequisito:** M24-M25 y las secciones anteriores.

Dos alertas en cinco segundos podrían ser operaciones independientes. Requiere entidades comparables, ventana, origen, hipótesis y alternativas. Sensor red sin evento app puede ser pérdida de visibilidad o no llegar backend, no necesariamente bloqueo.

Modelo une host y net si tenant, binding (tenant,sensor,IP) resuelve asset, |Δt|≤ventana. IDs candidatos. host a/firma t10 y EVE a/gateway t15, binding, ventana5 sí;4 no; tenant b misma IP no. NAT y reutilización requieren binding válido a fecha; código no versiona, extender valid_from/valid_until.

SaaS request_id de proxy confiable propagado mejora relación. Decisiones authorization/audit negocio son autoritativas, no cuerpos tráfico. Correlacionar tres señales sin tres incidentes. Agrupar por tenant/regla/asset/ventana y eventos distintos preservando referencias.

Expediente: fuente de hecho, timestamp, desfase, hipótesis bug/control funcionando/abuso, prueba discriminante. Si falta evidencia, revisar o retest autorizado; no respuesta por asociación automática.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a correlacion.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R813 — [Suricata 8.0.7 EVE format](https://docs.suricata.io/en/suricata-8.0.7/output/eve/eve-json-format.html). Tipos, flow_id.
- R823 — [OpenSearch Query DSL](https://docs.opensearch.org/latest/query-dsl/). Búsqueda y filtros.
- R829 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada con gestión de riesgos.
