# 27. Reinicio, watchdog, salud y bucles de fallo

[Índice](README.md) · [Anterior](26-systemd-sandbox.md) · [Siguiente](28-cgroups-systemd.md)

### Disponibilidad sin ocultar errores

Un servicio puede fallar por memoria, conexión DB, permiso, config inválida, timeout o dependencia. Restart=on-failure (según tipo/protocolo) puede recuperar fallos transitorios, pero reiniciar indefinidamente consume CPU/logs y oculta causa. RestartSec, StartLimitIntervalSec/StartLimitBurst y otras directivas delimitan intentos y comportamiento; revisar manual de versión. No confundir límite de inicios con rate limiting de peticiones. Watchdog precisa que aplicación notifique correctamente; si no implementado, genera reinicios espurios. Type=notify necesita readiness notificada; "active" y health/readiness son diferentes. No matar proceso por error genérico. Revisar exit code/causa y contexto de journal primero.

Reinicios.py implementa modelo sliding window 60, burst 3: t0,10,20 pasan, t30 falla, t60 permite porque expulsa t0. No reproduce exactamente StartLimitInterval de todas versiones ni manager; enseña frontera temporal. Si clock logical retrocede, deniega. En producción diferenciar reinicio planeado vs inesperado, mantener registros y alerta de estado failed. Un proceso que se reinicia sin revalidar trabajos puede repetir efectos; ledger/idempotencia y cola del módulo 20. Depositar state persistente en ruta apropiada, no /tmp de private unit si el job debe recuperar. Timeouts de stop y señal determinan oportunidad de completar transacción; no asumir kill -9 limpio.

### Caso API con DB no lista

Unidad puede arrancar antes de PostgreSQL listo aunque After ordene. API con pool implementa timeout/backoff acotado y readiness falso hasta dependencia saludable. Liveness mide proceso, readiness aptitud de servir; usar health endpoints internos con salida mínima y sin secrets. Al fallar DB, no devolver datos de otro tenant o aceptar auth por error. Si servicio reinicia varias veces, buscar raíz (cgroup OOM, DB, config, credential) y retest. Antes de reinicio autorizado, considerar conexiones, migraciones y jobs en curso. Medir disponibilidad y latencia después, no únicamente status.

**Pregunta:** ¿Restart=always sustituye observabilidad? No, puede convertir incidente permanente en bucle. Limitar recuperación y registrar causa.

## Práctica y comprobación

Realiza el [laboratorio 25](laboratorios/25-reinicios.md) con [código original](codigo/reinicios.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R482, R481, R485 en [referencias](../../docs/referencias.md).
