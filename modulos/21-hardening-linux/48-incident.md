# 48. Incidente de seguridad en un servidor: contención y evidencia

[Índice](README.md) · [Anterior](47-odoo.md) · [Siguiente](49-metodo-cambio.md)

Ante un indicio de compromiso no ejecutes una lista ciega que destruya registros o reinicie el host. Confirma alcance y autoridad, activa el procedimiento, clasifica impacto, identifica si existe riesgo de propagación o pérdida de datos. La decisión de aislar el host debe considerar disponibilidad de evidencia, gestión de llaves, servicios críticos y ruta alternativa; coordina con responsables. Si hay sospecha de control del host, comandos ejecutados en él pueden no ser fiables; contrasta evidencias de proveedor, red, aplicaciones y almacenamiento externo. El módulo 27 abordará respuesta y forense con más detalle.

Supón una alerta de token expuesto en un repo público ficticio. La prioridad no es solo eliminar la línea: revoca/rota la credencial por mecanismo autorizado, identifica alcance, sesiones y servicios afectados, distingue el historial de commits de la configuración runtime, verifica que identidad antigua ya no opera y que nueva funciona donde debe, investiga actividad válida y no válida dentro del alcance. Una clave reutilizada entre proyectos amplía el incidente. Evita introducir el valor real en tickets o chats; usa ID y huella segura según tipo de credencial.

Preserva hora y fuente, responsable, autorización, mecanismos usados, hash cuando aplique, limitaciones y cadena de custodia. No declares «no hubo acceso» porque no encontraste logs en un período sin cobertura. Usa tabla que separe hechos, hipótesis y decisiones. Una recuperación desde imagen conocida y despliegue de artefacto aprobado puede ser preferible a «limpiar» un host cuya confianza se perdió; decide según impacto y procedimiento. Verifica la recuperación con controles positivos y negativos y revisa persistencia post-reboot en ventana.

## Práctica y comprobación

Realiza el [laboratorio 33](laboratorios/33-timeline.md) con [código original](codigo/timeline.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R507, R508, R436 en [referencias](../../docs/referencias.md).
