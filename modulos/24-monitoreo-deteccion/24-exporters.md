# Lección 24 — Node exporter, blackbox exporter, cAdvisor y métricas host

[Índice](README.md) · [Anterior](23-cardinalidad.md) · [Siguiente](25-sli-slo.md)

## Desarrollo técnico

Node exporter lee fuentes kernel host y expone CPU, RAM, fs, red y collectors; cAdvisor recursos contenedores; blackbox prueba endpoint desde perspectiva sonda HTTP/TCP/DNS según módulos. Puede ser peligroso si acepta target arbitrario: restringir inventario, params, red y permiso, no publicar. Sonda no prueba seguridad exhaustiva. Acceso /proc,/sys,filesystem,Docker tiene implicancias; mínimo por collector.

CPU rate(node_cpu_seconds_total{mode="idle"}[5m]) por CPU y promedio; 1-idle no idle, no exactamente trabajo útil; iowait/steal relevantes. MemAvailable aproxima disponible, MemFree no incluye cache recuperable. cgroup current/limit y OOM no host. Filesystem disponible/total reservas; excluir pseudofs con inventario; inodes se agotan con bytes libres. proc.py sólo /proc/self/status y process_time_ns/monotonic_ns, no host/cgroups; VmRSS kB→1024 bytes, RSS no PSS, CPU time no elapsed. Test unidades. En staging exporter sin exponer metadata ni permiso amplio; alerta caída exporter aunque métrica desaparezca. Evita query de tasa sobre datos ajenos, sólo config sandbox.

## Práctica y evidencia

- [Laboratorio 20: proc](laboratorios/20-proc.md) · [Código](codigo/proc.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R720, R721, R722, R719 en el [catálogo de fuentes](../../docs/referencias.md).
