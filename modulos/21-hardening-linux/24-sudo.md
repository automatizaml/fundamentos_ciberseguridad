# 24. sudo, sudoers, visudo y delegación mínima

[Índice](README.md) · [Anterior](23-ssh-lockout.md) · [Siguiente](25-systemd-modelo.md)

### Elevar una operación no equivale a cuenta root universal

sudo ejecuta comando bajo identidad objetivo si política lo permite y autentica según configuración. sudoers expresa quién, host, Runas, comandos y opciones. visudo valida sintaxis y coordina edición; check -c -f archivo de fixture comprueba análisis, no garantía de que comando delegado sea seguro. sudo -l muestra permisos para contexto autorizado; no enumerar usuarios ajenos ni evadir restricciones. No siempre aparece sudo en imagen/contendor (aquí ausente), no se ejecutó visudo ni elevación. En producción evitar NOPASSWD:ALL, wildcards indiscriminados, shells/editors/launchers generales, scripts editables por rol delegado, PATH/entorno no confiable y comandos con argumentos no acotados. Lo que puede hacer programa, subprocesses, plugins y archivos que interpreta determina autoridad efectiva.

Una regla de administración debe asociar rol individual, servicio exacto, acción exacta y approval cuando impacto exige, log de solicitud y resultado. No usar un wrapper genérico que recibe cualquier ruta/comando; instalar sólo bajo dueño confiable, permisos restrictivos, validación de argumentos, entorno acotado, design review. Si un comando puede cargar config desde ruta controlable por invocador, permitirlo puede otorgar más de lo esperado. Verificación no consiste en intentar escape: auditar contrato y dependencias, probar sólo operaciones aprobadas y negativas de fixture. No delegar control del Docker daemon al operador que sólo necesita estado de API.

| Rol | Estado API | Reinicio aprobado API | Estado DB |
|---|---|---|---|
| lector | Sí | No | No |
| operador | Sí | Sí si aprobación | No |
| otro | No | No | No |

Modelo sudo_politica.py expresa matriz exacta; 36 subcasos (3 roles × 3 acciones × 2 servicios × 2 flags). No es sintaxis sudoers ni implica que sudo soporta flag aprobación de negocio automáticamente. Un wrapper/gate externo puede controlarlo; no utilizar literal de modelo como política productiva. En staging validación visudo, sudo -l propio, verificación de comando permitido y denegado en política, log y recuperación. No otorgar sudo a cuenta de servicio sin necesidad. Evita cambios globales de PAM/sudo sin consola. Registra policy revision y aprobación.

**Pregunta:** permite sudo de binario admin que lee script editable por operador. ¿Basta que binario sea root-owned? No, autoridad depende de script, rutas y argumentos de toda ejecución.

## Práctica y comprobación

Realiza el [laboratorio 22](laboratorios/22-sudo_politica.md) con [código original](codigo/sudo_politica.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R479, R480, R440 en [referencias](../../docs/referencias.md).
