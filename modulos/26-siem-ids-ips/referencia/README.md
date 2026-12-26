# Configuraciones de referencia — no desplegadas

[Índice](../README.md). Referencia **versionada**: Wazuh 4.14 y Suricata 8.0.7, no recomendación de usar versiones antiguas. Para instalación nueva elegir una rama mantenida, revisar avisos, matriz de compatibilidad y migración. La documentación current de Wazuh consultada ya describe 5.x; no intercambiar rutas/puertos/arquitecturas de las ramas. Véase R797–R834.

| Artefacto | Función | Verificación local |
|---|---|---|
| [wazuh-local-rules.xml](wazuh-local-rules.xml) | Regla atómica, correlación, integración alerta EVE | XML bien formado, IDs propios únicos |
| [wazuh-agent-localfile.xml](wazuh-agent-localfile.xml) | Recoger dos JSONL de aula | XML, no logcollector |
| [wazuh-fim.xml](wazuh-fim.xml) | FIM sobre directorio descartable | XML, no syscheck |
| [suricata-lab.rules](suricata-lab.rules) | Regla UDP de marcador | Marcador comparado en PCAP, no motor |
| [suricata-eve-fragment.yaml](suricata-eve-fragment.yaml) | Salidas EVE mínimas | YAML, no configuración completa |
| [index-template.json](index-template.json) | Tipos estrictos para índice propio | JSON, no cluster |
| [query-denied.json](query-denied.json) | Búsqueda y agregación temporal en sandbox | JSON, no Query DSL nativo |
| [query-health.json](query-health.json) | Último timestamp recibido por sensor | JSON, no cluster |
| [roles-matriz.json](roles-matriz.json) | Contrato de autorización de aula | JSON, no configuración DLS |

La política de retención, el aprovisionamiento y la conectividad se diseñan y prueban en las guías de laboratorios. Nunca pegar archivos fragmentarios encima de los del producto. En VM nueva controlada: respaldar, comparar, validar sintaxis con versión instalada, probar evento positivo y negativo, comprobar salud, y revertir al snapshot si aparece impacto. No enviar payload, paquetes, secretos ni datos personales. El análisis de XML/YAML y el parser de PCAP no demuestran que Wazuh o Suricata acepten una configuración.
