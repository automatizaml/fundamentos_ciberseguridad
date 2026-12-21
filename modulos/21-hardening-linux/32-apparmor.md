# 32. AppArmor, LSM, DAC y perfiles de confinamiento

[Índice](README.md) · [Anterior](31-firewall.md) · [Siguiente](33-paquetes.md)

### Control obligatorio complementario

Linux Security Modules proporcionan hooks para políticas adicionales. AppArmor emplea perfiles de programa y reglas de acceso (rutas/operaciones y otros recursos según versión); SELinux usa etiquetas/tipos y políticas, no mismo formato ni garantía. DAC/ACL puede permitir pero LSM denegar; aprobar en LSM no sustituye DAC. Perfil enforce aplica restricciones, complain típicamente registra infracciones permitidas según semántica/reglas; complain no demuestra enforcement. Un proceso unconfined no queda protegido por perfil de otro binario. No desactivar AppArmor globalmente para resolver errores. Identificar proceso y perfil efectivo, operación y motivo de denegación, revisar si necesidad legítima y mínima regla.

En Ubuntu, AppArmor integración varía por instalación/kernel/programa; documentación oficial y aa-status (si disponible/autorizado) ayudan inventario. aa-logprof puede orientar cambios a partir de logs, pero no aceptar todo automáticamente: valida necesidad, rutas precisas, clasificación de datos/secretos, helpers/subprocesos. No copiar perfil de otro host ni cargar políticas sin VM y rollback. Symlinks/mount namespaces/overlays afectan resolución, LSM no sustituye diseño de storage. En parser de documentos, separar worker con permiso lectura de entrada, escritura resultado, no secretos, egreso mínimo y cuenta distinta. Control de rutas no impide que proceso lea datos permitidos y los envíe si red permitida; política de red/proyección independiente.

| Proceso | leer entrada | escribir entrada | leer secreto | escribir resultado |
|---|---|---|---|---|
| worker | Sí | No | No | Sí |

AppArmor_modelo.py representa matriz de operación/recurso, no archivos de perfil ni parser, no apparmor_parser (no disponible), no LSM real. Demuestra default deny sobre recurso secreto y modificación de entrada. En staging prueba tarea normal y negativa de fixture, perfil enforce, log de decisión, permisos OS, mounts y red; no probar evasión de perfiles. Si operación falla, documenta error e identifica DAC vs LSM vs sandbox vs filesystem; ajustar mínimo. Auditar perfil por revisión y versión de kernel.

**Pregunta:** ¿un bit chmod correcto prueba que proceso puede leer? No; mount, ACL, LSM, sandbox y resolución participan.

## Práctica y comprobación

Realiza el [laboratorio 28](laboratorios/28-apparmor_modelo.md) con [código original](codigo/apparmor_modelo.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R491, R492, R446 en [referencias](../../docs/referencias.md).
