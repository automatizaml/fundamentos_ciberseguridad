# Configuraciones de referencia (NO ejecutadas con los servicios)

[Índice](../README.md) · [Criterios de staging](../anexos/E-staging.md).

No hay Docker/Compose, Prometheus/promtool, Alertmanager/amtool, Grafana, Loki/logcli, Alloy, OTel Collector, Wazuh, Suricata ni Zeek en el entorno verificado. Los fragmentos no son un stack de producción ni se validó sintaxis específica del motor. Únicamente se comprueba parsing YAML/JSON/XML local y vínculos según anexo A; esto no prueba gramática ni compatibilidad de aplicación. En entorno aislado propio y aprobado, sin red externa ni datos reales, usar versiones previamente disponibles, revisar el directorio/contexto y no instalar automáticamente ni publicar puertos.

| Artefacto | Propósito | Oráculo pendiente |
|---|---|---|
| [Prometheus](prometheus/prometheus.yml) | target 127.0.0.1:18080, env lab | up y serie de muestra; no hay target arrancado |
| [Rules](prometheus/rules.yml) | rate, down, absent y ratio | promtool check rules; test resets/volumen |
| [Tests](prometheus/rules-test.yml) | borde for y ausencia | promtool test rules |
| [Alertmanager](prometheus/alertmanager.yml) | receiver sin entrega, grouping | amtool check-config; no receptor real |
| [Dashboard](grafana/dashboard.json) | cuatro paneles con UID AULA_PROM | importación y datasource propio; no acceso anónimo |
| [Loki](loki/config.yml) | filesystem, loopback, auth desactivada sólo aula | validar config y query sobre datos sintéticos; no exposición |
| [Alloy](loki/config.alloy) | archivo creado desde fixture; no label IDs | alloy validate y canario |
| [OTel Collector](otel/collector.yml) | OTLP loopback y debug básico | validar distribución, no datos reales |
| [Sigma](sigma/aula.yml) | regla expresiva sobre fuente aula | conversión backend y tests de campo |
| [Wazuh](wazuh/rules-aula.xml) | regla JSON de aula | revisar ID libre, parser, logtest aislado |

Protocolo propuesto: copiar sólo archivos necesarios a VM desechable; para Prometheus ejecutar preflight desde carpeta prometheus y sin procesos activos. En scripts de referencia, sus direcciones loopback son únicamente placeholders de laboratorio y no se lanzan servicios. Si se desea posteriormente probar scrape, diseñar productor mínimo de fixture, autenticación, límites y aprobación; no improvisar publicación. Config Loki sin auth se limita a un proceso local descartable y requiere auth externa antes de cualquier uso multiusuario. Config OTLP debug sólo trazas sintéticas. No ejecutar Wazuh Active Response; regla orientativa, verificar compatibilidad y colisión de ID en config propia descartable. No usar datos del host, tokens o cuentas de usuarios.

~~~bash
promtool check config prometheus.yml
promtool check rules rules.yml
promtool test rules rules-test.yml
amtool check-config alertmanager.yml
~~~
Esperado (no observado): validación exitosa y pruebas borde for; un error exige corregir local y retestar. A nivel de motor, agregar prueba ratio con datos y reset, zero-volume, label mismatch, no-data. Las pruebas de código Python son diferentes. Para Alloy y Loki, revisar flags de la versión antes de validar, no arrancar desde proyecto existente. No se crea canal real de alertas.
