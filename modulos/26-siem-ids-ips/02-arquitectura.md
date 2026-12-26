# 02. Pipeline: datos, control y gestión

[Índice del módulo](README.md) · [Código relacionado](codigo/topologia.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de pipeline: datos, control y gestión. **Prerrequisito:** M24 y M25.

El plano de datos transporta eventos; control distribuye reglas, configuración y políticas; gestión permite inscripción de agentes, consultas administrativas y roles. Separarlos evita que colector escritor modifique reglas o lea otros tenants. El manager no es el indexer; el dashboard no es base de datos. Una búsqueda no prueba recepción completa.

~~~mermaid
flowchart LR
 A[API / Nginx / Linux] --> B[Agente]
 S[Suricata EVE] --> B
 B --> C[Manager: análisis]
 C --> D[Transporte]
 D --> E[Indexer]
 E --> F[Dashboard y analista]
 F --> G[Expediente SOC]
 H[Salud independiente] --> G
~~~

En Wazuh 4.14, arquitectura clásica: agente, servidor y análisis, Filebeat envía alertas al indexer, dashboard consulta índice y API. 5.x cambia canal de agente y arquitectura de procesamiento; esta unidad fija fragmentos a 4.14 y distingue current. All-in-one facilita pruebas pero comparte disco, CPU, fallo y credenciales; separar componentes sin cuidar dependencias puede aumentar fallos.

Contrato de borde: origen, destino, finalidad, protocolo/puerto, identidad, ACL, timeout, responsable y métrica. Agente normalmente conecta hacia manager; nunca publicar indexer para facilitar búsqueda. El dashboard es administración, no portal de clientes. Si dashboard cae, ingestión puede continuar; si ingestión cae, dashboard conserva histórico y parece normal. Monitorizar ambos caminos.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a topologia.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R797 — [Wazuh 4.14 Architecture](https://documentation.wazuh.com/4.14/getting-started/architecture.html). Arquitectura clásica y puertos.
- R798 — [Wazuh 4.14 server](https://documentation.wazuh.com/4.14/getting-started/components/wazuh-server.html). Componentes del manager.
- R802 — [Wazuh 4.14 localfile](https://documentation.wazuh.com/4.14/user-manual/reference/ossec-conf/localfile.html). Configuración de recolección.
