# Glosario técnico

[Índice](README.md)

| Término | Significado operacional |
|---|---|
| SIEM | Capacidad de información y gestión de eventos; ingestión, búsqueda, detección y operación. |
| Wazuh | Plataforma de seguridad con agente, procesamiento, indexer y dashboard; arquitectura cambia por versión. |
| Manager / indexer / dashboard | Análisis y gestión; almacenamiento/búsqueda; UI. |
| Filebeat | Transporte usado en arquitectura clásica Wazuh 4.x; no asumir en otras versiones. |
| Enrollment | Registro de identidad de agente bajo método y versión autorizados. |
| Decoder | Extrae campos; no decide impacto. |
| Logtest | Prueba de lógica de decoders/reglas dentro de sesión; no end-to-end. |
| FIM | Monitor de integridad de ficheros; cambio, no autoría. |
| SCA | Security Configuration Assessment, evaluación de settings según políticas. |
| IDS / IPS | Detección pasiva / prevención con capacidad de afectar tráfico. |
| NIDS / HIDS | Observación de red / host. |
| EVE | Extensible Event Format JSON de Suricata. |
| SID / rev | ID y revisión de firma de Suricata; no rule.id Wazuh. |
| PCAP | Contenedor de paquetes capturados o fabricados offline; evidencia sensible si real. |
| Flow ID / Community ID | ID flujo en contexto de sensor; hash de tupla interoperable si condiciones compatibles. |
| 5-tupla | Origen/destino IP/puerto y protocolo. |
| Threshold / suppression | Control de emisión de alertas; no necesariamente acción IPS. |
| Memcap | Límite memoria de subsistema, puede degradar visibilidad. |
| EPS / PPS | Eventos/s, paquetes/s; no son equivalentes. |
| Backpressure | Reacción al receptor saturado; agranda lag o exige limitación. |
| Replay | Reprocesar entrada; requiere idempotencia y ventana. |
| DLQ | Cola de rechazos, requiere privacidad y política. |
| Shard / replica | Partición índice / copia redundante en otro nodo. |
| Refresh | Visibilidad cercana a tiempo real, no durabilidad por sí sola. |
| Mapping | Tipos y reglas de indexación. |
| Query DSL | Lenguaje de consultas JSON de OpenSearch. |
| ISM / rollover | Gestión ciclo de vida de índices / rotación de destino escritura. |
| DLS / FLS | Seguridad a nivel documento / campo, según plataforma. |
| RPO / RTO | Pérdida admitida / tiempo objetivo de recuperación. |
| Unknown / blind | No hay medida suficiente / se comprobó falta de visibilidad. |
| Gate | Conjunto de verificaciones para pasar a etapa; no aprobación automática. |
