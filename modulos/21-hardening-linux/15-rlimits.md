# 15. RLIMIT, descriptores, recursos por proceso y disponibilidad

[Índice](README.md) · [Anterior](14-namespaces.md) · [Siguiente](16-mounts.md)

### Recurso local vs agregado

RLIMIT_NOFILE define límite de número de descriptors que proceso puede abrir (semántica exacta en getrlimit); socket, archivo, pipe y eventfd consumen fd. Soft limit es aplicado, hard ceiling controla elevar soft según autoridad. Otros limits CPU, fsize, core, nproc y as dependen de kernel/UID/sistema. No confundir RLIMIT_NPROC con cgroup TasksMax ni asumir igual para root o UID. ulimit en shell no refleja automáticamente unidad systemd lanzada por manager; LimitNOFILE etc dependen de unit/defaults. Alterar valores demasiado altos no crea capacidad física; agotamiento puede afectar todo el host (memoria, file table, pids).

El laboratorio límites.py crea hijo, lee soft/hard RLIMIT_NOFILE y reduce soft a min(actual,32), verifica after<=32, hard igual y aplicado. No abre miles de fds, no cambia shell, no pretende probar fallo de producción. Cubre mecanismo real de kernel sin carga masiva. Para diagnosticar servicio real, usa métricas de fd abiertos de pid propio y límites efectivos con permiso, mira EMFILE/ENFILE como objetos distintos (por proceso vs sistema). No publicar rutas y sockets sensibles. Aumentar límite sólo luego de identificar leak, pool, keepalive, concurrencia y presupuesto.

### Caso FastAPI

Cada petición puede usar socket y conexiones a DB/Redis. Un pool bien acotado protege DB y API. 100 concurrentes no implican 100 workers, ni sólo 100 fds; proxy, TLS, logs, event loop, mounts y conexiones internas consumen adicionales. Planifica máximo de recursos por proceso cgroup, rate limit y cola. Si se sube LimitNOFILE sin corregir fuga, se retrasa error y se desplaza riesgo. Prueba user service bajo límites apropiados en staging, no simular agotamiento en producción. Monitorizar media/p95/pico, errores, restart y fallback. No confundir RLIMIT de hijo con hardening efectivo de systemd.

**Pregunta:** ¿ulimit -n de tu sesión SSH define fds de un servicio systemd del sistema? No, manager y unit establecen entorno/límites de proceso lanzado.

## Práctica y comprobación

Realiza el [laboratorio 14](laboratorios/14-limites.md) con [código original](codigo/limites.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R463, R461, R462 en [referencias](../../docs/referencias.md).
