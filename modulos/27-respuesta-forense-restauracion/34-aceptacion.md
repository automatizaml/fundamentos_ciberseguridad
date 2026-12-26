# 34. Reapertura de servicio: gate, canario y rollback

[Índice](README.md) · [Código relacionado](codigo/servicio.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Restaurar un proceso no implica servicio recuperado. Disponibilidad superficial (200 HTTP y contenedor running) no prueba integridad, seguridad ni función. Criterios: integrity, functional (operación esperada), tenant_negative (a no lee b), auth_negative (sin permiso rechazo), monitoring (canario y fuente), rollback (reversión aprobada), owner (aceptación de negocio). El gate de aula requiere cada True explícito (no 1 por accidente); faltante→HOLD. Todo correcto→RECOVERY_CANDIDATE, no despliegue. El modelo no conecta a servicios, no configura DNS o balanceador.

Plan reapertura: ambiente limpio y separado, validar versiones y condición remediada, probar usuarios/tenants ficticios, roles, read/write según identidad, health, lag y estado de colas. Determinar punto de reconciliación del tráfico anterior y posibilidad de duplicado (pagos, firmas, correos), suspender salidas de aula. Negativos son críticos, datos de otro tenant no se muestran. Definir ventana de monitoreo reforzado con dueños y criterios stop. Si falla canario, error de autorización, rendimiento o integridad, revertir decisión según plan aprobado. No cambiar DNS/servicio real aquí.

RTO se verifica cuando función autorizada se abre con criterios, no cuando comando de restore termina. Si RPO no se cumple, dirección decide pérdida/recuperación alternativa con transparencia y obligaciones. Registrar hora, scope, evidence y responsable. Un gate "verde" por modelo local no acredita producción, ver E-staging.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con servicio.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R837 — [NIST SP 800-184 (2016)](https://csrc.nist.gov/pubs/sp/800/184/final). Planificación recuperación.
- R835 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada a CSF 2.0; sustituye r2.
