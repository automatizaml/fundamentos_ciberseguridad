# 3.8 — Operación segura y diagnóstico por evidencia

[Índice](README.md) · [Anterior](07-servicios-y-log.md)

**Objetivo:** transformar una pregunta operacional en una secuencia no destructiva, y diseñar una línea base reproducible.

## Inventario y línea base

Una línea base es una descripción verificable del estado esperado, con fecha, alcance y versión: SO, software necesario, identidades de servicio, puertos escuchando, políticas pertinentes, registros y capacidad de recuperación. Una lista de comandos no es una línea base. Para cada atributo exige un valor esperado, una fuente y una decisión cuando hay diferencia.

En un VPS nuevo, no basta instalar Python y Docker. Primero se confirma versión de sistema y actualizaciones disponibles según política, roles, recursos, exposición y acceso de administración. Después se planifican configuraciones y se comprueba la aplicación de controles. En este módulo solo observaremos el entorno y haremos cambios de archivos temporales de ensayo. Configuración de SSH y firewall, hardening de servicios y automatización de parches corresponden a módulos posteriores.

## De síntoma a medición

| Síntoma | Hipótesis | Evidencia de bajo impacto | Conclusión que no permite por sí sola |
|---|---|---|---|
| Servicio lento | Saturación CPU o E/S | CPU, memoria, espacio, estado y log acotado | Existencia de malware |
| Permission denied | Credencial o ruta incorrecta | Identidad efectiva, modo/ACL, directorios padres | Necesidad de otorgar permisos globales |
| Backup no verificado | Error de escritura o archivo incompleto | Evento, artefacto, restauración de prueba | Pérdida definitiva |
| Puerto escuchando | Servicio local activo | Enlace, puerto, PID si autorizado | Accesibilidad desde Internet |
| Evento sin fecha válida | Fuente malformada | Rechazos del parser, cobertura y reloj | Ausencia de incidente |

Un socket escuchando en 127.0.0.1 tiene alcance de enlace distinto de uno asociado a todas las interfaces; el firewall y redes cambian exposición efectiva. En este módulo se muestran consultas de estado local, sin escanear ni probar destinos externos. La seguridad de red se estudiará de forma progresiva.

## Cambios controlados

Antes de un cambio real: define objetivo, identifica activo, valida respaldo y rollback, conoce la ventana y dependencias, documenta comandos específicos y criterios de aceptación, aplica solo lo aprobado, verifica el resultado y conserva registro. Un catálogo puede mostrar herramientas con capacidad de modificar el host, pero aquí se dará prioridad a opciones de lectura. No se ejecutan cambios de sistema por copiar un listado.

El parcheo reduce exposición a defectos conocidos cuando la actualización es aplicable. No garantiza ausencia de vulnerabilidades, ni todo paquete pendiente implica que sea una vulnerabilidad explotable. En entornos administrados, resolver dependencias y probar impacto requiere proceso. Diferencia versión del paquete de versión upstream: distribuciones pueden aplicar correcciones sin adoptar el número principal nuevo.

## Evidencia reproducible

Un inventario mínimo debe registrar UTC, entorno y herramienta/versión, acción verificada, esperado, observado, límite y decisión. Si no se dispone de privilegios para una consulta, registra «no observado», no «desactivado». Si el dato puede identificar una persona, red o sistema de producción, redáctalo y no publiques el original. Un hash del reporte acredita una referencia de integridad si el valor se protege, no afirma que el reporte sea completo.

La práctica [03-E](laboratorios/03E-bash.md) calcula modo, bytes y SHA-256 de un archivo temporal; [03-F](laboratorios/03F-powershell.md) calcula el hash del **mismo contenido** y consulta ACL en Windows. Diferencias de codificación o saltos de línea cambian bytes y hashes: antes de interpretar, normaliza lo que corresponde o conserva ambos formatos como evidencia distinta. Consulta los [catálogos](anexos/A-comandos-linux.md) por tarea.

## Consolidar

Completa una línea base hipotética para SAD con seis controles técnicos, prueba positiva y negativa, ámbito permitido y una limitación por control. No configures el VPS de producción. Revisa los ejemplos de diagnóstico de [anexo D](anexos/D-recetas.md) y escribe qué herramienta adicional sería necesaria para decidir si una alerta es real.

**Fuentes:** R15–R29, R02 y R04.
