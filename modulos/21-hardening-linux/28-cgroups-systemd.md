# 28. Cgroups v2 y resource control mediante systemd

[Índice](README.md) · [Anterior](27-systemd-restart.md) · [Siguiente](29-timers.md)

### Dimensionar servicios entre sí

systemd organiza unidades y slices en jerarquías cgroup. En v2, controladores delegados limitan/supervisan grupos; propiedad de controladores y permisos determinan lo que puede ajustarse. CPUQuota expresa cota de tiempo de CPU agregado (100% equivale aproximadamente un CPU de tiempo, según periodo y runtime), CPUWeight reparto relativo bajo contención. MemoryHigh presión/reclaim y MemoryMax hard limit con OOM behavior según kernel; TasksMax tareas; IOWeight/IO limits según dispositivo. MemorySwapMax, OOMPolicy y otras directivas dependen de versión. No copiar límites de servidor pequeño a uno de DB sin benchmark. Si app tiene subprocesos/hilos, límite cubre cgroup, no sólo proceso principal. LimitNOFILE per-process no es TasksMax.

### Ejemplo de presupuesto

VPS 8 GiB RAM; reserva kernel/servicios 2 GiB, DB 3 GiB, API 1.5, worker 1, margen 0.5. Es un presupuesto de planificación, no config universal: picos, cache filesystem y memoria compartida requieren medir; overcommit/pressure y swap, latencia e IO. Una carga documento PDF puede consumir más memoria que solicitud API, aislarla en worker y cola acotada. DB prioriza continuidad/latencia. No intentar probar OOM del host: staging VM con tareas pequeñas y límites del servicio. Si worker supera presupuesto, cancelar trabajo o marcar cuarentena, no reiniciar automáticamente con mismo job sin idempotencia.

```mermaid
flowchart LR
 H[VPS presupuesto] --> D[DB: perfil]
 H --> A[API: perfil]
 H --> W[Worker: perfil]
 H --> M[Margen y SO]
```

Cgroups_modelo.py utiliza créditos abstractos y reserva anterior a ejecución; no cgroup real, no escribe controladores. Linux rlimit hijo sí observado en otro lab. En staging consulta propiedades exactas de servicio y cgroup, prueba límites con cargas propias acotadas, eventos OOM y recuperación, protección de tenants y vecinos. Revisa persistencia de config y efectiva tras restart. El módulo 22 explicará Docker y relación con cgroups.

**Pregunta:** CPUWeight mayor no garantiza CPU reservada si no hay contención o cuota. Define objetivo: reparto, límite, latencia o aislamiento de recurso.

## Práctica y comprobación

Realiza el [laboratorio 13](laboratorios/13-cgroups_modelo.md) con [código original](codigo/cgroups_modelo.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R461, R462, R486 en [referencias](../../docs/referencias.md).
