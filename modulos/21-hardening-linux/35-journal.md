# 35. Journal de systemd: eventos estructurados, consultas y privacidad

[Índice](README.md) · [Anterior](34-parches.md) · [Siguiente](36-audit.md)

## Qué contiene realmente un evento

El journal no es un archivo de texto tradicional: recibe mensajes del kernel, del transporte syslog, de stdout/stderr de unidades y de clientes nativos. Cada entrada puede tener campos de aplicación y campos que journald incorpora a partir del contexto del proceso. `MESSAGE` es contenido libre, potencialmente sensible y no confiable; `_SYSTEMD_UNIT`, `_PID`, `_UID`, `_BOOT_ID` y las marcas de tiempo permiten contextualizarlo. No atribuyas a un usuario final una acción simplemente porque el proceso que registró la línea tiene determinado UID. En una API multitenant el proceso comparte UID y puede recibir miles de actores finales. El identificador de solicitud y la identidad de aplicación deben permitir correlacionar sin volcar contenidos.

Los niveles syslog van de 0 (emergencia) a 7 (debug); menor número significa mayor gravedad. Un error no prueba un incidente; un acceso indebido puede dejar un evento informativo. Define por unidad qué resultados, volumen y latencia son esperables. Una consulta con filtro de unidad y período reduce ruido y exposición; una consulta por prioridad puede omitir eventos relevantes. La búsqueda textual de «error» tampoco es equivalente a PRIORITY=3.

| Campo | Uso | Límite |
|---|---|---|
| `_SYSTEMD_UNIT` | Acotar al servicio | No identifica el tenant |
| `__REALTIME_TIMESTAMP` | Ordenación UTC aproximada (microsegundos) | Ajustes del reloj |
| `__MONOTONIC_TIMESTAMP` | Intervalos en un mismo arranque | No comparable entre boots |
| `_BOOT_ID` | Separar arranques | No equivale a ID de incidente |
| `PRIORITY` | Clasificar gravedad declarada | No expresa impacto de negocio |
| `MESSAGE` | Evidencia contextual necesaria | Puede contener secretos; minimizar |

La política de almacenamiento distingue volátil (habitualmente en /run) y persistente (habitualmente /var/log/journal). `Storage=auto` depende del entorno; no presupongas persistencia. La cuota del journal y rate limiting son mecanismos de disponibilidad, no garantía de conservación. Si el sistema descarta registros por límite o si se llena el disco, una ventana sin eventos no demuestra ausencia de actividad.

## Ejemplo de investigación

Durante 15 minutos Firmatraza reporta 502. Nginx podría estar sano y el backend reiniciándose. Primero define la ventana UTC y el servicio, luego compara error de aplicación, evento de restart del manager, memoria del cgroup y endpoint HTTP. Si no dispones de logs de una capa, marca esa limitación. No exportes el journal completo. En staging utiliza filtros de unidad/tiempo y permisos explícitos. El modelo de código proyecta unidad, prioridad y epoch, excluye MESSAGE y descarta valores inválidos; la salida preserva solamente datos necesarios para un recuento. No conecta a journald.

## Práctica y comprobación

Realiza el [laboratorio 31](laboratorios/31-journal.md) con [código original](codigo/journal.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R498, R499, R502 en [referencias](../../docs/referencias.md).
