# 38. Minimización, residencia y evidencia

[Índice del módulo](README.md) · [Código relacionado](codigo/privacidad.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de minimización, residencia y evidencia. **Prerrequisito:** M24-M25 y las secciones anteriores.

Logs pueden incluir RUT, IP, email, token, URL firmada, error, cuerpo documental. Minimizar origen con allowlist/redacción, no sólo UI (raw ya almacenado). ID opaco estable vinculado bajo acceso; hash de dato predecible no anonimiza. No OTP ni token parcial reutilizable.

Wazuh FIM diferencias si configurado; EVE puede contener metadata/payload/packet. Activar sólo tipos necesarios y evitar contenido. Firmatraza no PDF/RUT/firma, Deepquery no prompts/chunks/embedding, Odoo nómina no salarios ni nombres. Emitir códigos y motivo.

Residencia depende índice, backups, soporte, accesos, exportación y proveedores. Servidor Chile no basta si snapshot/alerta afuera. Revisar obligaciones con asesoría competente; no conclusión legal (M31). Retención incluye disposición aprobada, hold y permisos restore.

Modelo allowlist escalar excluye claves desconocidas pero no valida que campo permitido no contenga token. Añadir validación en productor. Minimizar no sustituye threat model y auditoría. Ejercicio: incluir token ficticio bajo clave no permitida y dentro de request_id; explicar diferencia.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a privacidad.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R797 — [Wazuh 4.14 Architecture](https://documentation.wazuh.com/4.14/getting-started/architecture.html). Arquitectura clásica y puertos.
- R821 — [OpenSearch snapshot and restore](https://docs.opensearch.org/latest/tuning-your-cluster/availability-and-recovery/snapshots/snapshot-restore/). Snapshots y recuperación.
- R822 — [OpenSearch document-level security](https://docs.opensearch.org/latest/security/access-control/document-level-security/). Permisos de documentos.
- R829 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada con gestión de riesgos.
