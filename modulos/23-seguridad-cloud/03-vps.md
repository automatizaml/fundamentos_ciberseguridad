# Lección 03 — Evaluar VPS y proveedores: dominios de fallo, soporte y capacidad

[Índice](README.md) · [Anterior](02-planos.md) · [Siguiente](04-organizacion.md)

Elige arquitectura según requisitos, no sólo vCPU, NVMe y tarifa. Un VPS de CPU compartida puede experimentar contención; uno con recursos dedicados mejora predictibilidad pero no garantiza HA ni separación física de otra VM. Un servidor dedicado limita co-residencia según contrato pero mantiene dependencias de red, energía, proveedor/cuenta y operación. Evalúa soporte y ciclo de vida, consola fuera de banda, exportación de backups, restauración, protección DDoS, red privada, IPv4/v6, firewall del proveedor, IAM/MFA, logs de cambios, snapshots y opciones de ubicación. Verifica cada aspecto en documentación y contrato de la oferta y mediante piloto.

| Requisito | Pregunta verificable |
|---|---|
| disponibilidad | ¿Qué dominio físico y SLA cubre? ¿Cómo se mide? |
| recuperación | ¿Puedo restaurar a otra VM/cuenta? ¿Quién custodia claves? |
| datos | ¿Dónde se almacenan datos, réplicas, backup, logs y soporte? |
| seguridad | ¿Qué identidades pueden apagar/modificar discos/reglas? |
| salida | ¿Cómo exporto datos y reconstruyo sin depender de recurso específico? |

Para aplicaciones pequeñas, un VPS con Ubuntu+Compose puede ser suficiente si el objetivo acepta falla de un solo host y existe restauración ensayada. El siguiente salto puede ser segundo VPS para backups aislados o separación de parsing y DB; disponibilidad estricta requiere analizar replicación, quorum y dependencias comunes, no sólo duplicar máquinas. Para latencia usuario final mide p50/p95/p99 de HTTPS y DB interna; no uses ping como métrica única. CPU y RAM de un índice vectorial dependen del volumen y tipo de búsqueda; pide evidencia de carga real autorizada. Los precios, región y características de proveedores cambian; este módulo no ofrece cotizaciones ni garantiza servicios de un proveedor concreto.

## Práctica y evidencia

- [Laboratorio 01: responsabilidad](laboratorios/01-responsabilidad.md) · [Código](codigo/responsabilidad.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R598, R601, R603 en el [catálogo de fuentes](../../docs/referencias.md).
