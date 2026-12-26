# 14. Wazuh: componentes, versiones y puertos

[Índice del módulo](README.md) · [Código relacionado](codigo/topologia.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de wazuh: componentes, versiones y puertos. **Prerrequisito:** M24-M25 y las secciones anteriores.

Wazuh integra seguridad endpoint, análisis logs, inventario, vulnerabilidades y SCA. En 4.14 agente recoge/manager analiza y aplica reglas, Filebeat clásico envía alertas a indexer, dashboard consulta indexer/API. Agente no va directamente a indexer. Versión 5.x cambia agente HTTPS y arquitectura; no mezclar.

4.x, defaults (configurables): 1514/TCP eventos (TCP por defecto), 1515/TCP enrollment, 1516/TCP manager cluster, 55000/TCP API, 9200/TCP indexer, 9300–9400/TCP cluster indexer, 443/TCP dashboard. 5.x current documenta 1517/TCP HTTPS agente/enrollment, legacy 4.x según config. Ver compatibilidad/precios/soporte de rama desplegada; ejercicios 4.14 no recomiendan versión antigua.

En VM all-in-one, agente sólo llega a ingestión/enrollment en red privada. Operador llega dashboard por acceso admin. Indexer y API no públicos. Cluster innecesario piloto. Certificados CA y hostname adecuados, reloj correcto; no deshabilitar TLS. Si 1514 permitido pero enrollment no, agente registrado puede comunicar y nuevo fallar. Si enlace indexer cae, manager puede analizar pero dashboard no mostrar. Guía matriz de red y pruebas por etapa.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a topologia.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R797 — [Wazuh 4.14 Architecture](https://documentation.wazuh.com/4.14/getting-started/architecture.html). Arquitectura clásica y puertos.
- R798 — [Wazuh 4.14 server](https://documentation.wazuh.com/4.14/getting-started/components/wazuh-server.html). Componentes del manager.
- R799 — [Wazuh 4.14 Quickstart](https://documentation.wazuh.com/4.14/quickstart.html). Estimaciones por agentes y guía.
- R800 — [Wazuh current architecture](https://documentation.wazuh.com/current/getting-started/architecture.html). Rama current 5.x consultada; diferencias con 4.x.
