# Lección 13 — Segmentación de servicios, red administrativa y Zero Trust

[Índice](README.md) · [Anterior](12-firewall.md) · [Siguiente](14-privados.md)

Zero Trust parte de que ubicación de red no debe conferir confianza implícita; autentica y autoriza acceso a recurso según identidad/contexto, limita privilegios y monitorea. No significa eliminar firewall, sino combinar segmentación con controles de identidad, dispositivo, sesión y aplicación. Red administrativa debe distinguirse de datos y entrada comercial. Si un salto permite gestionar todas VMs, se convierte en activo sensible; minimiza acceso, patch y registro, ruta de emergencia. No asumir VPN=full access. El acceso a red corporativa debe acordarse con TI; no eludir bloqueos.

~~~text
Internet -> edge:443 -> API:8080 -> DB:5432
                            -> object:443
worker ---------------------------> vector:6333
admin -> bastion:22 -> API:22
~~~

El grafo de flujos modela siete necesidades exactas y compara observación contra esperado: si aparece Internet->DB:5432 hay sobran; si falta API->DB hay faltan. No detecta host real. En producción registra origen (identidad/SG/CIDR), destino, protocolo, puerto, dirección, fuente de política, necesidad y fecha. Verifica que app multi-homed no se convierte en proxy no previsto; un rol de servicio puede hacer funciones legítimas en red pero no debe poder leer datos de otros tenants. TLS y autorización deben existir incluso en red privada si riesgo lo requiere.

Para Firmatraza, proxy no necesita conectarse DB ni recibir secreto de firma, worker puede acceder cola/documento acotado. Para Deepquery, indexador y retriever separan datos y egress; no publicar Qdrant/Redis. Para Odoo, proxy y Odoo web, DB en red privada, admin por ruta restringida. Si todo corre en VPS single-node, segmentación reduce exposición pero comparte kernel/control; riesgo de host completo persiste.

## Práctica y evidencia

- [Laboratorio 11: flujos](laboratorios/11-flujos.md) · [Código](codigo/flujos.py)
- [Laboratorio 10: firewall](laboratorios/10-firewall.md) · [Código](codigo/firewall.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R602, R624, R627 en el [catálogo de fuentes](../../docs/referencias.md).
