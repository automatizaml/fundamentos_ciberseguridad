# 13. Seccomp, AppArmor, SELinux y defensa en profundidad

[Índice](README.md) · [Anterior](12-capabilities.md) · [Siguiente](14-daemon-rootless.md)

**Objetivo observable:** explicar el mecanismo y sus límites; explica qué condición evalúa cada UID/GID, NNP, rootfs, caps, namespace y seccomp.

Seccomp BPF filtra llamadas al sistema de un proceso según arquitectura y argumentos alcanzables por el mecanismo. Puede devolver errores, matar proceso u otras acciones según filtro. No decide por sí mismo si un archivo pertenece al tenant A ni entiende las reglas de negocio; DAC/MAC y aplicación aportan esas capas. El perfil por defecto del Engine puede restringir ciertas syscalls según versión y capacidades; cambiarlo requiere análisis de workload y compatibilidad. No uses un perfil sin restricciones porque una operación desconocida devolvió EPERM; primero delimita qué capa lo produce y qué operación debe ser legítima.

AppArmor usa perfiles con reglas sobre operaciones/objetos, según kernel y diseño; SELinux aplica políticas basadas en etiquetas y dominios. No atribuyas la denegación automáticamente al modo de archivo. Un permiso DAC correcto puede estar denegado por MAC o mount read-only, o por perfil seccomp; el diagnóstico debe correlacionar logs autorizados, config y caso específico. En rootless y Docker Desktop las capacidades y soporte dependen de versión/plataforma; el laboratorio no afirma enforcement real.

| Capa | Qué decide | Oráculo propuesto |
|---|---|---|
| identidad/DAC | sujeto/archivo/permisos | lectura de fixture sí, escritura ajena no |
| MAC | política de dominio/perfil | objeto esperado sí, no previsto no |
| seccomp | syscall/arquitectura | operación requerida válida, caso inocuo fuera perfil rechazado |
| NNP | no ganar ciertos privilegios | marca efectiva; no escalamiento por mecanismos cubiertos |
| aplicación | actor/documento/tenant | 200 para autorizado y 403/404 según contrato para otro |

El modelo runtime sólo exige perfil declarado default. No crea ni modifica filtros; los casos negativos reales se diseñan como operaciones inocuas en VM propia y no como pruebas de escape. Mide efectos y retest antes de producción.

## Consolidación práctica

Realiza el [laboratorio 02](laboratorios/02-runtime.md) con [código original](codigo/runtime.py). Compara perfil base con UID 0 y privileged true; no ejecutar perfil mutado. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R541, R542, R543, en [referencias](../../docs/referencias.md).
