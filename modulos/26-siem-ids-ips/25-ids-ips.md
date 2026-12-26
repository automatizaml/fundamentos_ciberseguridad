# 25. IDS, IPS, NIDS y HIDS: función y riesgo

[Índice del módulo](README.md) · [Código relacionado](codigo/ips.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de ids, ips, nids y hids: función y riesgo. **Prerrequisito:** M24-M25 y las secciones anteriores.

IDS detecta/alerta; IPS se sitúa en ruta o mecanismo de actuación que impide tráfico. NIDS observa red, HIDS estados/eventos host. IDS pasivo mediante copia autorizada no controla entrega. IPS inline afecta disponibilidad, latencia y seguridad. Enviar alerta a SIEM no es IPS: respuesta posterior es otra capa.

~~~mermaid
flowchart LR
 U[Cliente] --> F[Proxy o firewall] --> A[Aplicación]
 F -. copia autorizada .-> I[NIDS]
 A --> H[HIDS]
 I --> S[SIEM]
 H --> S
~~~

IDS deja paquete seguir aun si coincide. IPS acción+motor inline determinan destino: alert señal, drop puede eliminar, reject modifica respuesta según protocolo. Fail-open privilegia disponibilidad si falla inspección, potencialmente tráfico sin control; fail-closed privilegia bloqueo sin inspección pero interrumpe. Opciones dependen del producto y tecnología. Sólo marcador alert offline en aula.

VPS Firmatraza: priorizar Wazuh y logs de autorización, NIDS donde visibilidad autorizada. NIC virtual quizá sólo instancia, no VPC; mirroring exige proveedor y privacidad. No capturar terceros. IPS queda tabletop con RTO, fallback y aprobación separada. Función proposal no toca red.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a ips.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R810 — [Suricata 8.0.7 rules format](https://docs.suricata.io/en/suricata-8.0.7/rules/intro.html). Sintaxis firma.
- R811 — [Suricata 8.0.7 CLI](https://docs.suricata.io/en/suricata-8.0.7/command-line-options.html). Configuración, offline y -S.
- R814 — [Suricata 8.0.7 EVE output](https://docs.suricata.io/en/suricata-8.0.7/output/eve/eve-json-output.html). Configuración y community ID.

- R827 — [Suricata IPS concept, 8.0.7](https://docs.suricata.io/en/suricata-8.0.7/ips/ips-concept.html).
