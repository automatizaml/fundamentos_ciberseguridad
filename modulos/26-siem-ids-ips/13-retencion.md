# 13. Retención, rollover, snapshots y restauración

[Índice del módulo](README.md) · [Código relacionado](codigo/retencion.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de retención, rollover, snapshots y restauración. **Prerrequisito:** M24-M25 y las secciones anteriores.

Retención no equivale a dejar crecer hasta llenar disco. Ciclo de vida: cambios de estado por edad/tamaño, disponibilidad, vencimiento. Rollover cambia destino escritura a índice nuevo por alias/data stream, no borra. Read-only histórico. Borrado requiere política aprobada, hold y verificación. ISM varía por versión; no aplicar automatismos a índice nativo Wazuh sin revisar impacto.

Clases: alertas y evidencia, métricas, logs de acceso, payload. No almacenar PII "por si acaso". Snapshot indexer preserva segmentos según estado durante proceso; no necesariamente instante consistente de toda aplicación. Backup incluye configuración, certificados/secretos adecuados, reglas, agentes, roles, datos, expedientes; mecanismos separados.

RPO pérdida admisible (24h ejemplo), RTO plazo de restaurar (4h ejemplo). Copia diaria no acredita RPO ni RTO. Restore a entorno aislado: comparar conteos, hashes, versiones/mapping, permisos, positivo/negativo. No probar sobrescribiendo original.

Modelo KEEP,HOLD,VERIFY_BACKUP,REVIEW_DELETE no borra. Práctica SQLite copia base en memoria con backup, integridad y lectura. No extrapolar a snapshot OpenSearch. Documentar pérdida admisible, responsable, evidencia y dependencia.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a retencion.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R820 — [OpenSearch ISM](https://docs.opensearch.org/latest/im-plugin/ism/index/). Lifecycle.
- R821 — [OpenSearch snapshot and restore](https://docs.opensearch.org/latest/tuning-your-cluster/availability-and-recovery/snapshots/snapshot-restore/). Snapshots y recuperación.
