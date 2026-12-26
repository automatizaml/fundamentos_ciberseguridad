# 38. Postincidente: causa, contribuyentes y retest de eficacia

[Índice](README.md) · [Código relacionado](codigo/causa.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Postincidente no es búsqueda de culpable. Identificar qué ocurrió (hechos), desencadenante plausible, condiciones contribuyentes (control ausente, permiso, prueba, alerta ciega), alcance, decisiones, datos no disponibles, tiempo, costos operativos y acciones. Causa raíz puede ser múltiple; "usuario hizo clic" no explica por qué controles no previnieron impacto. Ejemplo bug de reasignación tenant: prueba negativa faltaba, rol permisivo, logs insuficientes, revisión de release ausente; cada control necesita dueño. No afirmar causa si fuente contradictoria o insuficiente. Separar causa técnica, proceso de cambio y respuesta.

Acción correctiva SMART: responsable, fecha, evidencia y retest. El modelo closure sólo REVIEW_CLOSE si todas acciones contienen owner,due,retest true,evidence; lista vacía PENDING. Un retest de aula no acredita control real. Plan de mejora: añadir test de tenant a/b, invalidar cache de auth en staging, alerta canario, revisar permisos y documento; repetir positivo/negativo con casos legítimos. No desplegar sin revisión.

Lección aprendida actualiza playbook, SLO, inventario, backup/restore y reglas SOC. Preservar informe original, versión nueva y motivo. No culpar individuos por señales sin atribución válida. Evaluar deuda técnica y priorizar riesgo; algunas acciones pueden aceptar riesgo residual con dirección, registrar excepción y vence. Cierre técnico/administrativo/legal pueden tener condiciones diferentes.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con causa.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R835 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada a CSF 2.0; sustituye r2.
- R837 — [NIST SP 800-184 (2016)](https://csrc.nist.gov/pubs/sp/800/184/final). Planificación recuperación.
