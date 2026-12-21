# 49. Cambios en producción: secuencia autorizada, canario y rollback

[Índice](README.md) · [Anterior](48-incident.md) · [Siguiente](50-baseline-final.md)

La ejecución debe estar bajo proceso de cambio: justificación, alcance, owner, ventana, dependencia, plan de verificación, criterio de aborto, copia recuperable, consola y plan de reversión. No basta con guardar el archivo anterior: el retorno puede necesitar regenerar configuración efectiva, recuperar servicios dependientes, restaurar datos y verificar ruta de administración. Define RTO del cambio y reserva tiempo para rollback. Si no hay consola aprobada, backup verificado o análisis estático, el gate de aula bloquea. Si falta canario, exige canario. Si falla retest, devuelve indicación de revertir según plan; no automatiza ninguna acción en host.

Ejemplo de SSH: antes de considerar cambios, conserva un acceso autorizado independiente y confirma consola de emergencia; revisa versión, include y socket activation; en un host de staging con fixture verifica configuración, prueba nueva sesión con identidad prevista y rechazo de otra; controla tiempo de timeout y logs minimizados. Sólo luego se solicita aprobación para host objetivo. No cierres la sesión existente hasta confirmar nueva ruta, y no presumas que una sesión existente implica que nuevas conexiones funcionarían. Aprobación explícita y evidencia del propietario deben existir antes de implementar.

Ejemplo systemd: congela baseline, verifica sintaxis, documenta composición, arranca canario con carga sintética (fuera de este laboratorio), mide salud y denegaciones esperadas, revisa logs y recursos, compara baseline y post-reboot. Si una restricción rompe escritura legítima, recorta excepción exclusivamente al recurso requerido. Revertir directiva puede recuperar disponibilidad pero reintroducir riesgo; documenta control compensatorio temporal. La ruta de cambios en firewall, PAM, sysctl y actualización del kernel requiere la misma disciplina y no se ejecuta automáticamente.

## Práctica y comprobación

Realiza el [laboratorio 21](laboratorios/21-despliegue.md) con [código original](codigo/despliegue.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R438, R477, R483, R508 en [referencias](../../docs/referencias.md).
