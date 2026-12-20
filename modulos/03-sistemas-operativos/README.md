# Módulo 03 — Sistemas operativos: Linux y Windows

[Anterior: módulo 02](../02-arquitectura/README.md) · [Programa](../../docs/programa.md) · [Siguiente: módulo 04](../04-programacion/README.md)

**Nivel:** inicial–intermedio. **Tiempo estimado:** 20–28 horas (no pilotado). Requiere los módulos 01–02, terminal básica y Python 3.10+. Los ejemplos de Windows se diseñaron para Windows 11/Server 2022–2025 con Windows PowerShell 5.1 o PowerShell 7; los de Linux para una distribución GNU/Linux moderna (Ubuntu/Debian como referencia). No se requiere disponer de un dominio Active Directory.

Objetivo central: entender cómo el sistema operativo media entre las aplicaciones, el hardware y los recursos, y cómo comprobar si esa mediación protege los datos y servicios. Se aplica al portal, base de datos y servicio de respaldo de nuestra empresa ficticia SAD.

## Resultados medibles

- Distinguir kernel, procesos, hilos, llamadas al sistema, contextos de ejecución y servicios.
- Calcular permisos POSIX para identidades dadas y explicar por qué una ACL, privilegio o política adicional cambia la conclusión.
- Explicar SIDs, tokens, DACL, SACL, UAC y la diferencia entre grupos locales y dominios AD DS.
- Interpretar estados de servicios, códigos de salida y registros sin confundir disponibilidad con seguridad.
- Diseñar una comprobación mínima de controles con evidencia reproducible, sin modificar un sistema de producción.
- Usar catálogos de comandos y seleccionar la herramienta pertinente para cada pregunta.

## Lecciones

| Lección | Tema |
|---|---|
| [3.1](01-kernel-y-llamadas.md) | Kernel, espacio usuario, llamadas al sistema y recursos |
| [3.2](02-procesos-hilos.md) | Procesos, hilos, planificación y señales |
| [3.3](03-identidades-linux.md) | Identidades Linux, grupos, privilegios y capabilities |
| [3.4](04-permisos-linux.md) | Archivos, directorios, modos, ACL y rutas |
| [3.5](05-seguridad-windows.md) | Tokens, SID, DACL, SACL, UAC y servicios Windows |
| [3.6](06-identidad-directorio.md) | Identidad local, Active Directory, Kerberos y políticas |
| [3.7](07-servicios-y-log.md) | systemd, SCM, tareas y registros de eventos |
| [3.8](08-operacion-defensiva.md) | Inventario, diagnóstico por evidencias y mantenimiento seguro |

## Prácticas

| Laboratorio | Código | Resultado |
|---|---|---|
| [03-A: procesos](laboratorios/03A-procesos.md) | [Python](codigo/procesos.py) | PID/PPID, códigos de salida, límite de tiempo |
| [03-B: POSIX](laboratorios/03B-posix.md) | [Python](codigo/permisos_posix.py) | Matriz de permisos y modo observado en archivo propio |
| [03-C: DACL didáctica](laboratorios/03C-dacl.md) | [Python](codigo/dacl_modelo.py) | Evaluación de ACE, orden y acceso denegado |
| [03-D: eventos](laboratorios/03D-eventos.md) | [Python](codigo/eventos.py) | Resumen de eventos sintéticos y rechazo de registros inválidos |
| [03-E: diagnóstico Linux](laboratorios/03E-bash.md) | [Bash](codigo/diagnostico.sh) | Archivo temporal, permisos, tamaño y hash |
| [03-F: diagnóstico Windows](laboratorios/03F-powershell.md) | [PowerShell](codigo/diagnostico.ps1) | Archivo temporal, ACL observada, hash, proceso propio |

Prácticas Python y Bash comprobadas en Linux; la práctica PowerShell/Windows está preparada, no ejecutada ni certificada en un entorno Windows. Consultar [registro](registro-pruebas.md). Para todos los ejercicios usar solo datos ficticios locales. Los catálogos describen ejemplos de observación; cuando alguna operación modifica archivos, se limita al espacio temporal propio de ensayo.

## Anexos de consulta rápida

- [A — Catálogo Linux y Bash](anexos/A-comandos-linux.md): archivos, identidad, permisos, procesos, recursos, servicios, registros, paquetes y red local.
- [B — Catálogo Windows y PowerShell](anexos/B-comandos-powershell.md): ayuda, inventario, objetos, ACL, servicios, eventos, red local, integridad y actualizaciones.
- [C — Catálogo CMD y equivalencias](anexos/C-comandos-cmd.md): utilidades nativas y diferencias entre plataformas.
- [D — Recetas de diagnóstico](anexos/D-recetas.md): secuencias por problema con evidencia y precauciones.

## Evaluación

- [Evaluación](evaluacion.md) · [Soluciones y rúbrica](soluciones.md) · [Glosario](glosario.md)
- [Referencias](../../docs/referencias.md) · [Registro técnico](registro-pruebas.md)
