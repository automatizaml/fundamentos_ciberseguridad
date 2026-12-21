# 41. Validación nativa de unidades, configuración estática y canarios

[Índice](README.md) · [Anterior](40-bloqueos.md) · [Siguiente](42-observabilidad.md)

Un archivo unit puede ser legible y aun así no cargar, contener una directiva desconocida en la versión del manager, carecer de instrucción de arranque o referenciar rutas inexistentes. `systemd-analyze verify` verifica aspectos estáticos de units, dependencias y ejecutables; los detalles varían por versión. El laboratorio ejecuta el analizador real sobre dos archivos efímeros, con procesamiento de páginas man y generators desactivado y código de error acotado a unidades solicitadas. No usa daemon-reload ni inicia el servicio. El fixture correcto se acepta y el que carece de ExecStart se rechaza.

La prueba no garantiza que la unidad arranque bajo su usuario real, que Postgres resuelva, que el proxy conecte ni que PrivateTmp/ProtectSystem y demás mecanismos funcionen con sus namespaces. Una directiva puede ser reconocida y no cumplir el objetivo: por ejemplo, declarar un usuario existente pero otorgarle escritura donde no la necesita. También puede haber otras configuraciones de vendor o drop-ins efectivos. Verifica estáticamente primero, inspecciona la composición después y ejecuta un canario aislado con tráfico sintético y presupuesto antes de decidir. Un score de `systemd-analyze security` es una heurística de exposición de la unidad, no una certificación ni análisis completo de la aplicación.

Un fallo de verificación debe bloquear el cambio; una verificación correcta abre la siguiente etapa. Si cambias permisos y obtienes un rechazo, no elimines todas las restricciones para «ver si arranca». Aísla la restricción, justifica la necesidad mínima y revalida una negativa.

## Práctica y comprobación

Realiza el [laboratorio 37](laboratorios/37-verificar_unidad.md) con [código original](codigo/verificar_unidad.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R483, R481, R482 en [referencias](../../docs/referencias.md).
