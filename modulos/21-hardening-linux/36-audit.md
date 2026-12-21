# 36. Audit subsystem, auditd y trazabilidad de acciones

[Índice](README.md) · [Anterior](35-journal.md) · [Siguiente](37-relojes.md)

El subsistema audit del kernel puede registrar operaciones de seguridad seleccionadas según reglas; el daemon recibe y organiza eventos. No todo mensaje de aplicación es un evento de auditoría ni toda syscall debe registrarse. Una acción puede originar varios records asociados al mismo identificador (por ejemplo SYSCALL, PATH, CWD). Contar cada record como acción infla la métrica. El modelo de laboratorio agrupa por ID y tipo, no inspecciona audit.log.

Distingue la identidad de inicio de sesión (login UID/auid, cuando está establecido), el uid efectivo, el objeto, el syscall, el resultado y la identidad de aplicación. En una sesión de administración el UID efectivo podría ser 0 tras sudo, pero interesa poder relacionar esa operación con una cuenta nominativa y la autorización. En una unidad sin login interactivo, ciertos campos pueden no tener identidad de sesión útil. Para un servicio SaaS, el evento de auditoría del kernel no sustituye al registro de negocio de la firma, lectura de documento, exportación y revocación.

## Diseñar reglas con propósito

Pregunta primero qué control exige evidencia: modificación de configuración crítica, cambio de cuentas privilegiadas, acceso a archivo de credenciales por un servicio, cambios de reglas o privilegios. Documenta alcance, arquitectura, rutas y excepciones, quién puede consultar, cuánto retener y cómo detectar pérdidas. Selecciona la regla mínima aplicable al kernel y arquitectura del staging. No instales reglas de auditoría global de todas las syscalls, pues el volumen puede afectar operación; reglas amplias necesitan una justificación y presupuesto. Ante cambios de config, interesa distinguir intento y resultado. La regla debe probarse con una operación inocua y una negativa autorizada, con capturas minimizadas. Verifica también que la regla persista tras reinicio si el objetivo lo exige.

Si hubiera 300 syscalls de interés por segundo y una media de 1,5 KiB por evento, la tasa sería 450 KiB/s, aproximadamente 37 GiB/día antes de compresión, más sobrecarga. Esto ilustra por qué hay que medir en un piloto. El backlog, pérdidas y fallas de disco importan tanto como el número de eventos. Una regla instalada no garantiza registro recibido; un daemon activo no garantiza registros retenidos.

No se cargan reglas, no se inicia auditd, no se recopila historial ajeno. El alumno obtiene dos grupos de eventos ficticios; el primero reúne PATH y SYSCALL, el segundo SYSCALL. Un tipo desconocido no debe incorporarse silenciosamente como evidencia válida.

## Práctica y comprobación

Realiza el [laboratorio 32](laboratorios/32-audit_modelo.md) con [código original](codigo/audit_modelo.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R500, R501, R502 en [referencias](../../docs/referencias.md).
