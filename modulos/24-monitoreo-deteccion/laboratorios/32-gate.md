# Laboratorio 32 — gate

[Índice](../README.md) · [Código](../codigo/gate.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Modelo didáctico local. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [01](../01-observabilidad.md), [46](../46-implementacion.md), [48](../48-integrador.md).

## Comprender el programa

Predicados de 31 demos y 32 pendientes externos; no convierte pending en pass.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/gate.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Gate -q
~~~

Salida observada:

~~~text
{'local': 31, 'total': 63, 'checks': {'evento': 'PASA_LOCAL', 'reloj': 'PASA_LOCAL', 'syslog': 'PASA_LOCAL', 'redaccion': 'PASA_LOCAL', 'rotacion': 'PASA_LOCAL', 'spool': 'PASA_LOCAL', 'dedup': 'PASA_LOCAL', 'integridad': 'PASA_LOCAL', 'fim': 'PASA_LOCAL', 'nginx': 'PASA_LOCAL', 'db': 'PASA_LOCAL', 'windows': 'PASA_LOCAL', 'proc': 'PASA_LOCAL', 'counter': 'PASA_LOCAL', 'histograma': 'PASA_LOCAL', 'exposicion': 'PASA_LOCAL', 'cardinalidad': 'PASA_LOCAL', 'slo': 'PASA_LOCAL', 'alerta': 'PASA_LOCAL', 'agrupacion': 'PASA_LOCAL', 'ventana': 'PASA_LOCAL', 'consulta': 'PASA_LOCAL', 'trazas': 'PASA_LOCAL', 'auth': 'PASA_LOCAL', 'sigma': 'PASA_LOCAL', 'flujo': 'PASA_LOCAL', 'calidad': 'PASA_LOCAL', 'capacidad': 'PASA_LOCAL', 'watchdog': 'PASA_LOCAL', 'evaluacion': 'PASA_LOCAL', 'pipeline': 'PASA_LOCAL', 'clock_sync': 'NO_EJECUTADO', 'journald': 'NO_EJECUTADO', 'rsyslog_tls': 'NO_EJECUTADO', 'auditd': 'NO_EJECUTADO', 'windows_events': 'NO_EJECUTADO', 'docker_logs': 'NO_EJECUTADO', 'nginx_real': 'NO_EJECUTADO', 'postgres_real': 'NO_EJECUTADO', 'agent_buffer': 'NO_EJECUTADO', 'prometheus_scrape': 'NO_EJECUTADO', 'promql_engine': 'NO_EJECUTADO', 'prometheus_rules': 'NO_EJECUTADO', 'exporter_node': 'NO_EJECUTADO', 'exporter_blackbox': 'NO_EJECUTADO', 'alertmanager': 'NO_EJECUTADO', 'grafana': 'NO_EJECUTADO', 'loki': 'NO_EJECUTADO', 'alloy': 'NO_EJECUTADO', 'otel': 'NO_EJECUTADO', 'tempo': 'NO_EJECUTADO', 'wazuh': 'NO_EJECUTADO', 'sigma_backend': 'NO_EJECUTADO', 'ids_network': 'NO_EJECUTADO', 'multi_tenant_auth': 'NO_EJECUTADO', 'retention': 'NO_EJECUTADO', 'log_integrity': 'NO_EJECUTADO', 'backup_restore': 'NO_EJECUTADO', 'tls_delivery': 'NO_EJECUTADO', 'notification': 'NO_EJECUTADO', 'end_to_end': 'NO_EJECUTADO', 'cost_capacity': 'NO_EJECUTADO', 'incident_drill': 'NO_EJECUTADO'}, 'gate': 'PENDIENTE'}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.019s

OK
~~~

## Variación propia

Identifica control con evidencia real local y uno modelo. Añade evidencia staging sólo tras prueba autorizada.

Métodos ejecutados: test_local, test_total, test_pending, test_no_claim, test_all_local. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
