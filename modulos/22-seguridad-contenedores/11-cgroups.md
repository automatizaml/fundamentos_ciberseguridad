# 11. Cgroups v2: controladores, jerarquía, CPU, memoria, IO y tareas

[Índice](README.md) · [Anterior](10-userns.md) · [Siguiente](12-capabilities.md)

**Objetivo observable:** explicar el mecanismo y sus límites; calcula 150000/100000=1,5 CPU y reserva 512 MiB; identifica presión de memoria.

Un cgroup agrupa procesos y aplica contabilidad/límites jerárquicos. En v2, cpu.max define cuota y período; por ejemplo 150000 100000 microsegundos representa hasta 1,5 CPU de tiempo por período, no asignación física exclusiva. cpu.weight afecta reparto relativo bajo contención. cpuset limita CPUs elegibles, si está delegado. memory.current es consumo contabilizado; memory.high introduce presión/reclaim según semántica; memory.max impone techo cuyo alcance puede provocar OOM. memory.events ayuda a distinguir presión y kills. pids.max limita tareas; io.max puede acotar IO bajo capacidades y dispositivo soportado. Un límite padre restringe descendientes.

~~~text
host 4096 MiB
  reserva host/proxy 1024 MiB
  api 512 MiB
  worker 1024 MiB
  DB 1024 MiB
  margen nominal 512 MiB
~~~

Ese margen puede no alcanzar para caché, filesystem, kernel, page tables u otras tareas; medir con workloads sintéticos y observar p95, errores, OOM/restarts y fd. Memoria en Docker se configura de forma distinta según versión, flags y Compose; no presupongas que memory reservation=memory.high ni que el motor implementa todos los campos deploy para todas plataformas. Inspecciona configuración efectiva y cgroup runtime. Limitar demasiado PostgreSQL puede afectar caché y query memory. Para Deepquery, acota indexadores y concurrencia de embeddings; un límite CPU no controla llamadas externas o gasto por token.

El módulo 21 profundiza en cgroups y RLIMIT, que opera por proceso con semántica diferente. Este laboratorio sólo calcula presupuestos, y aquí no hay cgroup v2 disponible en la ruta comprobada: no escribe ningún archivo kernel ni mide enforcement. Las pruebas locales confirman aritmética y clasificación, no consumo.

## Consolidación práctica

Realiza el [laboratorio 09](laboratorios/09-cgroup.md) con [código original](codigo/cgroup.py). Prueba período cero, presupuesto negativo y corriente superior a máximo. No cambies cgroups. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R536, R537, R538, en [referencias](../../docs/referencias.md).
