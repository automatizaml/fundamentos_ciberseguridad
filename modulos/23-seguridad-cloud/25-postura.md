# Lección 25 — CSPM, CNAPP, inventario, exposición y verificación continua

[Índice](README.md) · [Anterior](24-auditoria.md) · [Siguiente](26-iac.md)

CSPM observa configuración cloud frente a controles y detecta desviaciones como almacenamiento público no previsto, reglas amplias, cifrado/backup faltantes, IAM exceso y logging incompleto. CNAPP agrupa capacidades según producto (posture, workload, pipeline, permisos); no es una denominación que garantice cobertura. AWS Config/Security Hub, Defender for Cloud/Azure Policy y Security Command Center/Org Policy de GCP tienen alcance y modelos distintos. No habilitar herramientas en cuenta productiva sin entender permisos, ingestión, datos, costos y propietarios. Check remoto requiere permisos y cuentas autorizados.

Baselines CIS por proveedor/edición son referencia, no cumplimiento automático. Traducir requisito a un oráculo operativo: DB no pública -> observar configuración provider/route/firewall/endpoint y prueba negativa en staging; cifrado -> observar modo y key policy/restore; audit -> observar evento fixture retenido más owner independiente. Un scanner que sólo detecta una bandera no prueba camino completo ni datos vulnerados. Clasifica hallazgo por activo, contexto, control, severidad y evidencia; no cerrar por eliminar alerta. Revisa cobertura faltante y excepciones vigentes.

El modelo postura tiene seis controles booleanos esperados. Si db_publica=True, devuelve REVISAR; backup_restore ausente NO_OBSERVADO; si mfa=1 (int) no es true bool. No hace descubrimiento ni enumera cloud. La métrica de cobertura se calcula controles observados/total; de éxito, coincidencias/total, y éxito condicionado con denominador explícito. 4 observados de 6, 3 coinciden: cobertura 66,7%, satisfactorio sobre total 50%, observado 75%. No presentar último como cumplimiento global. Define gate crítico que bloquea sin importar promedio.

## Práctica y evidencia

- [Laboratorio 22: postura](laboratorios/22-postura.md) · [Código](codigo/postura.py)
- [Laboratorio 02: inventario](laboratorios/02-inventario.md) · [Código](codigo/inventario.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R601, R660, R661 en el [catálogo de fuentes](../../docs/referencias.md).
