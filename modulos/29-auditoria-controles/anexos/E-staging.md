# E. 36 verificaciones de staging no ejecutadas

Owner, scope, versiones, ambiente propio, datos ficticios, egress restringido, autorización y rollback necesarios. Cada prueba necesita positivo y negativo pertinente, expected/observed/ref y límites. No sustituir por demo local; no evaluar producción.

| ID | Criterio | Evidencia | Estado |
|---|---|---|---|
| S01 | Autorización firmada y verificación de alcance de staging | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S02 | Revisión independiente y conflicto de interés declarado | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S03 | Inventario de VM, app y DB de aula aprobado | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S04 | Criterios versionados y aplicabilidad revisada | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S05 | Marco muestral completo y congelado | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S06 | Evidencia de configuración SSH/systemd propia | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S07 | Negativos de privilegio runtime Linux | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S08 | Pruebas TLS/hostname/versión en loopback propio | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S09 | Configuración Nginx verificada en VM propia | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S10 | Docker usuario runtime y mounts propios | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S11 | Artefactos/SBOM y versiones desplegadas de aula | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S12 | PG roles y RLS nativos | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S13 | PG negativos dos tenants y rol adecuado | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S14 | API web positivo/negativo en staging | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S15 | Autenticación MFA de aula | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S16 | Revocación de sesión de aula | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S17 | Storage objeto ACL positivo/negativo | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S18 | Upload gate con AV de marcador benigno | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S19 | Logs y privacidad de aplicación de aula | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S20 | SIEM fuente/heartbeat/latencia | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S21 | FIM marcador propio y negativo | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S22 | Control cambios y aprobación humana | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S23 | Backup PostgreSQL nativo | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S24 | Restore SQL Server nativo y CHECKDB | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S25 | Backup remoto independiente de aula | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S26 | RPO/RTO y restore de servicio medidos | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S27 | Firmatraza evidencia PDF ficticia y hash | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S28 | Firmatraza negativos de tenant/OTP y egress | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S29 | Deepquery ACL retrieval con corpus ficticio | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S30 | Deepquery permisos agente y no egress | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S31 | Odoo filestore/DB y multiempresa | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S32 | Softland permisos y reconciliación de compañías ficticias | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S33 | Privacidad, retención y custodia con owner | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S34 | Retest de hallazgos nativos y regresión | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S35 | Revisión de excepciones y compensatorios | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |
| S36 | Cierre formal, comunicación y aprobación del informe | Procedimiento, expected/observed, ref, owner | NO_EJECUTADO |

26/62 PASA_LOCAL; 36 NO_EJECUTADO; PENDIENTE.
