# 3.7 — Servicios, supervisión y registros

[Índice](README.md) · [Anterior](06-identidad-directorio.md) · [Siguiente](08-operacion-defensiva.md)

**Objetivo:** distinguir estado, configuración y salud de servicio; diseñar una comprobación basada en eventos.

## Procesos de larga duración

El portal se ejecuta sin que una persona mantenga terminal abierta. Un gestor de servicios puede arrancarlo según configuración, asociar identidad, supervisar terminación y dependencias. En Linux con systemd, una unidad service describe un servicio y sus directivas; timers pueden activar unidades según calendario u otras reglas. En Windows, el Service Control Manager (SCM) administra servicios registrados y estados. Las tareas programadas son un mecanismo diferente de trabajo planificado.

No toda distribución usa systemd; un contenedor, WSL o entorno mínimo puede no ejecutar el gestor como PID 1. Tener el binario systemctl instalado no demuestra que haya un bus disponible. Del mismo modo, Get-Service no está disponible en todas las plataformas donde se ejecuta PowerShell.

| Pregunta | Linux systemd | Windows |
|---|---|---|
| Estado | systemctl status / is-active | Get-Service |
| Configuración/evidencia | systemctl show con campos seleccionados | Get-CimInstance Win32_Service con campos seleccionados |
| Registros | journalctl | Get-WinEvent |
| Inicio automático | systemctl is-enabled | StartMode de Win32_Service |

Activo y habilitado son estados distintos. Una unidad activa puede no estar habilitada al arranque; una unidad habilitada puede haber fallado. En Windows un servicio Running no demuestra salud funcional. La aplicación puede estar esperando una dependencia o responder con un resultado erróneo.

## Cuenta, configuración, dependencias

Define la identidad de ejecución del servicio y los recursos mínimos. Una cuenta de servicio con exceso de derechos aumenta el impacto de un fallo. Un directorio de logs que no admite escritura puede impedir arranque; una dependencia de base de datos no disponible puede generar errores de conexión. Un cambio de configuración sin probar puede dejar un servicio indisponible. Examina estado, salidas y dependencia antes de reiniciar.

La supervisión debe verificar tres capas: proceso vivo, operación de aplicación sintética correcta y objetivo de negocio satisfecho. Para un backup, comprobar solo el código de salida o evento «fin» no prueba restauración. El éxito debe incluir inspección de artefacto y prueba de restauración aislada según el plan.

## Registros

Un registro transforma eventos en evidencia consultable si la instrumentación, permisos, retención, sincronización de tiempo y recolección son adecuados. En Linux journald puede guardar campos estructurados y metadatos; Windows Event Log distingue canales, proveedor, ID y campos. Los ID dependen del proveedor y política, no constituyen un diccionario universal de amenazas.

Un evento ausente puede deberse a nivel de registro, rotación, falta de acceso, pérdida o ausencia real de la acción. No concluyas «nunca ocurrió» sin conocer cobertura. Los eventos pueden contener información sensible; minimiza su exportación, delimita consultas y no subas archivos reales al repositorio. Usa UTC para correlación conservando la zona original y otras fuentes cuando sea pertinente.

## Programar un resumen

El laboratorio [03-D](laboratorios/03D-eventos.md) contiene seis líneas JSONL ficticias. Cinco son válidas; una tiene fecha inválida. El parser rechaza estructuras inesperadas, suma por servicio y no oculta los registros rechazados. Si un servicio genera 3 eventos, uno con error, la tasa de errores observados por evento es 1/3. No es una estimación de probabilidad de fallo del servicio ni tasa por transacción si los eventos tienen distinta granularidad.

## Ejercicio

Dibuja una línea de tiempo para un fallo de backup: 10:01 inicio, 10:02 verificación error, 10:04 nueva verificación ok. ¿Qué evidencia permitiría concluir si se recuperó? Propón un indicador con denominador definido y una regla de revisión de registros inválidos. Revisa [anexo de recetas](anexos/D-recetas.md) para diagnóstico.

**Fuentes:** R21, R27, R29 y R22.
