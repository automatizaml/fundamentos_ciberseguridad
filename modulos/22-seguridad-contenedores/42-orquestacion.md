# 42. Compose, Swarm, Kubernetes y políticas de admisión

[Índice](README.md) · [Anterior](41-rollout.md) · [Siguiente](43-firmatraza.md)

**Objetivo observable:** explicar el mecanismo y sus límites; explica decisión de frontera según kernel y confianza, capacidad y dispositivos.

Compose es práctico para desplegar varios servicios de un proyecto normalmente en un Engine; las referencias de deploy tienen soporte según plataforma. Kubernetes gestiona Pods, controllers, reconciliación, service networking, secrets/config, políticas y admission; Swarm tiene modelo orquestado propio. Un Pod puede agrupar contenedores que comparten red y volúmenes según configuración; no equivale exactamente a un único contenedor. Kubernetes Pod Security Standards define tres perfiles (privileged, baseline y restricted); admission aplica según mecanismo/release y configuración de namespace. NetworkPolicy depende de implementación de red; declarar policy sin plugin capaz no impone filtro. RBAC de API cluster y permisos de workload se combinan.

Para un VPS pequeño, Compose acotado puede ser suficiente si se dispone de backup, actualización, automatización y operación. Migrar a Kubernetes no mejora automáticamente seguridad: agrega API de control, etcd/config, admission, identidades, CNI/CSI, nodos, control plane y costo operativo. Evalúa necesidades de escalabilidad, alta disponibilidad real, equipo, madurez y presupuesto. Si necesitas aislamiento de kernels entre clientes no confiables, múltiples namespaces de Kubernetes no equivalen a VM separada. Una single-node cluster tampoco protege ante falla de host.

| Aspecto | Compose en VM | Kubernetes multi-node |
|---|---|---|
| Control plane | Engine y config del proyecto | API, controllers y scheduler |
| Identidad | host/daemon/servicios | RBAC, service accounts, workload |
| Red y políticas | redes Docker y controles host | CNI, Services, NetworkPolicy |
| Release | procedimiento explícito | controllers/rollout + admisión |
| Riesgo común | daemon/host | control plane/nodos/config |

No se configura cluster ni Swarm; este capítulo introduce fronteras de decisión, no guía completa. El modelo decide necesidad de VM, no prescribe orquestador. El módulo 23 tratará cloud y responsabilidad compartida.

## Consolidación práctica

Realiza el [laboratorio 01](laboratorios/01-virtualizacion.md) con [código original](codigo/virtualizacion.py). Caso sin capacidad para workload no confiable devuelve REVISAR_CAPACIDAD; no confiar automáticamente en contenedor. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R546, R595, R596, en [referencias](../../docs/referencias.md).
