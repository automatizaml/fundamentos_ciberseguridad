# 29. systemd timers, cron, jobs de mantenimiento e idempotencia

[Índice](README.md) · [Anterior](28-cgroups-systemd.md) · [Siguiente](30-red.md)

### Tareas repetibles y autoridad

Jobs de actualización, backup y rotación requieren ejecución programada, no credenciales humanas fuera de horario. Cron ejecuta según schedule y entorno reducido; systemd timers activan unidades, OnCalendar o monotónicos, Persistent puede recuperar ciertas activaciones perdidas según semántica, RandomizedDelaySec reduce carga simultánea y precisión/clock afectan disparo. Timer activo no garantiza tarea exitosa; monitorizar última ejecución, resultado, duración, próxima y evidencia de backup. Unit service debe tener usuario mínimo, permisos correctos, Timeout y logs redactados; no entorno con secretos en línea de comando. Revisar timezones DST y UTC para auditoría.

Temporizador.py modela lease local por id día: primera entra, segunda solapada false, terminar, duplicada false, día siguiente true. No cron ni systemd real, no lock distribuido o persistencia. Combinar flock de archivo propio para exclusión local y ledger idempotente de tarea. Lock libera si proceso termina, pero estado de efecto anterior puede ser incierto; guardar contabilidad y reconciliar. Repetir backup puede ser útil, repetir envío o firma puede ser indebido. No programar script de cambios de seguridad sin prechecks y revisión.

### Diseño de mantenimiento

Backup diario: crear copia consistente de fuente (DB requiere método propio), cerrar/hash, cifrar/proteger, enviar a destino autorizado, verificar éxito y retención, restaurar periódicamente. Timer se registra con dueño, cuenta, tiempo, dependencias, presupuesto, plan de error, alert owner y rollback. No guardar dumps en world-readable tmp ni copiar claves de acceso a todos workers. Si VPS apagado, política de recuperación y ventana, no ejecutar decenas de tareas simultáneas por catch-up sin presupuesto. Validar schedule en staging/consulta de calendario con herramientas de versión; los comandos de ayuda/calendar opcionales no programan.

**Pregunta:** ¿Persistent timer equivale a garantía de exactamente una vez? No; entrega/inicio y efecto de negocio requieren estado, deduplicación y recuperación.

## Práctica y comprobación

Realiza el [laboratorio 26](laboratorios/26-temporizador.md) con [código original](codigo/temporizador.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R487, R482, R454 en [referencias](../../docs/referencias.md).
