# Runbook 05 · Ejercicio simulado de respuesta a incidentes

**Sin incidentes reales, comunicaciones externas o acciones de respuesta.** Roles ficticios SOC, TI, producto, privacidad, jurídico, dirección y cliente.

| Fase | Acción | Evidencia |
|---|---|---|
| detectar | registrar conocimiento, fuente y zona | evento I-LAB, alcance incierto |
| triage | servicio afectado, personas, tenant, hipótesis | hechos vs hipótesis |
| contener | decisión autorizada, mínima interrupción | medida propuesta y rollback |
| preservar | copia, hash, versión, ancla, cadena | fuente y custodio |
| investigar | correlación, causa e impacto | resultados conocidos/desconocidos |
| rutas | ANCI/cliente/privacidad según alcance y fecha | matriz, reloj, borradores simulados |
| recuperar | restauración aislada, pruebas y aprobación | RTO/RPO + no reaparición |
| revisar | causa, controles, evidencia y plan | acciones con dueño |

Escenario: DOC-LAB de A genera 500 por integridad; un manager B no accede al ID. La alerta no demuestra exposición ni perpetrador; mantener ambas hipótesis, investigar disponibilidad/integridad y confidencialidad. Cronometrar el ejercicio desde conocimiento; no inferir 72h como plazo universal. Aplicar [módulo 31](../../31-legislacion-privacidad/README.md) según versión/alcance, reportes sólo simulados sin datos personales. Si backup viejo, ledger no fresco o KMS indisponible, no forzar readiness. Cerrar con retest y revisión de dirección.
