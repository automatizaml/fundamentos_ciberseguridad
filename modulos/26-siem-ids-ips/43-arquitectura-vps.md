# 43. Arquitectura recomendada independiente y privada

[Índice del módulo](README.md) · [Código relacionado](codigo/capacidad.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de arquitectura recomendada independiente y privada. **Prerrequisito:** M24-M25 y las secciones anteriores.

Propuesta: SIEM central dedicado al piloto, separado de VPS de Firmatraza, Deepquery y Odoo. Agentes red privada/VPN administrada, ACL, identidad. Operador dashboard por red admin, indexer no público. Suricata offline y luego sensor autorizado gateway/interfaz comprobada; sin mirror no vista completa.

~~~mermaid
flowchart TB
 A[VPS Firmatraza] --> P[Red privada autenticada]
 B[VPS Deepquery] --> P
 C[VPS ERP] --> P
 S[IDS autorizado] --> P
 P --> M[Manager]
 M --> I[Indexer]
 I --> D[Dashboard acceso admin]
 I --> R[Backup separado]
 H[Health independiente] --> O[Operador]
~~~

Fases: inventario/preguntas/presupuesto; VM sin clientes, versiones; piloto VPS staging y medición; otro servicio con aislamiento; IDS offline a sensor autorizado; continuidad/tuning; expansión aprobada. Evitar instalar central en VPS app pequeño por comodidad. Quickstart+fórmulas+medición.

Redes lógicas: app pública ingress requerido, administración VPN, agente-manager, backend interno. ACL/TLS específicos, no mapear 9200/55000 Internet. Rotación y backup; all-in-one no tolera fallo completo. Cluster requiere recursos, quorum según producto, réplicas y test.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a capacidad.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R797 — [Wazuh 4.14 Architecture](https://documentation.wazuh.com/4.14/getting-started/architecture.html). Arquitectura clásica y puertos.
- R799 — [Wazuh 4.14 Quickstart](https://documentation.wazuh.com/4.14/quickstart.html). Estimaciones por agentes y guía.
- R816 — [Suricata 8.0.7 packet capture](https://docs.suricata.io/en/suricata-8.0.7/performance/packet-capture.html). Distribución de flujos.
- R821 — [OpenSearch snapshot and restore](https://docs.opensearch.org/latest/tuning-your-cluster/availability-and-recovery/snapshots/snapshot-restore/). Snapshots y recuperación.
