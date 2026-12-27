# 06 · Dimensionamiento VPS y límites medibles

Dimensionar sobre demanda y comportamiento, no sobre número de usuarios registrados. Si llegan 4 solicitudes/s y tiempo medio 0,3 s, la concurrencia media aproximada es 1,2 según Little en condiciones estables. Ráfagas, cola y percentiles cambian el límite de memoria. No inferir capacidad real de esa fórmula.

Las operaciones de login scrypt usan memoria: N=32768, r=8 implica orden de 32 MiB de memoria por ejecución de KDF, más sobrecarga. Ocho concurrentes pueden consumir cientos de MiB; los límites HTTP y de recursos se diseñan conjuntamente. El laboratorio aplica pocos usuarios y límite de intentos por categoría ficticia, no una protección universal de DoS. Medir CPU, RSS, latencias p50/p95/p99, IOPS/fsync, tamaño del WAL, saturación de worker y estado de backups.

Ejemplo conceptual de presupuesto VPS de 4 GiB (no estimación de producto): OS/daemons 600 MiB, DB 1.200, API 512, proxy/observabilidad 300, margen 800. Suma aproximada 3.412 MiB, pero buffers, picos y caché pueden exceder. No fijar límites de DB sin pruebas y considerar kernel/OOM. Separar staging de carga de ambiente con información real.

| Señal | Posible causa | Acción |
|---|---|---|
| p95 sube, CPU alta | KDF, serialización, cifrado | perf local y concurrencia limitada |
| CPU baja, I/O wait | transacciones/backup | medir latencia de disco y WAL |
| RSS alta | cuerpos, KDF, workers | límites y perfil |
| 503 | readiness/capacidad | no reiniciar a ciegas; correlacionar |

Costo no sólo CPU: almacenamiento, copia fuera del host, transferencia, soporte, dominio y recuperación. Una instancia barata sin RPO probado puede costar más que recursos adicionales.
