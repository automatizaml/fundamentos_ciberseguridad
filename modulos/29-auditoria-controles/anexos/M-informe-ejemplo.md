# M. Informe de ejemplo (sólo fixture)

**Objeto:** 6 criterios internos A29-01–06 del caso sintético. **Alcance:** api-a, db-a, backup-a de aula; métodos modelados y SQLite local. **Fecha:** 26-12-2026. **Estado:** HOLD. **Limitaciones:** no se evaluó PG/SQL Server, IdP, HTTP, AV, SIEM, infraestructura, procesos ni productos reales. No es certificación.

## Resumen ejecutivo
| Estado | Cantidad |
|---|---:|
| PASS | 2 |
| FAIL | 2 |
| PARTIAL | 1 |
| UNKNOWN | 1 |
| NA | 0 |

Cobertura concluyente 4/6 = 66,7%. Aprobación aplicable 2/6 = 33,3%; sólo concluyentes 2/4 = 50%. No convertir resultado a score de madurez de toda organización. Críticos sin PASS: A29-02,04,06. Owner real no aprueba. SQLite local restaura 2 filas exactas (origen posteriormente 3, integrity OK). La prueba de tenant capa app niega acceso cruzado e invitado; no prueba RLS/identidad nativa.

## Hallazgos modelo
| ID | Criterio/condición | Evidencia | Impacto potencial | Acción y responsable propuesto |
|---|---|---|---|---|
| F-01 | A29-02 revocación: estado FAIL en fixture, no prueba IdP | caso.json tests revoked-negative | acceso de identidad revocada en escenario hipotético | owner identidad: comprobar revocación en sandbox y retest pos/neg |
| F-02 | A29-06 upload gate FAIL en fixture | caso.json upload-gate | release de documento sin control demostrado | owner app: validación error/gate, ensayo marcador benigno y permiso |
| B-01 | A29-04 source PASS, independencia NOT_RUN | caso.json y backup local | recuperabilidad independiente sin evidencia | owner backup: prueba dominio separado, restore |
| B-02 | A29-05 log-health UNKNOWN | caso.json | visibilidad no determinada | owner SIEM: evidencia cobertura/heartbeat |

Los estados FAIL y PASS de caso.json son declarados/inventados, no evidencias reales de esos controles; no atribuir vulneración de cliente ni causa. La parte nativa ejecutada se documenta en registro de pruebas y sirve para enseñar método. Establecer criterios retest, fecha/alcance con responsables; no alterar sistemas reales. 
## Cierre
No procede cierre ni certificación. Mantener HOLD hasta evidencias y aprobación independiente. Si se acepta excepción, documentar autoridad, vigencia y compensatorio probado sin cambiar FAIL a PASS.
