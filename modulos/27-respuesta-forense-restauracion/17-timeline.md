# 17. Reconstituir cronología sin inventar causalidad

[Índice](README.md) · [Código relacionado](codigo/timeline.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Cronología combina eventos normalizados y artefactos, con referencias a IDs de evidencia y versiones. Diferenciar hecho (log app DENIED), inferencia (sistema rechazó solicitud según esa fuente), hipótesis (error de interfaz o abuso), impacto confirmado (si existe evidencia). No decir que un actor accedió a documento cuando sólo hubo solicitud rechazada. Orden por UTC en el modelo; empates por tenant,key para reproducibilidad, no prioridad o causalidad. Un timestamp con incertidumbre debe acompañar la fila. Si hay hueco de datos, incluir fila o nota de cobertura, no interpolar actividad.

El proceso merge separa duplicado y conflicto y conserva primer evento por clave, conflicto almacena hash. Orden de ingestión decide qué se retiene primero; en real no eliminar la versión conflictiva y preservar evidencia independiente. Registro de conflictos debe conservar origen y versiones conforme a política, no cambiar el primer hecho. Ventanas de cronología declaradas, límites inclusivos/exclusivos consistentes. Exportar reporte redactado y mantener linkage a artifacts bajo custodio.

Caso integrador: proxy observado t12:00:01, app deny t12:00:04, FIM t12:00:10, otra solicitud allowed t12:00:05, tenant b allowed mismo request_id ficticio. No agrupar por request_id global. Rechazo de tenant y JSON incompleto revelan límites de ingestión. Cinco nuevos, uno dup, uno conflicto, dos rechazos. La cronología no explica por sí sola si hubo incidente ni su causa raíz.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con timeline.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R836 — [NIST SP 800-86 (2006)](https://csrc.nist.gov/pubs/sp/800/86/final). Forense y respuesta; guía histórica conceptual, no recetas actuales.
- R840 — [RFC 3339 (2002)](https://www.rfc-editor.org/info/rfc3339/). Representación temporal.
- R844 — [NIST SP 800-92 (2006)](https://csrc.nist.gov/pubs/sp/800/92/final). Gestión de logs, conceptos.
