# 44. Proyecto integrador: aprobar mediante evidencias

[Índice del módulo](README.md) · [Código relacionado](codigo/integrador.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de proyecto integrador: aprobar mediante evidencias. **Prerrequisito:** M24-M25 y las secciones anteriores.

Demostrar: evento recogido, identidad conservada, positivo detectado/negativo no, acceso autorizado, pérdida/restore conocidos. Sin cliente real. Ejecutar integrador y regresión; VM propia aprobada opcional para staging.

Por señal: origen, contrato, ventana, positivo, negativo, evidencia, dueño. Simular duplicado/conflicto. PCAP marcador/control, bytes, motor offline si disponible. Wazuh logtest EVE sin conexión externa, agente aula aislado, índice/consulta/ACL dos usuarios/salud. Backup destino diferente y comparación. Medir lag/replay y zonas ciegas.

Entregables diagrama, puertos, datos, presupuesto con supuestos, reglas+diff, pruebas, consulta, evaluación, riesgo y pendientes. No positivo sin campo observado. XML/YAML válido no motor. IPS inline, active response, firewall y captura ajena excluidos. Gate pendiente donde falta evidencia.

Explicar componente para investigar denegación Firmatraza y cambio política RAG, y hechos que no puedes conocer. M27 respuesta/forense usará esta capa de evidencia.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a integrador.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R797 — [Wazuh 4.14 Architecture](https://documentation.wazuh.com/4.14/getting-started/architecture.html). Arquitectura clásica y puertos.
- R804 — [Wazuh 4.14 Testing decoders and rules](https://documentation.wazuh.com/4.14/user-manual/ruleset/testing.html). Logtest y sesiones.
- R821 — [OpenSearch snapshot and restore](https://docs.opensearch.org/latest/tuning-your-cluster/availability-and-recovery/snapshots/snapshot-restore/). Snapshots y recuperación.
- R829 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada con gestión de riesgos.
