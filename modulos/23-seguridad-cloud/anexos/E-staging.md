# Anexo E — 26 verificaciones de staging pendientes

[Índice](../README.md). **Todas NO_EJECUTADO.** Son controles del gate, no resultados de una auditoría. No ejecutar en cuentas reales sin autorización explícita, recursos aislados, límites de consumo, inventario de datos sintéticos, revisión de cambios, ruta de retorno, observabilidad y responsable. Para cada prueba define el resultado positivo, negativo, tiempo, dueño, fuente de evidencia y condición de detención. No provocar falla real, extracción de credenciales ni cambio irreversible. Las pruebas de permisos negativos son en recursos de aula creados expresamente. No almacenar datos sensibles, secrets, URLs prefirmadas, state real ni IDs de cuenta.

| N.º | ID gate | Criterio de aceptación | Evidencia solicitada | Estado |
|---:|---|---|---|---|
| 1 | cuenta | Identidad del sandbox, entorno y dueño | Confirmación explícita, no ID público | NO_EJECUTADO |
| 2 | cloud_iam | Matriz acción/recurso/condición aprobada y denegada | Política efectiva y pruebas negativas aisladas | NO_EJECUTADO |
| 3 | federation_sts | Audiencia y subject correctos; otros rechazados | Eventos STS/IdP redactados, no tokens | NO_EJECUTADO |
| 4 | mfa_real | MFA fuerte y JIT, rechazo sin concesión | Acta supervisada | NO_EJECUTADO |
| 5 | org_policy | Restricción organizacional en cuenta de prueba | Evento de cambio denegado | NO_EJECUTADO |
| 6 | role_instance | Identidad de workload limitada al recurso | Prueba acceso permitido y denegado | NO_EJECUTADO |
| 7 | provider_firewall | Sólo flujos autorizados y retorno esperado | Registro red y prueba mínima | NO_EJECUTADO |
| 8 | route_actual | Destino privado y ruta efectiva según prefijo | Tabla y camino observado | NO_EJECUTADO |
| 9 | private_endpoint | Resolución y acceso a servicio privado | DNS/endpoint y TLS | NO_EJECUTADO |
| 10 | vpn_actual | Acceso admin autorizado sin publicar servicios internos | Acta, prueba fallo seguro | NO_EJECUTADO |
| 11 | metadata_actual | Proceso no autorizado no usa identidad de metadata | Política, prueba local en sandbox sin obtener token | NO_EJECUTADO |
| 12 | object_storage | Bucket privado y separación por tenant con datos sintéticos | GET/PUT autorizados y rechazos | NO_EJECUTADO |
| 13 | signed_url | Vigencia, método, alcance y rechazo alterado | Acta sin URL firmada | NO_EJECUTADO |
| 14 | kms_actual | Separación de uso/administración, rewrap y clave incorrecta | Eventos KMS sin plaintext | NO_EJECUTADO |
| 15 | secret_store | Rotación con consumidor y revocación | Metadatos de versiones sin secreto | NO_EJECUTADO |
| 16 | object_lock | Retención y hold con objetos descartables | Prueba negativa de borrado mediante mecanismo de aula autorizado | NO_EJECUTADO |
| 17 | data_residency | Ubicación de recursos, copias, logs y soporte | Inventario y contrato vigentes | NO_EJECUTADO |
| 18 | cloud_audit | Eventos control/datos y lectura independiente | Eventos redactados y corroboración | NO_EJECUTADO |
| 19 | cspm | Hallazgo sintético, verificación y retest | Reporte de cobertura y evidencia | NO_EJECUTADO |
| 20 | terraform_cli | Validar HCL local y ambos planes negativos | Salida CLI real | NO_EJECUTADO |
| 21 | remote_state | Backend aislado, locking y control de acceso | Conflicto controlado y auditoría | NO_EJECUTADO |
| 22 | multi_az | Independencia de red, energía y dependencias | Diseño y métricas de ensayo | NO_EJECUTADO |
| 23 | dr_restore | Restauración aislada DB/documentos con RPO/RTO medidos | Acta y verificación de aplicación | NO_EJECUTADO |
| 24 | failover_real | Promoción sólo con fencing en staging | Cronología y autoridad única | NO_EJECUTADO |
| 25 | incident_real | Simulacro tabletop y contención de credencial de aula | Registro y cierre condicionado | NO_EJECUTADO |
| 26 | costos_reales | Alertas y cuotas contrastadas con facturación propia | Evidencia de alcance y límites sin montos privados | NO_EJECUTADO |

## Reglas de cierre

- NO_EJECUTADO, FALLA y no aplicable sin justificación no se convierten en PASS.
- El responsable técnico, dueño de datos y aprobador de riesgo revisan alcance, excepciones, caducidad y evidencia.
- Detener ante credencial real, contexto ambiguo, riesgo para disponibilidad, consumo no previsto o datos de terceros.
- Retestar tras cada cambio de identidad, red, clave, región, dependencias o política.
