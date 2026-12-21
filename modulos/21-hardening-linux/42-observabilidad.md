# 42. Disponibilidad bajo hardening: diagnóstico por capas y métricas

[Índice](README.md) · [Anterior](41-verify-unit.md) · [Siguiente](43-retencion.md)

La seguridad también protege disponibilidad. Un servicio con CPU limitada y cola creciente puede responder tarde aunque systemd muestre active. Un 502 del proxy no identifica por sí mismo la falla: socket sin listener, rechazo por ACL de filesystem, fallo de DNS interno, límite de descriptores, memoria, timeouts diferentes o base de datos no disponible son hipótesis distintas. Observa los límites de cada capa con mediciones independientes.

| Síntoma | Evidencia a contrastar | No concluyas solo de |
|---|---|---|
| HTTP 502 | salud upstream, socket, log de proxy, servicio | código HTTP aislado |
| HTTP 429 | cuota por actor/tenant y tasa | CPU global |
| reinicios | NRestarts, exit status, cgroup memory.events | active |
| latencia | histogramas y percentiles, pool DB, cola | promedio |
| fallas de escritura | errno, permisos, mount, MAC, espacio e inodos | modo chmod |
| SSH fallido | ruta permitida, servicio, socket, fingerprint, auth | ping |
| backup atrasado | edad de última copia restaurable, resultado job | existencia del tar |

Si una API recibe 50 peticiones/s y tarda 200 ms en promedio, bajo régimen estacionario Little sugiere ~10 solicitudes concurrentes (50 × 0,2). Si tarda 2 s son ~100; la cola puede desbordar. El ejemplo explica la diferencia entre limitar tasa, concurrencia y memoria. Preserva capacidad de administración y monitoreo, no maximices aislamiento a costa de un sistema imposible de recuperar. Un alerta útil tiene ventana, umbral, condición de recuperación (histeresis si procede), severidad, runbook, owner y capacidad de distinguir falta de métricas de estado sano.

Módulos 24–26 ampliarán detección y SIEM; aquí el foco es que el estado del host correlacione con el control aplicado. Utiliza timeline para intervalos de un boot; no cruces servidores con un reloj monotónico.

## Práctica y comprobación

Realiza el [laboratorio 33](laboratorios/33-timeline.md) con [código original](codigo/timeline.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R462, R499, R503 en [referencias](../../docs/referencias.md).
