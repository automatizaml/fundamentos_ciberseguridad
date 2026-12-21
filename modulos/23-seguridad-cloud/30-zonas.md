# Lección 30 — Regiones, zonas, datacenters y dominios de fallo independientes

[Índice](README.md) · [Anterior](29-disponibilidad.md) · [Siguiente](31-replicacion.md)

Región agrupa ubicaciones geográficas y servicios; availability zone/domain expresa aislamiento físico/lógico diseñado por proveedor, según definición. No asumir dos VMs en región están en zonas distintas; consulta placement/failure domain y servicios que son zonal/regional/global. Un VPS proveedor puede no exponer AZ formal ni garantías de independencia; requiere contrato/soporte. La condición "dos servidores" no elimina riesgos compartidos de red, hypervisor, consola/identidad, proveedor o desastre regional. Una arquitectura multi-AZ aumenta resiliencia a ciertas fallas, no a todas. Multi-region añade latencia, replicación, costo, complejidad y residencia de datos.

~~~text
zona A: edge/API A     zona B: edge/API B
        |                 |
        +-- DB primaria / réplica --+
        backup/logs en dominio separado
~~~

Para un servicio pequeño con RTO de horas, restore a una segunda VM desde copia externa puede cumplir y ser más simple que active-active. Para RTO de minutos, podría requerir capacidad preparada, health/checkpoint y failover orquestado. Si primaria y réplica tienen misma clave/cuenta comprometida, backup con rol independiente es aún necesario. Sin replicación consistente, réplica puede quedar atrasada. Anota independencia real y fallas correlacionadas (cambio software, credencial o región). Diseño multi-cloud tampoco garantiza independencia si ambos apuntan mismo DNS/IdP/cuenta correo.

Define prueba de pérdida de zona simulada en staging, no apagar VM real: fixture con labels zA/zB, ruta alternativa, checks y volumen de datos acotado. Mide tiempos y decide si SLO/RTO se cumplen. La fórmula parallel sólo es ejemplo bajo independencia; no certificar una topología. No consulta catálogo de regiones ni calcula disponibilidad de Hetzner, OCI u otros.

## Práctica y evidencia

- [Laboratorio 26: disponibilidad](laboratorios/26-disponibilidad.md) · [Código](codigo/disponibilidad.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R672, R673, R674 en el [catálogo de fuentes](../../docs/referencias.md).
