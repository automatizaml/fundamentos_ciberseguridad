# Laboratorio 32 — gate

[Índice](../README.md) · [Código](../codigo/gate.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [01](../01-soc.md), [46](../46-integrador.md).

## Comprender

Predicados sobre demos y estados pendientes externos, nunca aprueba por defecto.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/gate.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Gate -q
~~~

Salida observada:

~~~text
{'local': 31, 'total': 64, 'gate': 'PENDIENTE', 'checks': {'workflow': 'PASA_LOCAL', 'priority': 'PASA_LOCAL', 'queue': 'PASA_LOCAL', 'sla': 'PASA_LOCAL', 'coverage': 'PASA_LOCAL', 'sensor': 'PASA_LOCAL', 'process': 'PASA_LOCAL', 'normalize': 'PASA_LOCAL', 'hash': 'PASA_LOCAL', 'baseline': 'PASA_LOCAL', 'hunt': 'PASA_LOCAL', 'correlation': 'PASA_LOCAL', 'group': 'PASA_LOCAL', 'hypothesis': 'PASA_LOCAL', 'ioc': 'PASA_LOCAL', 'tlp': 'PASA_LOCAL', 'cti': 'PASA_LOCAL', 'stix': 'PASA_LOCAL', 'taxii': 'PASA_LOCAL', 'intelstore': 'PASA_LOCAL', 'vuln': 'PASA_LOCAL', 'time': 'PASA_LOCAL', 'evidence': 'PASA_LOCAL', 'decision': 'PASA_LOCAL', 'soar': 'PASA_LOCAL', 'ledger': 'PASA_LOCAL', 'dependencies': 'PASA_LOCAL', 'privacy': 'PASA_LOCAL', 'replay': 'PASA_LOCAL', 'metrics': 'PASA_LOCAL', 'backlog': 'PASA_LOCAL', 'soc_oncall': 'NO_EJECUTADO', 'escalation': 'NO_EJECUTADO', 'dr_case': 'NO_EJECUTADO', 'channel_delivery': 'NO_EJECUTADO', 'policy_access': 'NO_EJECUTADO', 'inventory_real': 'NO_EJECUTADO', 'edr_agent': 'NO_EJECUTADO', 'process_telemetry': 'NO_EJECUTADO', 'network_telemetry': 'NO_EJECUTADO', 'tamper_protection': 'NO_EJECUTADO', 'platform_isolation': 'NO_EJECUTADO', 'policy_rollback': 'NO_EJECUTADO', 'xdr_incident': 'NO_EJECUTADO', 'hunting_kql': 'NO_EJECUTADO', 'osquery': 'NO_EJECUTADO', 'sysmon': 'NO_EJECUTADO', 'wazuh_sensor': 'NO_EJECUTADO', 'yara_engine': 'NO_EJECUTADO', 'sigma_backend': 'NO_EJECUTADO', 'stix_validator': 'NO_EJECUTADO', 'taxii_endpoint': 'NO_EJECUTADO', 'misp': 'NO_EJECUTADO', 'opencti': 'NO_EJECUTADO', 'feed_kev': 'NO_EJECUTADO', 'feed_epss': 'NO_EJECUTADO', 'tlp_real': 'NO_EJECUTADO', 'sharing_contract': 'NO_EJECUTADO', 'endpoint_evidence': 'NO_EJECUTADO', 'evidence_chain': 'NO_EJECUTADO', 'tenant_scope': 'NO_EJECUTADO', 'response_approval': 'NO_EJECUTADO', 'soar_engine': 'NO_EJECUTADO', 'restore_test': 'NO_EJECUTADO'}}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.015s

OK
~~~

## Variación propia

Identifica cinco resultados locales y pendientes asociados, no cambia estados sin evidencia.

Métodos ejecutados: test_local, test_total, test_pending, test_no_claim, test_all_local. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
