# 22. Inventario, SCA y vulnerabilidades

[Índice del módulo](README.md) · [Código relacionado](codigo/controles.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de inventario, sca y vulnerabilidades. **Prerrequisito:** M24-M25 y las secciones anteriores.

Syscollector inventaría sistema/paquetes. SCA evalúa condiciones; una setting no garantiza configuración efectiva. Vulnerability detection compara inventario con datos CVE y lógica del producto: versión, distribución/backport, arquitectura, configuración y alcance. Vulnerabilidad no demuestra compromiso.

Observación requiere tiempo, asset_id, versión política y origen. Snapshot ayer puede ser obsoleto. Pass sin expectativa no dice nada. Agente ausente no implica parcheado; modelo PASS,FAIL,UNKNOWN. No convertir desconocido a true/false. Impacto de cambio necesita retest.

Ubuntu Docker: inventario host no paquetes dentro de imagen; SBOM/admisión M22 y reconciliar runtime. Odoo plugin actualizado no prueba imagen reconstruida/deploy. SCA SSH exige configuración efectiva, no sólo línea; M21. No escanear clientes reales.

20 controles,15 PASS,3 FAIL,2 UNKNOWN. PASS/20=75%, cobertura=18/20=90%, entre observados=83,3%. Mostrar desconocidos. Modelo no acredita CIS ni cumplimiento. Diseña consulta de inventario con último timestamp y dueño.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a controles.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R808 — [Wazuh 4.14 SCA](https://documentation.wazuh.com/4.14/user-manual/capabilities/sec-config-assessment/index.html). Configuración.
- R809 — [Wazuh 4.14 vulnerability detection](https://documentation.wazuh.com/4.14/user-manual/capabilities/vulnerability-detection/index.html). Inventario y vulnerabilidad.
