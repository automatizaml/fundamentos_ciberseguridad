# 26. Sensor: TLS, NAT, reverse proxy y contenedores

[Índice del módulo](README.md) · [Código relacionado](codigo/cobertura.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de sensor: tls, nat, reverse proxy y contenedores. **Prerrequisito:** M24-M25 y las secciones anteriores.

Ubicación determina visibilidad. Antes de Nginx TLS: IP, puertos, handshake/metadatos disponibles, no URL/cuerpo cifrado. Tras terminación TLS puede verse tráfico interno si interfaz legítima; si TLS hasta backend no. Unix socket no visible en eth0. Docker bridge/veth/overlay; interfaz errónea produce ceguera/duplicación. NAT cambia tupla; proxy termina y origina nueva conexión.

~~~mermaid
flowchart LR
 C[Cliente TLS] --> P[Nginx] --> B[API]
 P --> L[Log request_id]
 B --> A[Auditoría autorización]
 C -. metadata red .-> S[Sensor autorizado]
 L --> Q[SIEM]
 A --> Q
 S --> Q
~~~

X-Forwarded-For no confiable de cliente directo; cadena de proxies configurados, validar peer. IP pública no identidad (NAT, compartidos). Traffic mirror no necesariamente ambos sentidos/todos paquetes; prueba con fixtures y métricas proveedor.

SaaS: auditoría de autorización aporta más contexto que red cifrada. No introducir descifrado masivo/captura de contenido de clientes para ganar visibilidad. Matriz zona/capa/fuente/hipótesis. Marca qué evento de firma móvil es observable en TLS, proxy, app, DB, host; preservar referencia, no documento.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a cobertura.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R810 — [Suricata 8.0.7 rules format](https://docs.suricata.io/en/suricata-8.0.7/rules/intro.html). Sintaxis firma.
- R813 — [Suricata 8.0.7 EVE format](https://docs.suricata.io/en/suricata-8.0.7/output/eve/eve-json-format.html). Tipos, flow_id.
- R816 — [Suricata 8.0.7 packet capture](https://docs.suricata.io/en/suricata-8.0.7/performance/packet-capture.html). Distribución de flujos.
