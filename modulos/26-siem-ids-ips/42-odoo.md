# 42. Caso Odoo: ERP, PostgreSQL y backups

[Índice del módulo](README.md) · [Código relacionado](codigo/controles.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de caso odoo: erp, postgresql y backups. **Prerrequisito:** M24-M25 y las secciones anteriores.

ERP multiempresa: acceso funcional aplicación/DB, no perímetro. Usuario legítimo puede acceder empresa A no B. Odoo, PostgreSQL y proxy identidades distintas; correlacionar operación/actor opaco con binding aprobado. No salarios/nómina, nombres, token ni SQL valores.

Hipótesis: permisos/grupos cambiados, login admin fuera de patrón, backup fallido, configuración. SCA FAIL no incidente; remediación/excepción. CVE inventariado no explotación. FIM cambio no identidad; logs backup registran ejecución, manifest hash, duración y retest. Backup OK no restore.

Agente host recoge logs seguridad y JSONL de auditoría app. M18 RLS/roles mínimos; no consultas globales producción. Diferentes empresas no rol SIEM total. Docker: visibilidad logs sin socket montado. Proxy TLS y DB interna, no captura datos nómina.

Taller cambio política con ticket, backup retrasado y heartbeat ausente. Clasificar estado, cobertura y dueño. Restore fixture y comparación consulta. Asignar prioridad por impacto/continuidad, no sólo level.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a controles.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R797 — [Wazuh 4.14 Architecture](https://documentation.wazuh.com/4.14/getting-started/architecture.html). Arquitectura clásica y puertos.
- R807 — [Wazuh 4.14 FIM](https://documentation.wazuh.com/4.14/user-manual/capabilities/file-integrity/index.html). Integridad.
- R808 — [Wazuh 4.14 SCA](https://documentation.wazuh.com/4.14/user-manual/capabilities/sec-config-assessment/index.html). Configuración.
