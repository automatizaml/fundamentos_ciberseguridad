# E. Matriz de comprobaciones de staging no ejecutadas

38 verificaciones de plataforma/proceso **NO_EJECUTADO**, no sustituibles por modelos Python. Antes de preparar sandbox: owner escrito, cuenta/tenant independiente, red aislada, datos ficticios, permisos mínimos, presupuesto, versión, responsable de rollback y registro de aprobación. No realizar en producción. El estado pasa sólo con evidencia positiva, negativa, límites, retest y firma del propietario del ensayo; sin evidencia sigue NO_EJECUTADO.

| ID | Criterio a demostrar | Evidencia esperada | Estado |
|---|---|---|---|
| S01 | Autorización escrita, alcance, inventario, responsables y límites | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S02 | BIA, objetivos RPO/RTO y acuerdos por servicio verificados | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S03 | Ejercicio de escalamiento con canales internos de aula | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S04 | Revisión jurídica de obligaciones y canal Chile aplicable | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S05 | Contención tabletop con propietario y dependencias confirmadas | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S06 | Custodia formal con responsables y anclaje externo confiable | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S07 | Adquisición nativa en soporte de aula con herramienta aprobada | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S08 | Verificación imagen nativa y artefactos de formato | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S09 | Export journal de VM propia y lectura offline | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S10 | Export logs de Nginx/API de aula y binding | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S11 | EVTX propio y consulta offline PowerShell | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S12 | Correlación Windows/host con fuente probada | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S13 | Export auditoría cloud de sandbox minimizada y verificada | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S14 | Identidad de fuente SIEM Wazuh de staging | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S15 | Aislamiento tenant y ACL de evidencia en almacén real de aula | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S16 | Retención, acceso y revisión de privacidad de evidencia | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S17 | Medición de reloj y desfase entre dos nodos propios | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S18 | Backup lógico PostgreSQL nativo | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S19 | Restauración PG a destino aislado, roles y extensiones | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S20 | PITR/WAL PostgreSQL con gap y compatibilidad comprobados | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S21 | Backup SQL Server nativo con checksum | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S22 | Inspección restore SQL Server y continuidad LSN | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S23 | Restore SQL Server a DB nueva y CHECKDB | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S24 | Restauración coherente DB y filestore Odoo | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S25 | Softland: pruebas funcionales y permisos por compañía ficticia | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S26 | Restauración objetos PDF y manifiesto Firmatraza | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S27 | Firmatraza: negativos tenant, evidencia y ausencia de OTP real | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S28 | Deepquery: reconstrucción vector y ACL de corpus ficticio | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S29 | Deepquery: consultas negativas y no egreso de agentes | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S30 | Backup de volumen contenedor de aula compatible | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S31 | Prueba de restore de servicio con identidad nueva | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S32 | Negativo autenticación y revocación en IdP de aula | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S33 | Correlación de logs y detección de servicio recuperado | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S34 | Conciliación de negocio integral y pérdida RPO medida | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S35 | RTO integral y prueba de rollback en staging | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S36 | Canary aislado con pruebas funcionales y negativas | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S37 | Cierre de acciones correctivas con retest y gestión de cambios | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |
| S38 | Validación y aceptación formal por owner y seguridad | Procedimiento versionado, ámbito, resultado contrastado y aprobación | NO_EJECUTADO |

Gate local: 33 mecanismos comprobados por salidas observadas y suite; 38 pendientes. Resultado PENDIENTE, sin autorización de uso productivo.
