# Plantilla 04 — Registro de evidencias y custodia

Usar solo identificadores sintéticos; no agregar cuerpos, nombres, usuarios, secretos, rutas productivas ni datos personales. La referencia a digest se rellena con el digest real de los bytes propios; no inventarlo. Esta plantilla no firma ni autentica evidencia.

| Campo | Ejemplo o valor a completar |
|---|---|
| Evaluación/caso/ejecución | LAB13-001 / T1 / RUN1 |
| Evidencia | E-B1-T1 |
| Activo/build | portal-lab / B1 |
| Fecha UTC y fuente | instante de fixture; no certificado |
| Método/versión harness | examen tipado / revisión 1 |
| Observación | estado falla |
| Formato y tamaño | JSON de aula / ___ bytes |
| SHA-256 | calcular sobre bytes exactos |
| Manifiesto esperado | ID / versión / custodio |
| Derivado/original | referencia y transformación si aplica |
| Retención/autorización/acceso | completar con política de aula |

| Evento | ID | Actor ficticio | Hora con zona | Acción | Verificación |
|---|---|---|---|---|---|
| 1 | E-B1-T1 | evaluador-a | fixture | produce bytes | digest |
| 2 | E-B1-T1 | revisor-b | fixture | compara objeto/manifiesto | exact set y hash |

Distinguir integridad matemática, autenticidad, completitud y autoridad de quien registra. Para evidencia real se requieren controles adicionales y revisión legal.
