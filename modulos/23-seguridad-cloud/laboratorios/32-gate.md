# Laboratorio 32 — gate

[Índice](../README.md) · [Código](../codigo/gate.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Modelo didáctico local. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

Expediente final: arquitectura, IAM, red, secretos, DR y gate. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [46](../46-integrador.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/gate.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k Gate -q
~~~

Salida observada:

~~~text
{'local': 31, 'total': 57, 'checks': {'responsabilidad': 'PASA_LOCAL', 'inventario': 'PASA_LOCAL', 'guardrails': 'PASA_LOCAL', 'iam': 'PASA_LOCAL', 'delegacion': 'PASA_LOCAL', 'federacion': 'PASA_LOCAL', 'admin': 'PASA_LOCAL', 'cidr': 'PASA_LOCAL', 'rutas': 'PASA_LOCAL', 'firewall': 'PASA_LOCAL', 'flujos': 'PASA_LOCAL', 'metadata': 'PASA_LOCAL', 'egreso': 'PASA_LOCAL', 'objeto': 'PASA_LOCAL', 'enlace': 'PASA_LOCAL', 'sobre': 'PASA_LOCAL', 'llaves': 'PASA_LOCAL', 'rotacion': 'PASA_LOCAL', 'retencion': 'PASA_LOCAL', 'datos': 'PASA_LOCAL', 'audit': 'PASA_LOCAL', 'postura': 'PASA_LOCAL', 'plan': 'PASA_LOCAL', 'drift': 'PASA_LOCAL', 'state': 'PASA_LOCAL', 'disponibilidad': 'PASA_LOCAL', 'failover': 'PASA_LOCAL', 'continuidad': 'PASA_LOCAL', 'restore': 'PASA_LOCAL', 'presupuesto': 'PASA_LOCAL', 'incidente': 'PASA_LOCAL', 'cuenta': 'NO_EJECUTADO', 'cloud_iam': 'NO_EJECUTADO', 'federation_sts': 'NO_EJECUTADO', 'mfa_real': 'NO_EJECUTADO', 'org_policy': 'NO_EJECUTADO', 'role_instance': 'NO_EJECUTADO', 'provider_firewall': 'NO_EJECUTADO', 'route_actual': 'NO_EJECUTADO', 'private_endpoint': 'NO_EJECUTADO', 'vpn_actual': 'NO_EJECUTADO', 'metadata_actual': 'NO_EJECUTADO', 'object_storage': 'NO_EJECUTADO', 'signed_url': 'NO_EJECUTADO', 'kms_actual': 'NO_EJECUTADO', 'secret_store': 'NO_EJECUTADO', 'object_lock': 'NO_EJECUTADO', 'data_residency': 'NO_EJECUTADO', 'cloud_audit': 'NO_EJECUTADO', 'cspm': 'NO_EJECUTADO', 'terraform_cli': 'NO_EJECUTADO', 'remote_state': 'NO_EJECUTADO', 'multi_az': 'NO_EJECUTADO', 'dr_restore': 'NO_EJECUTADO', 'failover_real': 'NO_EJECUTADO', 'incident_real': 'NO_EJECUTADO', 'costos_reales': 'NO_EJECUTADO'}, 'gate': 'PENDIENTE'}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 4 tests in 0.006s

OK
~~~

## Variaciones y controles

- **test_local**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_total**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_pending**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_real**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
