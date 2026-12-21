# Lección 27 — Terraform/OpenTofu state, locking, versiones y secretos

[Índice](README.md) · [Anterior](26-iac.md) · [Siguiente](28-drift.md)

State mapea direcciones de configuración a recursos efectivos y guarda atributos necesarios. Puede contener datos sensibles aun si un output está marcado sensitive (la marca puede ocultar en interfaz, no borrar del state), y archivos de plan también pueden contener valores. No versionar state/plan reales en Git, no adjuntar a tickets, no ejecutar show -json de producción sin control. Usa backend autorizado con cifrado, permisos mínimos, versionado/backup, locking donde soportado y auditoría. Terraform y OpenTofu tienen diferencias de soporte de cifrado y backend; consultar edición, no asumir todos backends bloquean o cifran igual.

Concurrencia: dos operadores observan serial 0 y planifican cambios incompatibles. Lock/lease o CAS reduce sobrescritura; state lock protege operaciones del backend si soporta, no bloquea cambios por consola/API fuera de IaC. Forzar unlock sin verificar dueño/operación puede causar conflicto; evitar en producción. Script state.py usa SQLite en memoria con UPDATE WHERE serial=?, cambio de valor sólo tras aprobación. Segundo con serial obsoleto se rechaza; no es backend Terraform ni lock distribuido. Un plan antiguo puede perder validez por cambios, recrea/revisa según proceso y verifica identidad exacta de workspace/cuenta/region.

Estrategia: state por dominio de administración/entorno, separación de roles plan/read y apply/write, CI runners aislados, tokens temporales, revisión de cambios críticos. No compartir backend prod con dev sin controles; outputs entre stacks solo información necesaria. Copia de state no sustituye backup de datos DB/object. Si state se pierde o está desfasado, recuperación exige reconciliar recursos sin destruirlos, no ejecutar import/force-unlock/ apply a ciegas. Mantener evidencia y plan de continuidad.

## Práctica y evidencia

- [Laboratorio 24: state](laboratorios/24-state.md) · [Código](codigo/state.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R665, R666, R667 en el [catálogo de fuentes](../../docs/referencias.md).
