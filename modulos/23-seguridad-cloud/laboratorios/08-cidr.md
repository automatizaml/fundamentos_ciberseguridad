# Laboratorio 08 — cidr

[Índice](../README.md) · [Código](../codigo/cidr.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Mecanismo nativo local más modelo. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

VPC/VCN/VNet: redes virtuales, subredes y dominios de confianza. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [10](../10-topologia.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/cidr.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k CIDR -q
~~~

Salida observada:

~~~text
{'validas': True, 'solapadas': False, 'total_ipv4': 256, 'total_ipv6': 18446744073709551616}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.001s

OK
~~~

## Variaciones y controles

- **test_valid**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_overlap**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_outside**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_family**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_count**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
