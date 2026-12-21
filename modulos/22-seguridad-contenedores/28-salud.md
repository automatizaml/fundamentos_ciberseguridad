# 28. Healthcheck, depends_on, restart y disponibilidad

[Índice](README.md) · [Anterior](27-compose-hardening.md) · [Siguiente](29-observabilidad.md)

**Objetivo observable:** explicar el mecanismo y sus límites; cuenta falsas consecutivas tras gracia, estado y reset con éxito.

Una aplicación puede tener proceso activo pero no estar lista. HEALTHCHECK ejecuta una comprobación especificada y mantiene estado como starting/healthy/unhealthy conforme a intervalo, timeout, retries y start period, según motor. El modelo health.py toma una serie de resultados; los primeros falsos durante starting y número de muestras de gracia no cuentan como fallas; un éxito reinicia contador; tres fallas consecutivas producen unhealthy y un éxito posterior healthy. Es simplificación discreta: Engine tiene semántica temporal, exit codes y frecuencia/versiones específicas. No deducir reinicio automático por healthcheck: restart policy generalmente responde a salida del contenedor y no necesariamente reinicia un proceso unhealthy. Orquestador/proxy pueden tomar otras decisiones si configurados.

Compose depends_on en sintaxis corta ordena según condiciones de inicio; la condición service_healthy puede esperar health de dependencia soportada. No convierte dependencia en disponible para siempre; app debe manejar reconexión y fallo posterior. Healthcheck autenticado con prueba de baja carga y datos ficticios; no incluir tokens en command o logs, ni rutas diagnósticas públicas que revelen detalle. Una DB sana no garantiza migraciones de API correctas.

Ejemplo: API ofrece readiness/health mínimos, DB inicia en 30–45s. start_period estimado 60s, interval 10s, timeout 2s, retries 3: tras gracia, tres fallas consecutivas indican problema, ventana aproximada dependiente de programación. Si la prueba hace consulta costosa, se amplifica carga en congestión. Usa una operación acotada, timeouts menores que intervalo y criterios separados para liveness vs readiness. Para apagado, deja de tomar trabajos antes de matar proceso. Observa restart count, salida, rate y latencia, no docker ps como salud completa. El programa de aula no inicia servicios.

## Consolidación práctica

Realiza el [laboratorio 20](laboratorios/20-health.md) con [código original](codigo/health.py). Timeout/resultado falso repetido llega a unhealthy, pero no reinicia. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R546, R532, R567, en [referencias](../../docs/referencias.md).
